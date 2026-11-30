"""
govallecito.com's lake forecast adapter, offline. Fixtures and injected fakes
only; nothing here reaches the network.
"""
import copy, datetime as dt, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

from wx.sources import site_forecast as SF

FIX = os.path.join(os.path.dirname(__file__), "fixtures")
GOOD = json.load(open(os.path.join(FIX, "valley_forecast.json"), encoding="utf-8"))
# 40 minutes after the fixture's asof (2026-11-29T12:30Z).
NOW = dt.datetime(2026, 11, 29, 13, 10, tzinfo=dt.timezone.utc)


def parse(payload, start="2026-11-29", now=NOW):
    return SF.parse(payload, start_date=start, now=now)


def test_good_payload_gives_three_days_as_the_site_prints_them():
    data, err = parse(GOOD)
    assert err is None
    assert [d["date"] for d in data["days"]] == ["2026-11-29", "2026-11-30", "2026-12-01"]
    d0, d1, d2 = data["days"]
    # Rounded the way the site's Math.round does: 46.6 -> 47, 21.5 -> 22.
    assert (d0["high"]["value"], d0["low"]["value"]) == (47, 22)
    assert d0["high"]["range"] is None
    assert d1["high"]["range"] == [42, 46]
    assert d2["low"]["range"] == [12, 17]
    assert d0["weekday"] == "Sunday"
    assert data["mode"] == "correcting" and data["correction_gate"]["open"] is True
    assert data["age_minutes"] == 40


def test_half_rounds_up_like_the_site_not_to_even():
    assert SF.site_round(46.5) == 47 and SF.site_round(45.5) == 46
    assert SF.site_round(-0.5) == 0


def test_window_starts_on_the_post_date():
    data, err = parse(GOOD, start="2026-11-30")
    assert err is None
    assert data["days"][0]["date"] == "2026-11-30"


def test_stale_payload_is_missing():
    data, err = parse(GOOD, now=NOW + dt.timedelta(hours=3))
    assert data is None and "stale" in err


def test_future_asof_is_missing():
    data, err = parse(GOOD, now=NOW - dt.timedelta(hours=3))
    assert data is None and "future" in err


def test_naive_or_missing_asof_is_missing():
    for asof in (None, "", "yesterday", "2026-11-29T12:30:00"):
        bad = {**GOOD, "asof": asof}
        data, err = parse(bad)
        assert data is None and "asof" in err, asof


def test_malformed_shapes_are_missing_never_partial():
    cases = {
        "not an object": [],
        "no daily7": {k: v for k, v in GOOD.items() if k != "daily7"},
        "empty daily7": {**GOOD, "daily7": []},
        "site error": {**GOOD, "error": "KV read failed"},
        "cold": {**GOOD, "status": "cold"},
    }
    for label, payload in cases.items():
        data, err = parse(payload)
        assert data is None and err, label


def test_a_missing_or_broken_day_refuses_the_whole_window():
    def with_day(i, **change):
        p = copy.deepcopy(GOOD)
        p["daily7"][i].update(change)
        return p
    broken = [
        ("day 2 gone", {**GOOD, "daily7": [GOOD["daily7"][0], GOOD["daily7"][2]]}),
        ("high not a number", with_day(1, high={"value": "44"})),
        ("high is a bool", with_day(0, high={"value": True})),
        ("low missing", with_day(2, low={})),
        ("implausible", with_day(0, high={"value": 470})),
        ("low above high", with_day(0, low={"value": 60.0})),
        ("bad range", with_day(1, high={"value": 44, "range": {"lo": 46, "hi": 42}})),
        ("range not an object", with_day(1, high={"value": 44, "range": [42, 46]})),
    ]
    for label, payload in broken:
        data, err = parse(payload)
        assert data is None and err, label


def test_fetch_wraps_with_provenance_and_never_raises():
    ok = SF.fetch("2026-11-29", now=NOW, get=lambda url: GOOD)
    assert ok.ok and ok.source == SF.SOURCE and ok.url == SF.URL
    assert "40 min old" in ok.age_note

    def boom(url):
        raise OSError("connection refused")
    down = SF.fetch("2026-11-29", now=NOW, get=boom)
    assert not down.ok and "connection refused" in down.error and down.data is None

    stale = SF.fetch("2026-11-29", now=NOW + dt.timedelta(hours=5), get=lambda url: GOOD)
    assert not stale.ok and "stale" in stale.error
