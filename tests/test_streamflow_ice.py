"""Never "0 cfs" for creeks the gauges cannot see.

WHAT THIS IS FOR. Both inflow gauges went "Ice" at USGS on 2026-12-05/06. The
Worker's stream.combinedCfs is the sum of the gauges' readings, 0 when both are
iced, and every afternoon card from 2026-12-11 to 2026-12-25 said "0 cfs combined
inflow". The Worker publishes why (stream.combinedStatus + stream.inflows[],
govallecito.com worker/inflow-status.js) and the site already words it; the
shapes below follow that file.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import fetch_conditions as FC  # noqa: E402
import generate_post_text as GP  # noqa: E402


def _gauge(id_, cfs):
    return {"id": id_, "cfs": cfs, "asOf": "2026-12-25T20:45:00.000Z", "stale": False}


def _inflow(id_, name, status, cfs=None):
    return {"id": id_, "name": name, "status": status, "cfs": cfs,
            "asOf": "2026-12-25T20:45:00.000Z" if status == "live" else None,
            "lastGood": {"cfs": 41, "at": "2026-12-05T18:00:00.000Z"}}


def _snap(combined_cfs, gauges, status=None, inflows=None, stale=False):
    s = {"status": "ok", "combinedCfs": combined_cfs, "gauges": gauges,
         "asOf": "2026-12-25T20:45:00.000Z", "stale": stale}
    if status is not None:
        s["combinedStatus"] = status
        s["inflows"] = inflows or []
    return {"stream": s}


ICED = _snap(0, [_gauge("09352800", None), _gauge("09352900", None)], "ice",
             [_inflow("09352900", "Vallecito Creek", "ice"), _inflow("09352800", "Pine River", "ice")])


def test_iced_creeks_are_not_zero_cfs():
    flow = FC._streamflow_from_snapshot(ICED)
    assert flow["status"] == "ice" and flow["cfs"] is None
    value = GP._streamflow_value(flow)
    assert value == "creek gauges iced in for winter"
    assert "0 cfs" not in value


def test_iced_wins_even_when_a_gauge_reads_stale():
    snap = _snap(0, [_gauge("09352800", None)], "ice",
                 [_inflow("09352900", "Vallecito Creek", "ice")], stale=True)
    assert FC._streamflow_from_snapshot(snap)["status"] == "ice"


def test_live_is_unchanged():
    snap = _snap(224, [_gauge("09352800", 150), _gauge("09352900", 74)], "live",
                 [_inflow("09352900", "Vallecito Creek", "live", 74),
                  _inflow("09352800", "Pine River", "live", 150)])
    flow = FC._streamflow_from_snapshot(snap)
    assert GP._streamflow_value(flow) == "224 cfs combined inflow"


def test_partial_names_the_one_live_creek_and_is_never_combined():
    snap = _snap(45, [_gauge("09352800", 45), _gauge("09352900", None)], "partial",
                 [_inflow("09352900", "Vallecito Creek", "ice"),
                  _inflow("09352800", "Pine River", "live", 45)])
    value = GP._streamflow_value(FC._streamflow_from_snapshot(snap))
    assert value == "45 cfs Pine River (Vallecito Creek iced in)"
    assert "combined" not in value


def test_offline_says_no_reading():
    snap = _snap(0, [], "equipment", [_inflow("09352900", "Vallecito Creek", "equipment"),
                                      _inflow("09352800", "Pine River", "equipment")])
    assert GP._streamflow_value(FC._streamflow_from_snapshot(snap)) == "creek gauges offline, no reading"


def test_an_old_feed_whose_gauges_have_no_reading_says_nothing():
    snap = _snap(0, [_gauge("09352800", None), _gauge("09352900", None)])
    assert FC._streamflow_from_snapshot(snap) is None


def test_an_old_feed_with_readings_keeps_the_number():
    snap = _snap(202, [_gauge("09352800", 130), _gauge("09352900", 72)])
    assert GP._streamflow_value(FC._streamflow_from_snapshot(snap)) == "202 cfs combined inflow"


def test_the_single_gauge_usgs_fallback_keeps_its_label():
    flow = {"cfs": 73.0, "timestamp": "x", "combined": False}
    assert GP._streamflow_value(flow) == "73 cfs (Vallecito Creek)"


def test_no_stream_says_nothing():
    assert GP._streamflow_value(None) is None
    assert FC._streamflow_from_snapshot({}) is None


def test_the_card_and_caption_say_iced_in(tmp_path, monkeypatch):
    import post_history as PH
    from datetime import datetime
    monkeypatch.setattr(GP, "DAILY_POST_STATE_PATH", str(tmp_path / "daily_post_state.json"))
    monkeypatch.setattr(PH, "HISTORY_PATH", str(tmp_path / "post_history.json"))
    cond = {"weather": None, "lake_level": None, "fire": None,
            "streamflow": FC._streamflow_from_snapshot(ICED)}
    post = GP.build_post(cond, "afternoon", dt=datetime(2026, 12, 25, 14, 30),
                         image_dest_path=str(tmp_path / "i.jpg"))
    row = next(r for r in post["card_data"]["rows"] if r["label"] == "STREAMFLOW")
    assert row["value"] == "creek gauges iced in for winter"
    assert "Streamflow: creek gauges iced in for winter" in post["caption"]
    assert "0 cfs" not in post["caption"]
