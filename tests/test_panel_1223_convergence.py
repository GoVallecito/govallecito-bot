"""The final-round auto-patch must land the ruling, not add new problems.

WHAT THIS IS FOR. 2026-12-03..23: the forecaster drafted every morning and the
panel held 12 of 21. Most rulings ended "each of these has a safe fix", yet the
auto-patch still held the post, for three reasons these tests pin:

1. It spliced in every advisory editor rewrite. Each is unchecked new text, and
   the re-check or the gate kept finding a new problem in one of them.
2. The fact checker's whole-sentence fix landed first and knocked out the
   magistrate's narrower change to the same sentence ("skipped, no longer
   present", 2026-12-23, the Weminuche line).
3. A fact-checker objection the magistrate dismissed BY NAME still counted as
   standing (2026-12-23, the 501/240 line).

Sentences below are verbatim from state/panel/2026-12-23-school_call.md.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

from wx import review_panel as RP  # noqa: E402

WEM = ("The high Weminuche (10,500'): Below zero for much of the day and tonight, "
       "roughly -6 to 6, with gusts of 25-35 this afternoon and tonight.")
ROADS = ("For the 501 and the 240, I'd expect the weather to leave you alone this "
         "morning, but the cold and the afternoon wind are worth planning around.")
SNOW = "Not great, not terrible."
DRAFT = f"{WEM}\n\n{ROADS}\n\nFor snowpack, the basin sits at 83% of median. {SNOW}"

FACTS = {"verdict": "issues", "issues": [
    {"severity": "major", "quote": WEM, "problem": "much of the day is not supported",
     "evidence": "x", "fix": ("The high Weminuche (10,500'): Roughly -6 to 6 through "
                              "the day and tonight, with gusts of 25-35 this "
                              "afternoon and tonight.")},
    {"severity": "major",
     "quote": "For the 501 and the 240, I'd expect the weather to leave you alone this morning",
     "problem": "roads named", "evidence": "x", "fix": ""},
    {"severity": "minor", "quote": SNOW, "problem": "filler", "evidence": "NOT IN BRIEF",
     "fix": "That's a little behind where the basin wants to be this time of year."},
]}
EDITOR = {"verdict": "issues", "issues": [
    {"severity": "minor", "quote": SNOW, "problem": "(editorial, advisory) stock",
     "evidence": "PERSONA",
     "fix": "That's a little behind where the basin wants to be this time of year."},
]}
MAG_FIXES = [{"severity": "major",
              "quote": "Below zero for much of the day and tonight, roughly -6 to 6,",
              "fix": "Roughly -6 to 6 through the day and tonight,"}]
RULING = {"ruling": "revise", "required_changes": [], "rationale": "",
          "dismissed": [
              "Fact checker's critical on 'cold spot': partly valid. The brief has no "
              "Vallecito-band temperatures to compare, so I am blocking it and giving a fix.",
              "Fact checker's major on 'I'd expect the weather to leave you alone this "
              "morning' for the 501/240: dismissed. It is phrased as a conditional "
              "forecast, which the road rule allows.",
          ]}


def _patch(unapplied=()):
    return RP._apply_fixes(DRAFT, RP._final_round_reports(FACTS, EDITOR, MAG_FIXES,
                                                          list(unapplied)))


def test_the_ruling_lands_first_and_is_not_knocked_out():
    patched, applied, skipped, _ = _patch()
    assert "Roughly -6 to 6 through the day and tonight," in patched
    assert applied[0]["who"] == "magistrate"
    # the fact checker's whole-sentence fix is now the one superseded
    assert [k["who"] for k in skipped] == ["fact checker"]


def test_advisory_rewrites_are_not_spliced_in():
    patched, applied, _, _ = _patch()
    assert SNOW in patched
    assert "this time of year" not in patched
    assert all(a["who"] != "editor" for a in applied)


def test_an_advisory_fix_is_spent_when_the_ruling_needs_that_sentence():
    """The magistrate wanted SNOW changed but wrote an instruction: the editor's
    sentence is then the only way to meet the ruling."""
    patched, applied, _, _ = _patch([{"quote": SNOW, "fix": "cut it", "why": "x"}])
    assert "this time of year" in patched


def test_a_named_dismissal_stops_the_objection_from_holding_the_post():
    standing = RP._blocking_fact_issues(FACTS, DRAFT, RULING)
    assert not any("501" in i["quote"] for i in standing)
    # without the ruling it would have held the post, as it did on 12/23
    assert any("501" in i["quote"] for i in RP._blocking_fact_issues(FACTS, DRAFT))


def test_an_upheld_entry_in_the_dismissed_list_is_not_a_dismissal():
    facts = {"issues": [{"severity": "critical",
                         "quote": "Vallecito is the cold spot at a high of 23.",
                         "problem": "", "evidence": "", "fix": ""}]}
    text = "Vallecito is the cold spot at a high of 23."
    ruling = {"dismissed": ["Fact checker's critical on 'Vallecito is the cold spot "
                            "at a high of 23': partly valid, I am blocking it."]}
    assert RP._blocking_fact_issues(facts, text, ruling)


def test_a_dismissal_of_another_sentence_does_not_leak():
    facts = {"issues": [{"severity": "major",
                         "quote": "Gusts of 50-60 ran overnight up high.",
                         "problem": "", "evidence": "", "fix": ""}]}
    assert RP._blocking_fact_issues(facts, "Gusts of 50-60 ran overnight up high.", RULING)
