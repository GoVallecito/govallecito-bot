"""The fire line is never cut mid-sentence when the site has a whole one.

WHAT THIS IS FOR. Late December 2026 every afternoon card read "Fire
restrictions: Campfires are allowed again, at the lake and on the..." because
the county's summary is longer than the card's 75 characters. govallecito.com
publishes approved short strings per authority (restriction.short, from
live-board/src/lib/conditions/fire-vocab.ts), so the card uses those.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import fetch_conditions as FC  # noqa: E402
import generate_post_text as GP  # noqa: E402

LONG = ("Campfires are allowed again, at the lake and on the forest. Both "
        "La Plata County and the San Juan National Forest have lifted restrictions.")
NONE_SHORT = {"county": "County: no fire restrictions", "forest": "Forest: no restrictions",
              "chip": "County: no fire restrictions · Forest: no restrictions", "brief": "None"}
S1_SHORT = {"county": "County Stage 1: fires only in a permanent pit or grate",
            "forest": "Forest Stage 1: fires only in Forest Service pits at developed sites",
            "chip": "County Stage 1 · Forest Stage 1", "brief": "Stage 1"}


def test_no_restrictions_reads_as_whole_sentences():
    fire = {"short": NONE_SHORT}
    v = GP._fire_value(fire, "Fire restrictions", LONG)
    assert v == "County: no fire restrictions · Forest: no restrictions"
    assert "…" not in v and len(v) <= GP.ROW_VALUE_CHAR_BUDGET


def test_two_long_stage_lines_fall_back_to_both_stages_and_the_site():
    v = GP._fire_value({"short": S1_SHORT}, "Stage 1 fire restrictions", LONG)
    assert v == "County Stage 1 · Forest Stage 1: details at govallecito.com"


def test_a_line_that_fits_is_unchanged():
    v = GP._fire_value({"short": NONE_SHORT}, "Fire restrictions", "None in effect.")
    assert v == "Fire restrictions: None in effect."


def test_an_old_feed_without_short_keeps_the_cut():
    v = GP._fire_value({}, "Fire restrictions", LONG)
    assert v.endswith("…") and len(v) <= GP.ROW_VALUE_CHAR_BUDGET


def test_the_snapshot_passes_short_through():
    snap = {"restriction": {"stage": 0, "summary": LONG, "short": NONE_SHORT}}
    assert FC._fire_from_snapshot(snap)["short"] == NONE_SHORT
    assert FC._fire_from_snapshot({"restriction": {"stage": 0, "short": "x"}})["short"] is None


def test_the_card_and_caption_show_the_same_whole_line(tmp_path, monkeypatch):
    import post_history as PH
    from datetime import datetime
    monkeypatch.setattr(GP, "DAILY_POST_STATE_PATH", str(tmp_path / "daily_post_state.json"))
    monkeypatch.setattr(PH, "HISTORY_PATH", str(tmp_path / "post_history.json"))
    fire = FC._fire_from_snapshot({"restriction": {"stage": 0, "summary": LONG, "short": NONE_SHORT}})
    cond = {"weather": None, "lake_level": None, "streamflow": None, "fire": fire}
    post = GP.build_post(cond, "afternoon", dt=datetime(2026, 12, 31, 14, 30),
                         image_dest_path=str(tmp_path / "i.jpg"))
    row = next(r for r in post["card_data"]["rows"] if r["label"] == "FIRE STATUS")
    assert row["value"] == "County: no fire restrictions · Forest: no restrictions"
    assert f"🔥 {row['value']}" in post["caption"]
