"""One rounding for band temperatures, and a held day stages the edited text.

WHAT THIS IS FOR. 2026-12-30: the brief printed Durango's Thursday afternoon
as 43.0-48.7F. Round 1 required "43-49" become "43-48"; round 3 required
"43-48" go back to "43-49". The day was held over one degree, and the draft
staged in _pending/ was the writer's text without the final-round edits.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

from test_panel_0927_regression import CLEAN, CLOSER, NEW_CLOSER, Script, _panel, _revise  # noqa: E402
from wx import compose as CO  # noqa: E402
from wx import review_panel as RP  # noqa: E402


def test_whole_degrees_half_up():
    assert CO._whole(48.7) == 49
    assert CO._whole(43.0) == 43
    assert CO._whole(24.5) == 25
    assert CO._whole(-5.5) == -5
    assert CO._whole(-5.9) == -6
    assert CO._whole(None) is None


def test_the_brief_prints_band_temperatures_in_whole_degrees():
    from test_runners import _fakes
    from wx import bundle as B
    brief = CO.render_bundle(B.build(fetchers=_fakes()), "school_call")
    band_lines = [l for l in brief.splitlines() if "->" in l and "F, snow" in l]
    assert band_lines, "fixture has no band temperature lines"
    for line in band_lines:
        temps = line.split(": ", 1)[1].split("F,")[0]
        assert "." not in temps, line
    assert "whole degrees, already rounded" in brief


def test_a_held_day_stages_the_patched_text_when_the_gate_allows_it():
    bad = {"verdict": "issues", "issues": [
        {"severity": "critical", "quote": NEW_CLOSER, "problem": "unsupported",
         "evidence": "NOT IN BRIEF", "fix": ""}]}
    s = Script(_revise(f'"{CLOSER}" -> "{NEW_CLOSER}"'), facts=[CLEAN, bad])
    out = _panel(s)
    assert out["approved"] is False
    assert NEW_CLOSER in out["text"] and CLOSER not in out["text"]
    assert "staged with the final-round edits applied" in out["reason"]


def test_no_patch_stages_the_writer_text_as_before():
    s = Script(_revise())
    out = _panel(s)
    assert out["approved"] is False
    assert "staged with the final-round edits" not in out["reason"]


def test_a_blocked_patch_is_not_staged():
    history = [{"autopatch": {"text": "patched", "gate": ["block", ["x"]]}}]
    assert RP._held_text(history, "writer") == ("writer", "")
    history = [{"autopatch": {"text": "patched", "gate": ["pass", []]}}]
    assert RP._held_text(history, "writer")[0] == "patched"
