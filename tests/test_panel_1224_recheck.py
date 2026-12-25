"""The final round must not hold a post on objections the patch did not cause.

WHAT THIS IS FOR. 2026-12-24 (the first morning after PR #231): the magistrate
ruled four small changes and set the fact checker's repetition objection aside.
The auto-patch still spliced in the fact checker's own fix for it, which added
"Durango should climb to 31-38 in the afternoon." beside Friday's lake numbers.
The re-check then listed five objections "still standing": one about that new
sentence, the quoted sentence of the fix it had just applied (still present as
the fix's prefix), and three sentences round 3's fact check had already passed.
Sentences are verbatim from state/panel/2026-12-24-school_call.md.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

from wx import review_panel as RP  # noqa: E402

TOMORROW = "Tomorrow's lake high is 38 (range 37-42), with a low of 9 (range 1-11)."
ADDED = "Durango should climb to 31-38 in the afternoon."
LAKE = ("Vallecito and the Florida (7,650'): govallecito.com has a high of 28 "
        "(range 26-32) for the lake today and a low of -6.")
BREAK = "It looks like a break week, so this one's for whoever's out and about."
BAY = ("Bayfield and up the Pine (6,900'): 2-17 this morning and 18-24 this "
       "afternoon. Dry, with light gusts.")
BAY_FIX = ("Bayfield and up the Pine (6,900'): 2-17 this morning and 18-24 this "
           "afternoon. Dry, gusts 0-10.")
DRAFT = f"{BREAK}\n\n{BAY}\n\n{LAKE} {TOMORROW}"

FACTS = {"issues": [
    {"severity": "major", "quote": TOMORROW, "problem": "Friday high repeated",
     "evidence": "x", "fix": f"{TOMORROW} {ADDED}"},
]}
CLEAN = {"issues": []}
MAG = [{"severity": "major", "quote": BAY, "fix": BAY_FIX}]
RULING = {"ruling": "revise", "required_changes": [], "rationale": "",
          "dismissed": [f'"{TOMORROW}": repetition is an advisory editorial '
                        "matter and not a wrong fact."]}


def test_a_dismissed_issue_is_not_patched_in():
    patched, applied, _, _ = RP._apply_fixes(
        DRAFT, RP._final_round_reports(FACTS, CLEAN, MAG, [], RULING))
    assert ADDED not in patched
    assert BAY_FIX in patched
    assert [a["who"] for a in applied] == ["magistrate"]


def test_without_the_dismissal_the_fix_still_applies():
    patched, _, _, _ = RP._apply_fixes(
        DRAFT, RP._final_round_reports(FACTS, CLEAN, MAG, [], {"dismissed": []}))
    assert ADDED in patched


def test_dismissals_need_no_magic_word_but_upheld_entries_do_not_count():
    assert RP._is_dismissed(FACTS["issues"][0], RULING)
    upheld = {"dismissed": [f'"{TOMORROW}": partly valid, I am blocking it.']}
    assert not RP._is_dismissed(FACTS["issues"][0], upheld)


def test_an_issue_whose_own_fix_was_applied_is_not_standing():
    patched = DRAFT.replace(TOMORROW, f"{TOMORROW} {ADDED}")
    assert RP._blocking_fact_issues(FACTS, patched) == []


def test_the_recheck_counts_only_objections_to_new_text():
    patched = DRAFT.replace(BAY, BAY_FIX)
    recheck = {"issues": [
        {"severity": "major", "quote": LAKE, "problem": "", "evidence": "", "fix": ""},
        {"severity": "major", "quote": BREAK, "problem": "", "evidence": "", "fix": ""},
        {"severity": "critical", "quote": BAY_FIX, "problem": "", "evidence": "", "fix": ""},
    ]}
    standing = RP._blocking_fact_issues(recheck, patched, None, only_new=[BAY_FIX])
    assert [i["quote"] for i in standing] == [BAY_FIX]
    # and without the filter, as before, all three would hold the post
    assert len(RP._blocking_fact_issues(recheck, patched)) == 3


def test_an_objection_to_part_of_a_new_sentence_still_counts():
    recheck = {"issues": [{"severity": "critical", "quote": ADDED,
                           "problem": "", "evidence": "", "fix": ""}]}
    text = f"{TOMORROW} {ADDED}"
    assert RP._blocking_fact_issues(recheck, text, None, only_new=[text])


def test_the_magistrate_is_told_to_quote_what_it_dismisses():
    assert "open that entry with the reviewer's quoted" in RP.MAGISTRATE_SYSTEM
    assert "A dismissed issue's fix is not applied" in RP.MAGISTRATE_SYSTEM
