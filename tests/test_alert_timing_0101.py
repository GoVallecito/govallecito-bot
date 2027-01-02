"""Jan 1 2027: the storm post was held after three rounds. The brief gave each
alert's `expires` (when the message is replaced), which the writer read as the
end: the Avalanche Watch's expires was 4pm Saturday, its START. And a warning
starting the next morning was written as "in effect"."""

from scripts.wx import compose
from scripts.wx.sources import nws


def _alert(**kw):
    a = {"event": "Avalanche Watch", "zones": ["COZ019"], "headline": "Avalanche Watch",
         "onset": "2027-01-02T16:00:00-07:00", "ends": "2027-01-03T17:00:00-07:00",
         "expires": "2027-01-02T16:00:00-07:00"}
    a.update(kw)
    return a


NOW = "2027-01-01T08:00:26-07:00"


def test_future_onset_is_not_in_effect():
    lines = compose._alert_timing(_alert(), NOW)
    assert lines[0].startswith("STARTS Saturday Jan 2, 4:00pm")
    assert "NOT YET IN EFFECT" in lines[0]


def test_end_comes_from_ends_never_expires():
    lines = compose._alert_timing(_alert(), NOW)
    assert lines[1] == "ENDS Sunday Jan 3, 5:00pm"
    assert not any("expires" in l.lower() for l in lines)


def test_missing_end_says_so():
    lines = compose._alert_timing(_alert(ends=None), NOW)
    assert lines[1].startswith("end time: not given")


def test_alert_already_running():
    lines = compose._alert_timing(_alert(onset="2027-01-01T05:00:00-07:00"), NOW)
    assert lines[0] == "in effect since Friday Jan 1, 5:00am"


def test_utc_times_read_in_denver():
    lines = compose._alert_timing(_alert(onset="2027-01-02T12:00:00Z",
                                         ends="2027-01-03T15:00:00Z"), NOW)
    assert lines[0].startswith("STARTS Saturday Jan 2, 5:00am")
    assert lines[1] == "ENDS Sunday Jan 3, 8:00am"


def test_nws_source_carries_ends(monkeypatch):
    feature = {"id": "x", "properties": {
        "id": "x", "status": "Actual", "event": "Winter Storm Warning",
        "onset": "2027-01-02T05:00:00-07:00", "ends": "2027-01-03T08:00:00-07:00",
        "expires": "2027-01-01T18:45:00-07:00", "effective": "2027-01-01T06:31:00-07:00"}}
    monkeypatch.setattr(nws, "get_json", lambda url, headers=None: {"features": [feature]})
    res = nws.fetch_alerts(["COZ019"])
    a = res.data[0]
    assert a["ends"] == "2027-01-03T08:00:00-07:00"
    assert a["effective"] == "2027-01-01T06:31:00-07:00"
    assert a["expires"] == "2027-01-01T18:45:00-07:00"


DESC = ("* WHAT...Moderate to heavy snow and blowing snow expected. Total snow\n"
        "  accumulations between 8 and 16 inches with locally higher amounts\n"
        "  possible. Winds gusting as high as 50 mph above 9500 feet.\n\n"
        "* WHERE...Southwest San Juan Mountains.\n\n"
        "* WHEN...From 5 AM Saturday to 8 AM MST Sunday.\n\n"
        "* IMPACTS...Travel could be very difficult to impossible.")


def test_official_amounts_reach_the_brief():
    lines = compose._alert_says({"description": DESC})
    assert len(lines) == 2
    assert "between 8 and 16 inches" in lines[0] and "WHERE" not in lines[0]
    assert lines[1].endswith("Travel could be very difficult to impossible.")
    assert "attribute them to the NWS" in lines[0]


def test_no_description_adds_nothing():
    assert compose._alert_says({"description": ""}) == []
