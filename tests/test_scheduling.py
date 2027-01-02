"""
The scheduling regression suite.

WHAT THIS IS FOR. The first live week produced three school calls in eight
days, and every run exited zero the whole time. Nothing crashed; the posts
simply did not happen, and the design made that indistinguishable from a quiet
morning. Two independent causes:

  1. The clock check required the local hour to equal 5 exactly. GitHub's
     hourly cron actually delivered 4 to 7 runs a day at arbitrary minutes, so
     the 5 o'clock hour was never sampled on half the days.
  2. On the one day a run DID land at 05:46, two Open-Meteo bands returned 429,
     http.get_json refused to retry any 4xx, the dead-man switch fired and the
     day was lost with no retry.

Every test below pins one of those two, plus the invariants that make the fix
safe: no duplicate posts inside a wide window, and a loud signal when a day
still ends up empty.
"""
import datetime
import os
import sys
import tempfile
import urllib.error

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

from wx import constants as C          # noqa: E402
from wx import ledger as LG            # noqa: E402
from wx import run_forecast as RF      # noqa: E402
from wx.sources import http as H       # noqa: E402

TZ = C._TZ if hasattr(C, "_TZ") else None


def _at(hour, minute=0, day=8):
    from zoneinfo import ZoneInfo
    return datetime.datetime(2026, 9, day, hour, minute,
                             tzinfo=ZoneInfo(C.TIMEZONE))


class _TempState:
    """Point the ledger at a scratch dir so tests never touch real state."""

    def __enter__(self):
        self.dir = tempfile.mkdtemp()
        self.prev = os.environ.get("WX_STATE_DIR")
        os.environ["WX_STATE_DIR"] = self.dir
        return self

    def __exit__(self, *a):
        if self.prev is None:
            os.environ.pop("WX_STATE_DIR", None)
        else:
            os.environ["WX_STATE_DIR"] = self.prev


# --- the window ------------------------------------------------------------

def test_the_whole_morning_window_posts_not_just_five_oclock():
    """THE REGRESSION. 05:46 and 07:01 both have to work.

    Real delivered run times from the failed week: 04:55, 08:00, 05:46, 07:01.
    Under the old exact-hour rule only 05:46 produced anything.
    """
    with _TempState():
        for hour, minute in [(5, 0), (5, 46), (6, 30), (7, 1), (8, 59)]:
            assert RF.determine_slot(now=_at(hour, minute)) == "school_call", \
                f"{hour:02d}:{minute:02d} should post and did not"


def test_outside_the_window_still_exits():
    with _TempState():
        for hour in (0, 3, 9, 10, 12, 17, 23):
            assert RF.determine_slot(now=_at(hour)) is None, f"hour {hour}"


def test_the_window_opens_at_four():
    """2026-09-28: zero of six delivered runs landed in 05:00-09:00. The
    window opened an hour earlier so an early delivery is not wasted."""
    with _TempState():
        for hour, minute in [(4, 0), (4, 55)]:
            assert RF.determine_slot(now=_at(hour, minute)) == "school_call", \
                f"{hour:02d}:{minute:02d} should post and did not"
        assert RF.determine_slot(now=_at(3, 0)) is None


def test_window_covers_school_decision_deadline():
    """A call that lands after the districts decide is a different product.

    The window must open before 06:30 and it must not run so late that the post
    is written to a parent whose kid is already at school.
    """
    lo, hi = C.SCHOOL_CALL_WINDOW
    assert lo <= 5, "window must open at or before the 5am target"
    assert hi <= 10, "a school call at 10am is not a school call"


# --- idempotency -----------------------------------------------------------

def test_second_run_in_the_window_does_not_post_again():
    """A four hour window means several runs land inside it. One may post."""
    with _TempState():
        assert RF.determine_slot(now=_at(5, 10)) == "school_call"
        LG.record("2026-09-08", "school_call", note="pass")
        assert RF.determine_slot(now=_at(6, 40)) is None
        assert RF.determine_slot(now=_at(8, 5)) is None


def test_an_aborted_run_leaves_the_day_open():
    """The 2026-09-04 case. A data abort must not consume the morning.

    The ledger entry is written after a draft exists, never before, so a run
    that dies on the dead-man switch is followed by a retry.
    """
    with _TempState():
        assert RF.determine_slot(now=_at(5, 46)) == "school_call"
        # run aborts, records nothing
        assert RF.determine_slot(now=_at(7, 30)) == "school_call"


def test_the_ledger_keys_on_the_date_the_post_is_for():
    """An evening run writes tomorrow's post and must key it to tomorrow."""
    assert RF._target_date(_at(5, 46)) == "2026-09-08"
    assert RF._target_date(_at(19, 30)) == "2026-09-09"


def test_yesterdays_entry_does_not_block_today():
    with _TempState():
        LG.record("2026-09-07", "school_call")
        assert RF.determine_slot(now=_at(5, 46, day=8)) == "school_call"


# --- the miss alarm --------------------------------------------------------

def test_a_missed_morning_reports_itself_exactly_once():
    """Silence was the failure mode. It has to become a signal."""
    with _TempState():
        seen = []

        class FakeNotify:
            @staticmethod
            def miss_reported(slot, date_iso, streak=None):
                seen.append((slot, date_iso, tuple(streak or ())))

        real = RF.N
        RF.N = FakeNotify
        try:
            RF.determine_slot(now=_at(11, 5))   # window closed, nothing posted
            RF.determine_slot(now=_at(14, 5))   # later run same day
            RF.determine_slot(now=_at(20, 5))
        finally:
            RF.N = real
        assert len(seen) == 1, f"expected one report, got {seen}"
        assert seen[0][0] == "school_call"
        assert seen[0][1] == "2026-09-08"


def test_a_morning_that_posted_reports_no_miss():
    with _TempState():
        LG.record("2026-09-08", "school_call", note="pass")
        seen = []

        class FakeNotify:
            @staticmethod
            def miss_reported(*a, **k):
                seen.append(a)

        real = RF.N
        RF.N = FakeNotify
        try:
            RF.determine_slot(now=_at(11, 5))
        finally:
            RF.N = real
        assert seen == []


def test_no_miss_report_before_the_window_has_closed():
    """A 2am run must not report a morning that has not happened yet."""
    with _TempState():
        seen = []

        class FakeNotify:
            @staticmethod
            def miss_reported(*a, **k):
                seen.append(a)

        real = RF.N
        RF.N = FakeNotify
        try:
            RF.determine_slot(now=_at(2, 5))
        finally:
            RF.N = real
        assert seen == []


# --- the 429 that lost 2026-09-04 ------------------------------------------

def _http_error(code):
    return urllib.error.HTTPError("http://x", code, "boom", {}, None)


def test_429_is_retried():
    """429 means 'not now'. It used to be treated as 'the request is wrong'."""
    calls = {"n": 0}

    def flaky(req, timeout=None):
        calls["n"] += 1
        if calls["n"] < 3:
            raise _http_error(429)

        class R:
            def read(self):
                return b'{"ok": true}'

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False
        return R()

    real = H.urllib.request.urlopen
    H.urllib.request.urlopen = flaky
    try:
        assert H.get_json("http://example.invalid") == {"ok": True}
    finally:
        H.urllib.request.urlopen = real
    assert calls["n"] == 3, "should have retried twice before succeeding"


def test_404_is_still_not_retried():
    """The original rule was right about this: a 404 is a real answer."""
    calls = {"n": 0}

    def always404(req, timeout=None):
        calls["n"] += 1
        raise _http_error(404)

    real = H.urllib.request.urlopen
    H.urllib.request.urlopen = always404
    try:
        try:
            H.get_json("http://example.invalid")
            assert False, "should have raised"
        except urllib.error.HTTPError as exc:
            assert exc.code == 404
    finally:
        H.urllib.request.urlopen = real
    assert calls["n"] == 1, "a 404 must not be retried"


def test_retryable_set_is_exactly_the_two_transient_codes():
    assert H.RETRYABLE_4XX == {408, 429}


# --- day type --------------------------------------------------------------

def test_sunday_is_not_a_school_day():
    """2026-09-06 shipped a 'school call' on a Sunday."""
    assert C.day_type(datetime.date(2026, 9, 6)) == "weekend"
    assert C.day_type(datetime.date(2026, 9, 8)) == "school day"
    assert C.day_type(datetime.date(2026, 7, 8)) == "summer break"


# --- the content regressions the week actually produced --------------------

def test_present_tense_pass_conditions_are_blocked():
    """The 2026-09-02 draft shipped this and the guardrail did not see it.

    'The passes are dry, Coal Bank, Molas, Red Mountain and Wolf Creek all
    clear.' is a road surface report with no CDOT data behind it.
    """
    from wx import guardrails as G
    from test_guardrails import GOOD_BUNDLE
    text = ("09/02/26 5:44am: Morning, its Wednesday. The passes are dry, Coal "
            "Bank, Molas, Red Mountain and Wolf Creek all clear.")
    verdict, reasons = G.evaluate(GOOD_BUNDLE, text, first_30_days=False)
    assert verdict == G.BLOCK, f"expected BLOCK, got {verdict}: {reasons}"
    assert any("road surface" in r for r in reasons), reasons


def test_forecasting_the_passes_still_passes():
    """The guardrail must not block the thing passes.py exists to do."""
    from wx import guardrails as G
    from test_guardrails import GOOD_BUNDLE
    text = ("09/02/26 5:44am: Morning, its Wednesday. Coal Bank and Molas "
            "should stay dry through the morning, and any ice up top would be "
            "early before the sun gets it. Check CDOT for status.")
    verdict, why = G.evaluate(GOOD_BUNDLE, text, first_30_days=False)
    assert verdict != G.BLOCK, why


def test_the_brief_shows_the_model_its_own_recent_openers():
    """Three drafts in a row opened 'Morning, its <day>.' and closed the same.

    The model cannot avoid repeating a shape it cannot see.
    """
    from wx import compose as CO
    bundle = {
        "post_for_weekday": "Tuesday", "post_for_date": "2026-09-08",
        "post_for_stamp": "09/08/26", "generated_at": "2026-09-08T05:46:00",
        "season": "fall", "day_type": "school day", "is_late": False,
        "recent_posts": [
            {"date": "2026-09-06", "opened": "Morning, its Sunday.",
             "closed": "What are you seeing at your place this morning?"},
        ],
        "alerts": [], "bands": {}, "missing": [],
    }
    brief = CO.render_bundle(bundle, post_type="school_call")
    assert "Morning, its Sunday." in brief
    assert "These exact sentences are forbidden" in brief
    assert "A new opener, a new pivot, a new closing question" in brief


def test_a_weekend_brief_drops_the_school_frame():
    from wx import compose as CO
    bundle = {
        "post_for_weekday": "Sunday", "post_for_date": "2026-09-06",
        "post_for_stamp": "09/06/26", "generated_at": "2026-09-06T05:21:00",
        "season": "fall", "day_type": "weekend", "is_late": False,
        "recent_posts": [], "alerts": [], "bands": {}, "missing": [],
    }
    brief = CO.render_bundle(bundle, post_type="school_call")
    assert "There is no school run to write about" in brief


def test_a_late_run_is_told_it_is_late():
    from wx import compose as CO
    bundle = {
        "post_for_weekday": "Tuesday", "post_for_date": "2026-09-08",
        "post_for_stamp": "09/08/26", "generated_at": "2026-09-08T07:40:00",
        "season": "fall", "day_type": "school day", "is_late": True,
        "composed_hour": 7, "recent_posts": [], "alerts": [], "bands": {},
        "missing": [],
    }
    brief = CO.render_bundle(bundle, post_type="school_call")
    assert "RUNNING LATE" in brief


# --- what counts as late ---------------------------------------------------------

@pytest.mark.parametrize("hour", [19, 20, 21, 22, 23, 0, 12])
def test_an_evening_hour_is_never_late(hour):
    """A school call composed at 21:56 for the next morning is not late.

    The old _is_late scanned EVERY slot window and returned hour > its start,
    so 21 was "late" for the evening window (19-22). On 2026-09-25 that put
    "Late start this morning." at the top of a post composed four hours before
    the morning it was for, and the panel rejected the draft.
    """
    from wx import bundle as B
    assert B._is_late(hour) is False


@pytest.mark.parametrize("hour,late", [(5, False), (6, False), (7, True),
                                       (8, True), (9, False)])
def test_lateness_is_measured_against_the_hour_constants_already_named(hour, late):
    """C.LATE_AFTER_HOUR documented the threshold and nothing read it."""
    from wx import bundle as B
    from wx import constants as C
    assert C.LATE_AFTER_HOUR == 7
    assert B._is_late(hour) is late


def _late_bundle():
    return {
        "post_for_weekday": "Friday", "post_for_date": "2026-09-25",
        "post_for_stamp": "09/25/26", "generated_at": "2026-09-25T07:40:00-06:00",
        "season": "fall", "day_type": "school day", "is_late": True,
        "composed_hour": 7, "recent_posts": [], "alerts": [], "bands": {},
        "missing": [],
    }


def test_an_evening_post_never_carries_the_morning_late_clause():
    """Belt and braces: the wording says "this morning", so gate it here too."""
    from wx import compose as CO
    assert "RUNNING LATE" not in CO.render_bundle(_late_bundle(), post_type="evening")
    assert "RUNNING LATE" in CO.render_bundle(_late_bundle(), post_type="school_call")


def test_the_late_block_no_longer_dictates_the_sentence():
    """It handed over "Late start this morning," and two drafts used it verbatim.

    The editor then flagged the second one critical against the brief's own
    forbidden-openers block. An instruction cannot supply the exact words and
    also forbid reusing them.
    """
    from wx import compose as CO
    brief = CO.render_bundle(_late_bundle(), post_type="school_call")
    assert "Late start this morning" not in brief
    assert "Write that" in brief and "clause fresh" in brief


def test_a_late_run_is_not_told_to_stamp_the_time_it_missed():
    """RUNNING LATE exists so the post does not pretend it arrived at 5:45."""
    from wx import compose as CO
    brief = CO.render_bundle(_late_bundle(), post_type="school_call")
    head = brief.split("COMPOSED AT:", 1)[0]
    assert "5:45am" not in head
    assert "the stamp's clock time is 7:40am" in head


def test_an_unparseable_generated_at_still_gives_a_late_run_a_sentence():
    from wx import compose as CO
    b = _late_bundle()
    b["generated_at"] = None
    brief = CO.render_bundle(b, post_type="school_call")
    assert "the stamp's clock time is the time it finishes" in brief


# --- the clock time in the stamp -------------------------------------------------

def _evening_written_bundle():
    """A 9:56pm run writing the next morning's post. The real 2026-09-25 shape."""
    return {
        "post_for_weekday": "Friday", "post_for_date": "2026-09-25",
        "post_for_stamp": "09/25/26",
        "generated_at": "2026-09-24T21:56:00-06:00",
        "season": "fall", "day_type": "school day", "is_late": False,
        "recent_posts": [], "alerts": [], "bands": {}, "missing": [],
    }


def test_the_school_call_brief_says_what_the_stamps_clock_time_is():
    """The brief handed over the date and stopped, so the time was invented.

    post_for_stamp is date only. Nothing told the model, or the review panel
    reading the same brief, where 5:52am came from, and COMPOSED AT sits two
    lines below looking like an answer.
    """
    from wx import compose as CO
    brief = CO.render_bundle(_evening_written_bundle(), post_type="school_call")
    assert "when the post GOES OUT, about 5:45am" in brief
    assert "never the COMPOSED AT time" in brief


def test_the_composed_at_line_disclaims_the_time_as_well_as_the_date():
    from wx import compose as CO
    brief = CO.render_bundle(_evening_written_bundle(), post_type="school_call")
    stated = brief.split("COMPOSED AT:", 1)[1]
    assert "NOT necessarily the" in stated
    assert "date OR the time the post is for" in stated


def test_a_slot_with_no_agreed_publish_time_invents_none():
    """Saying the wrong time would be worse than saying only what it is not."""
    from wx import compose as CO
    brief = CO.render_bundle(_evening_written_bundle(), post_type="evening")
    assert "when the post GOES OUT," in brief
    assert "never the COMPOSED AT time" in brief
    assert "about" not in brief.split("GOES OUT", 1)[1].split("\n", 1)[0]


def test_the_system_prompt_contains_no_dash_it_forbids():
    """The prompt banned em dashes in a document full of them.

    Models imitate the style of their context, so a rule demonstrated in the
    breach is a rule half enforced. sanitize.py catches the output either way;
    this stops the model fighting its own instructions.
    """
    from wx import compose as CO
    prompt = CO.load_system_prompt()
    assert "—" not in prompt, "em dash in the prompt that forbids em dashes"
    assert "–" not in prompt, "en dash in the prompt that forbids en dashes"


def test_the_prompt_still_carries_the_load_bearing_rules():
    """A rewrite must not quietly drop a rule that took a week to learn."""
    from wx import compose as CO
    p = CO.load_system_prompt().lower()
    for needle in ["fluh-ree-duh", "never claim a degree", "percent of median",
                   "never invent a personal detail", "el nino", "lake-effect", "6:30",
                   "urgency raises precision"]:
        assert needle in p, f"the prompt lost: {needle}"


# --- state isolation -------------------------------------------------------

def test_no_module_derives_a_state_path_from_its_own_location():
    """A regression guard, not a unit test.

    verify.py resolved the forecast log and the snow line CALIBRATION from
    __file__, so every run outside a workflow, this suite included, wrote into
    the live repo state. The calibration file is the learned offset behind the
    signature number of the whole product; a fixture landing in it is a silent
    corruption of every future snow line.

    Any state path must be cwd-relative and must honour WX_STATE_DIR.
    """
    import pathlib
    import re
    root = pathlib.Path(__file__).parent.parent / "scripts" / "wx"
    offenders = []
    pattern = re.compile(r"(STATE_DIR|_LOG|CALIBRATION|state\")\s*=\s*os\.path\.join\("
                         r"[^)]*(REPO_ROOT|__file__)")
    for path in root.rglob("*.py"):
        src = path.read_text(encoding="utf-8")
        for m in pattern.finditer(src):
            offenders.append(f"{path.name}: {m.group(0)[:70]}")
    assert not offenders, "state paths derived from __file__: " + "; ".join(offenders)


def test_verify_writes_into_wx_state_dir():
    import json
    from wx import verify as V
    with _TempState() as t:
        V.FORECAST_LOG = None
        V.CALIBRATION = None
        bundle = {"post_for_date": "2026-09-08", "local_date": "2026-09-08",
                  "generated_at": "2026-09-08T05:46:00-06:00",
                  "snow_line": {"representative_ft": 8200}}
        V.record_forecast(bundle, {"vallecito": [2, 5]}, post_id=None)
        written = os.path.join(t.dir, "forecast_log.json")
        assert os.path.exists(written), os.listdir(t.dir)
        assert json.load(open(written))["forecasts"]


# --- the gauge the post is allowed to quote --------------------------------

def test_the_brief_says_out_loud_when_there_is_no_gauge_reading():
    """An absence that is stated does not get filled in.

    The 09-17 draft invented a 5 inch stake reading because the brief said
    nothing at all about the gauge. Silence about the file was the bug.
    """
    from wx import compose as CO
    bundle = {
        "post_for_weekday": "Tuesday", "post_for_date": "2026-09-08",
        "post_for_stamp": "09/08/26", "generated_at": "2026-09-08T05:46:00",
        "season": "fall", "day_type": "school day", "is_late": False,
        "recent_posts": [], "alerts": [], "bands": {}, "missing": [],
        "home_gauge": None,
    }
    brief = CO.render_bundle(bundle, post_type="school_call")
    assert "VALLECITO GAUGE AND STAKE: NO READING TODAY." in brief
    assert "do not invent a personal detail" in brief


def test_a_real_reading_reaches_the_brief_as_the_only_allowed_numbers():
    from wx import compose as CO
    bundle = {
        "post_for_weekday": "Tuesday", "post_for_date": "2026-09-08",
        "post_for_stamp": "09/08/26", "generated_at": "2026-09-08T05:46:00",
        "season": "fall", "day_type": "school day", "is_late": False,
        "recent_posts": [], "alerts": [], "bands": {}, "missing": [],
        "home_gauge": {"precip_in": 0.42, "for_date": "2026-09-08"},
    }
    brief = CO.render_bundle(bundle, post_type="school_call")
    assert "precip_in: 0.42" in brief
    assert "ONLY numbers you may attribute" in brief
    assert "NO READING TODAY" not in brief


def test_the_suppression_instruction_states_no_snow_line_figure():
    """The mechanism is that the model is not shown the number.

    An earlier version spelled out '14,050' inside the prohibition, which
    hands the figure back and makes it salient. A negation is the weakest
    instruction there is, so the branch must contain no figure at all.
    """
    import re
    from wx import compose as CO
    bundle = {
        "post_for_weekday": "Tuesday", "post_for_date": "2026-09-08",
        "post_for_stamp": "09/08/26", "generated_at": "2026-09-08T05:46:00",
        "season": "fall", "day_type": "school day", "is_late": False,
        "recent_posts": [], "alerts": [], "bands": {}, "missing": [],
        "home_gauge": None,
        "snow_line": {"representative_ft": 14050, "trend": "steady",
                      "start_ft": 14000, "end_ft": 14100, "above_terrain": True,
                      "hours_with_precip": 4, "first_precip_hour": "12:00",
                      "last_precip_hour": "16:00"},
    }
    brief = CO.render_bundle(bundle, post_type="school_call")
    assert "DO NOT STATE A SNOW LINE FIGURE" in brief
    offenders = re.findall(r"\b1[0-9][,.]?\d{3}\b", brief)
    assert not offenders, f"a snow-line figure leaked into the brief: {offenders}"


# --- the brief's road block: issues #30, #32, #33, #34 ---------------------
#
# The road discipline used to live inside `if pass_card` under the heading THE
# PASSES, and it asked for "what the passes are GETTING". So on a day with no
# pass card the brief said nothing about roads at all, and on every other day
# it governed Coal Bank and Molas while saying nothing about the 501, the bus
# run or the pavement in town -- which is where the failing sentences were.

def _bundle(**kw):
    b = {
        "post_for_weekday": "Monday", "post_for_date": "2026-09-21",
        "post_for_stamp": "09/21/26", "generated_at": "2026-09-21T05:46:00",
        "season": "fall", "day_type": "school day", "is_late": False,
        "alerts": [], "bands": {}, "missing": [], "sources": {},
    }
    b.update(kw)
    return b


def test_the_brief_always_states_that_there_is_no_road_status():
    """With or without a pass card. An absence stated does not get filled in."""
    from wx import compose as CO
    from wx import constants as C
    for bundle in (_bundle(), _bundle(pass_card="US-550 north: rain up high.")):
        brief = CO.render_bundle(bundle, "school_call")
        assert "LIVE ROAD STATUS: YOU HAVE NONE" in brief, brief
        assert C.CDOT_STATUS_URL in brief, "must point at CDOT for status"


def test_the_road_block_is_not_scoped_to_the_passes():
    """Every failing sentence was about a valley road, not a pass."""
    from wx import compose as CO
    brief = CO.render_bundle(_bundle(), "school_call")
    block = brief.split("LIVE ROAD STATUS")[1].split("\n\n")[0].lower()
    for road in ("501", "240", "pavement", "florida road"):
        assert road in block, f"{road!r} missing from the road block"


def test_the_brief_never_asks_for_the_present_tense():
    """It asked for "what the passes are GETTING" and got exactly that back.

    2026-09-24: "The passes are getting wet pavement at most."
    """
    from wx import compose as CO
    brief = CO.render_bundle(_bundle(pass_card="US-550 north: rain up high."),
                             "school_call")
    assert "are GETTING" not in brief
    # And the forbidden forms are spelled out rather than gestured at.
    assert "dry roads for the bus run" in brief.lower()
    assert "should" in brief.lower() and "i'd\n     expect" in brief.lower()


def test_the_school_call_task_does_not_invite_a_present_tense_route_claim():
    from wx import compose as CO
    task = [m for m in CO.build_messages(_bundle(), "school_call")
            if m["role"] == "user"][0]["content"]
    assert "which routes are the question" not in task
    assert "what they will GET, never what they are" in task


def test_live_cdot_data_flips_the_instruction():
    from wx import compose as CO
    brief = CO.render_bundle(_bundle(roads={"us550": {"status": "closed"}}),
                             "school_call")
    assert "LIVE ROAD STATUS (CDOT). This IS data." in brief
    assert "YOU HAVE NONE" not in brief


def test_the_four_review_drafts_would_now_be_caught_and_rewritten():
    """Issues #30, #32, #33, #34. The gate saw none of these.

    Two were real violations the composer produced; the other two were
    draft-lint false positives on correctly hedged forecast copy, covered in
    tools/draft-lint.test.mjs. These are the real ones.
    """
    from wx import guardrails as G
    from test_guardrails import GOOD_BUNDLE, GOOD_DRAFT
    for shipped in (
        "Dry roads for the bus run this morning.",
        "The 501, the 240, the 160 into town all look fine for the morning drive.",
    ):
        v, why = G.evaluate(GOOD_BUNDLE, GOOD_DRAFT + " " + shipped)
        assert v == G.BLOCK, f"{shipped!r} -> {why}"
        assert G.text_fixable(why), "a rewrite, not a silent morning"


def test_recent_shapes_come_from_published_posts_not_held_drafts(tmp_path, monkeypatch):
    """Issue: eight consecutive held days, 2026-09-19 to 2026-09-26.

    _recent_post_shapes() used to glob state/drafts, which archives every
    draft whether it published or not. The editor is told the opener and the
    closing question must not reuse the construction of any recent post, so
    from the first hold onward every draft was judged against posts no reader
    had ever seen -- and each hold added another phantom to the avoid list,
    which is why one bad morning became eight. The shapes have to come from
    what was PUBLISHED.
    """
    from wx import bundle

    site = tmp_path / "weather"
    pending = site / "_pending"
    pending.mkdir(parents=True)

    def post(p, name, opener, closer):
        (p / name).write_text(
            '---\ntitle: "t"\ndate: "x"\n---\n\n'
            f"{opener}\n\nmiddle\n\n{closer}\n", encoding="utf-8")

    post(site, "2026-09-18-published.md", "09/18/26 5:45am: PUBLISHED OPENER A", "PUBLISHED CLOSER A?")
    post(site, "2026-09-16-published.md", "09/16/26 5:45am: PUBLISHED OPENER B", "PUBLISHED CLOSER B?")
    for d in ("2026-09-20", "2026-09-22", "2026-09-24"):
        post(pending, f"{d}-held.md", f"{d[5:]} 5:45am: HELD OPENER", "HELD CLOSER?")

    monkeypatch.setenv("WX_SITE_DIR", str(site))
    shapes = bundle._recent_post_shapes()

    assert [s["date"] for s in shapes] == ["2026-09-18", "2026-09-16"]
    blob = repr(shapes)
    assert "HELD" not in blob, "a held draft reached the repetition check"
    # front matter must be stripped, or the "opener" is a title: line
    assert shapes[0]["opened"] == "PUBLISHED OPENER A"
    assert shapes[0]["closed"] == "PUBLISHED CLOSER A?"


class TestForcedRunDoesNotClaimTheDay:
    """Issue: 2026-09-25 has no post at all, published or staged.

    A FORCE_SLOT smoke test at 22:02 on 09-24 composed a school_call for 09-25
    and recorded the slot. Its draft was discarded in commit e6b2bbe, but the
    ledger entry stayed, so every real morning run on 09-25 exited with
    "already went out at 2026-09-24T22:02:12-06:00". A test consumed the
    morning.
    """

    def _at(self, hour, minute=0):
        import datetime
        from zoneinfo import ZoneInfo
        return datetime.datetime(2026, 9, 24, hour, minute,
                                 tzinfo=ZoneInfo("America/Denver"))

    def _clean_env(self, monkeypatch):
        monkeypatch.delenv("WX_DRY_LEDGER", raising=False)
        monkeypatch.delenv("FORCE_SLOT", raising=False)

    def test_forced_outside_the_window_records_nothing(self, monkeypatch):
        from wx import run_forecast as RF
        self._clean_env(monkeypatch)
        assert RF.determine_slot(now=self._at(22, 2), forced="school_call") == "school_call"
        assert RF._dry_ledger() is True

        recorded = []
        monkeypatch.setattr(RF, "_ledger",
                            lambda: type("L", (), {"record": lambda s, *a, **k: recorded.append(a)})())
        RF._record_day({"post_for_date": "2026-09-25"}, "school_call", "pass")
        assert recorded == [], "the smoke test claimed the day again"

    def test_forced_inside_the_window_still_claims_the_slot(self, monkeypatch):
        from wx import run_forecast as RF
        self._clean_env(monkeypatch)
        assert RF.determine_slot(now=self._at(5, 46), forced="school_call") == "school_call"
        assert RF._dry_ledger() is False

        recorded = []
        monkeypatch.setattr(RF, "_ledger",
                            lambda: type("L", (), {"record": lambda s, *a, **k: recorded.append(a)})())
        RF._record_day({"post_for_date": "2026-09-25"}, "school_call", "pass")
        assert len(recorded) == 1, "a real forced run must still be idempotent"

    def test_an_explicit_flag_beats_the_default(self, monkeypatch):
        from wx import run_forecast as RF
        self._clean_env(monkeypatch)
        monkeypatch.setenv("WX_DRY_LEDGER", "false")
        RF.determine_slot(now=self._at(22, 2), forced="school_call")
        assert RF._dry_ledger() is False

    def test_the_forced_log_line_says_whether_it_claimed_the_slot(self, monkeypatch, capsys):
        from wx import run_forecast as RF
        self._clean_env(monkeypatch)
        RF.determine_slot(now=self._at(22, 2), forced="school_call")
        out = capsys.readouterr().out
        assert "OUTSIDE its real window" in out
        assert "will NOT claim the slot" in out


class TestHeldDayStreak:
    """The eight-day outage counted itself nowhere. Now it does."""

    def _mk(self, tmp_path, drafts, published):
        d = tmp_path / "state" / "drafts"
        s = tmp_path / "site" / "weather"
        (s / "_pending").mkdir(parents=True)
        d.mkdir(parents=True)
        for day in drafts:
            (d / f"{day}-school_call.md").write_text("x", encoding="utf-8")
        for day in published:
            (s / f"{day}-post.md").write_text("---\na: 1\n---\nbody\n", encoding="utf-8")
        return str(d.parent), str(s)

    def test_counts_the_run_of_held_days(self, tmp_path):
        from wx import run_forecast as RF
        state, site = self._mk(
            tmp_path,
            drafts=["2026-09-18", "2026-09-19", "2026-09-20", "2026-09-21",
                    "2026-09-22", "2026-09-23", "2026-09-24", "2026-09-25", "2026-09-26"],
            published=["2026-09-18"])
        assert RF.held_day_streak(state_dir=state, site_dir=site) == 8

    def test_a_published_morning_resets_it(self, tmp_path):
        from wx import run_forecast as RF
        state, site = self._mk(tmp_path,
                               drafts=["2026-09-25", "2026-09-26"],
                               published=["2026-09-25", "2026-09-26"])
        assert RF.held_day_streak(state_dir=state, site_dir=site) == 0

    def test_a_held_draft_in_pending_is_not_mistaken_for_published(self, tmp_path):
        """_pending is a subdirectory of the site dir; a held draft there must
        not count as published or the counter always reads 0."""
        from wx import run_forecast as RF
        state, site = self._mk(tmp_path, drafts=["2026-09-26"], published=[])
        import pathlib
        pathlib.Path(site, "_pending", "2026-09-26-held.md").write_text(
            "---\na: 1\n---\nbody\n", encoding="utf-8")
        assert RF.held_day_streak(state_dir=state, site_dir=site) == 1

    def test_the_counter_never_breaks_a_run(self, tmp_path):
        from wx import run_forecast as RF
        assert RF.held_day_streak(state_dir=str(tmp_path / "nope"),
                                  site_dir=str(tmp_path / "also-nope")) == 0


class TestHeldStreakAlarm:
    """heldDays only ever wrote a number into a file somebody had to go read.

    That is the same passivity that let 2026-09-19..26 pass unnoticed. A
    heartbeat cannot catch this failure -- every one of those runs succeeded --
    so the streak needs an alarm of its own.
    """

    def _wire(self, monkeypatch, streak, flags=None):
        from wx import run_forecast as RF
        sent, flagged = [], dict(flags or {})
        monkeypatch.setattr(RF, "held_day_streak", lambda *a, **k: streak)
        monkeypatch.setattr(RF.N, "held_streak_reported",
                            lambda *a, **k: sent.append(a) or {"notified": True})

        class L:
            def flagged(self, day, name): return flagged.get((day, name), False)
            def flag(self, day, name): flagged[(day, name)] = True
        monkeypatch.setattr(RF, "_ledger", lambda *a, **k: L())
        return RF, sent, flagged

    def test_quiet_below_the_threshold(self, monkeypatch):
        """A held draft is normal. Two is not yet a pattern."""
        for streak in (0, 1, 2):
            RF, sent, _ = self._wire(monkeypatch, streak)
            RF._report_held_streak_if_needed()
            assert sent == [], f"alarmed at streak={streak}"

    def test_fires_at_three(self, monkeypatch):
        RF, sent, _ = self._wire(monkeypatch, 3)
        RF._report_held_streak_if_needed()
        assert len(sent) == 1
        assert sent[0][0] == 3

    def test_only_once_a_day(self, monkeypatch):
        RF, sent, _ = self._wire(monkeypatch, 8)
        RF._report_held_streak_if_needed()
        RF._report_held_streak_if_needed()
        RF._report_held_streak_if_needed()
        assert len(sent) == 1, "the forecaster runs hourly; one issue a day"

    def test_a_notify_failure_never_breaks_the_run(self, monkeypatch):
        from wx import run_forecast as RF
        monkeypatch.setattr(RF, "held_day_streak", lambda *a, **k: 9)

        def boom(*a, **k):
            raise RuntimeError("GitHub down")
        monkeypatch.setattr(RF.N, "held_streak_reported", boom)

        class L:
            def flagged(self, *a): return False
            def flag(self, *a): pass
        monkeypatch.setattr(RF, "_ledger", lambda *a, **k: L())
        RF._report_held_streak_if_needed()   # must not raise

    def test_one_issue_per_streak_not_one_per_day(self, monkeypatch):
        """The title is constant so the dedup check collapses a whole streak
        into a single issue. Eight held days must not file eight issues."""
        from wx import notify as N
        monkeypatch.setattr(N, "_repo", lambda: "o/r")
        monkeypatch.setattr(N, "_token", lambda: "t")
        monkeypatch.setattr(N, "_open_issue_titled",
                            lambda repo, token, title: {"number": 41})
        posted = []
        monkeypatch.setattr(N.urllib.request, "urlopen",
                            lambda *a, **k: posted.append(1))
        out = N.held_streak_reported(8, "2026-09-18", "six drafts")
        assert out["notified"] is False and out["reason"] == "already open"
        assert posted == [], "filed a duplicate issue for the same streak"


# --- a drifted run stamps the time it actually is ------------------------------
#
# On 2026-09-27 the school call composed at 6:21 and stamped 5:45am.
# LATE_AFTER_HOUR is 7, so 6:21 is not "late", and the brief handed over the
# published time: 36 minutes that did not happen. Survivable on a dated web
# page, not beside the timestamp Facebook prints on its own.

def _today_bundle(hhmm):
    return {
        "post_for_weekday": "Sunday", "post_for_date": "2026-09-27",
        "post_for_stamp": "09/27/26",
        "generated_at": f"2026-09-27T{hhmm}:00-06:00",
        "season": "fall", "day_type": "weekend", "is_late": False,
        "recent_posts": [], "alerts": [], "bands": {}, "missing": [],
    }


def test_a_0621_run_stamps_621_and_is_not_marked_late():
    from wx import bundle as B
    from wx import compose as CO
    assert B._is_late(6) is False
    brief = CO.render_bundle(_today_bundle("06:21"), post_type="school_call")
    head = brief.split("COMPOSED AT:", 1)[0]
    assert "the stamp's clock time is 6:21am" in head
    assert "Do NOT stamp 5:45am" in head
    assert "RUNNING LATE" not in brief
    assert "late" not in head.lower(), "is_late owns that word and its apology"


def test_a_0552_run_still_stamps_545():
    from wx import compose as CO
    brief = CO.render_bundle(_today_bundle("05:52"), post_type="school_call")
    assert "when the post GOES OUT, about 5:45am" in brief
    assert "5:52am" not in brief.split("COMPOSED AT:", 1)[0]


def test_an_early_run_is_not_drifted():
    from wx import compose as CO
    brief = CO.render_bundle(_today_bundle("05:05"), post_type="school_call")
    assert "when the post GOES OUT, about 5:45am" in brief
    assert "Do NOT stamp" not in brief


def test_a_0410_run_stamps_410_and_is_not_told_the_time_passed():
    """The window opens at 04:00 now. Stamping 5:45am at 04:10 would claim a
    time an hour and a half out, beside Facebook's own timestamp."""
    from wx import compose as CO
    brief = CO.render_bundle(_today_bundle("04:10"), post_type="school_call")
    head = brief.split("COMPOSED AT:", 1)[0]
    assert "the stamp's clock time is 4:10am" in head
    assert "Do NOT stamp 5:45am" in head
    assert "already passed" not in head, "5:45am has not happened yet"
    assert "ahead of it" in head


def test_a_0621_run_still_gets_the_late_wording():
    from wx import compose as CO
    head = CO.render_bundle(_today_bundle("06:21"),
                            post_type="school_call").split("COMPOSED AT:", 1)[0]
    assert "that time has already passed" in head
    assert "ahead of it" not in head


def test_the_run_up_to_545_keeps_the_promise():
    from wx import compose as CO
    for hhmm in ("05:00", "05:05", "05:36", "05:52"):
        brief = CO.render_bundle(_today_bundle(hhmm), post_type="school_call")
        assert "when the post GOES OUT, about 5:45am" in brief, hhmm
        assert "Do NOT stamp" not in brief, hhmm


def test_the_early_allowance_edge_is_0500():
    from wx import compose as CO
    head = CO.render_bundle(_today_bundle("04:59"),
                            post_type="school_call").split("COMPOSED AT:", 1)[0]
    assert "the stamp's clock time is 4:59am" in head
    assert "Do NOT stamp 5:45am" in head
    brief = CO.render_bundle(_today_bundle("05:00"), post_type="school_call")
    assert "Do NOT stamp" not in brief


def test_minutes_before_mirrors_minutes_past():
    from wx import compose as CO
    assert CO._minutes_before("2026-09-27T04:10:00-06:00", "5:45am") == 95
    assert CO._minutes_before("2026-09-27T05:00:00-06:00", "5:45am") == 45
    assert CO._minutes_before("2026-09-27T06:21:00-06:00", "5:45am") == 0
    for iso, pub in ((None, "5:45am"), ("garbage", "5:45am"),
                     ("2026-09-27T04:10:00", "25:00am"),
                     ("2026-09-27T04:10:00", "5:45"), ("2026-09-27T04:10:00", None)):
        assert CO._minutes_before(iso, pub) == 0, (iso, pub)


def test_the_2156_evening_run_is_never_drift_stamped():
    """It writes the NEXT morning's post. Without _writing_for_today it would
    be told to stamp 9:56pm on a 5:45am school call."""
    from wx import compose as CO
    brief = CO.render_bundle(_evening_written_bundle(), post_type="school_call")
    head = brief.split("COMPOSED AT:", 1)[0]
    assert "about 5:45am" in head
    assert "9:56pm" not in head and "Do NOT stamp" not in head


def test_minutes_past_reads_both_halves_of_the_clock():
    from wx import compose as CO
    assert CO._minutes_past("2026-09-27T06:21:00-06:00", "5:45am") == 36
    assert CO._minutes_past("2026-09-27T21:56:00-06:00", "9:45pm") == 11
    assert CO._minutes_past("2026-09-27T12:30:00-06:00", "12:15pm") == 15
    assert CO._minutes_past("2026-09-27T00:10:00-06:00", "12:00am") == 10
    assert CO._minutes_past("2026-09-27T05:05:00-06:00", "5:45am") == 0
    for iso, pub in ((None, "5:45am"), ("garbage", "5:45am"),
                     ("2026-09-27T06:21:00", "25:00am"),
                     ("2026-09-27T06:21:00", "5:45"), ("2026-09-27T06:21:00", None)):
        assert CO._minutes_past(iso, pub) == 0, (iso, pub)

# ---------------------------------------------------------------- cron <-> window mapping ----
def _coverage(hours, offset_hours):
    """-> (live, dead, missing) local hours for a UTC hour range.

    `hours` is a Python range of UTC hours; cron "10-15" is range(10, 16).
    Returns the UTC hours that land inside SCHOOL_CALL_WINDOW at this offset,
    the UTC hours that can never post at this offset, and any window hours the
    range fails to reach at all. The window is read from the module that owns
    it, so moving SCHOOL_CALL_WINDOW moves these tests with it.
    """
    lo, hi = C.SCHOOL_CALL_WINDOW
    live, dead = [], []
    for h in hours:
        local = (h + offset_hours) % 24
        (live if lo <= local < hi else dead).append(h)
    covered = {(h + offset_hours) % 24 for h in live}
    missing = sorted(set(range(lo, hi)) - covered)
    return live, dead, missing


def test_morning_cron_range_covers_the_window_at_both_offsets():
    """The arithmetic, with no file IO and no dependence on today's date.

    WHY THIS EXISTS. On 2026-09-29 the morning range was 10-16, whose top two
    hours could not post under EITHER offset: 15Z and 16Z are 09 and 10 local
    in MDT, both past the window close, and 16Z is 09 local in MST. Nothing
    was broken, so nothing complained; the range was simply paying for four
    runs a day that could never produce a post.

    The opposite mistake is the dangerous one. 10-14 is optimal at UTC-6 and
    silently drops 08 local the day MST begins, which is a real lost school
    call on a date nobody will connect to a cron edit months earlier. Both
    rejected candidates are asserted below so that "optimising" the range
    later fails here instead of in November.

    Deliberately offset-explicit rather than asking zoneinfo what today is: a
    date-dependent test in a repo with no CI goes red on a morning nobody is
    watching, and 2026-03-08 falls inside the range anyway.
    """
    live, dead, missing = _coverage(range(10, 16), -6)      # MDT
    assert live == [10, 11, 12, 13, 14]
    assert dead == [15]                                      # 09 local, past the close
    assert missing == []

    live, dead, missing = _coverage(range(10, 16), -7)      # MST
    assert live == [11, 12, 13, 14, 15]
    assert dead == [10]                                      # 03 local, before the open
    assert missing == []

    # The two tempting wrong answers, each losing one end of the window.
    assert _coverage(range(10, 15), -7)[2] == [8], "10-14 must lose 08 local at UTC-7"
    assert _coverage(range(11, 16), -6)[2] == [4], "11-15 must lose 04 local at UTC-6"


def test_workflow_morning_cron_agrees_with_the_arithmetic():
    """The shipped cron, read from the YAML, must satisfy the test above.

    The arithmetic test can pass while the workflow says something else, which
    is exactly how the 10-16 range survived: the reasoning lived in a comment
    and nothing compared it to the file. This reads the hour field back out of
    forecast.yml rather than restating it, so editing the cron without editing
    the window (or vice versa) fails here.
    """
    yaml = pytest.importorskip("yaml")
    path = os.path.join(os.path.dirname(__file__), "..", ".github", "workflows", "forecast.yml")
    if not os.path.exists(path):
        pytest.skip("forecast.yml not reachable from this working directory")
    with open(path, encoding="utf-8") as fh:
        doc = yaml.safe_load(fh)
    # PyYAML resolves the bare `on:` key to the boolean True. That is correct, not a typo.
    schedule = (doc.get(True) if doc.get(True) is not None else doc.get("on"))["schedule"]

    ranges = []
    for entry in schedule:
        fields = entry["cron"].split()
        minute, hour = fields[0], fields[1]
        # The morning cron is the clustered one: several minutes per hour over an
        # hour RANGE. The evening cron is also a range, but only two minutes.
        if len(minute.split(",")) >= 3 and "-" in hour:
            lo, hi = (int(x) for x in hour.split("-"))
            ranges.append(range(lo, hi + 1))
    assert len(ranges) == 1, "expected exactly one clustered morning cron, got %r" % (ranges,)

    for offset in (-6, -7):
        live, dead, missing = _coverage(ranges[0], offset)
        assert missing == [], "UTC%+d: window hour(s) %r never reached" % (offset, missing)
        assert live, "UTC%+d: no slot in the morning cron can post" % offset
        # One dead hour each way is unavoidable for a single expression serving
        # both offsets; more than one means the range drifted wider again.
        assert len(dead) == 1, "UTC%+d: expected exactly 1 dead hour, got %r" % (offset, dead)


def test_a_life_safety_post_spends_the_scheduled_slot_too(monkeypatch):
    """Jan 1-2 2027: a school call that became a life-safety post recorded only
    `life_safety`, so determine_slot() found `school_call` still open and every
    hourly run from 5 to 8am composed, reviewed and staged a new storm post."""
    monkeypatch.delenv("WX_DRY_LEDGER", raising=False)
    with _TempState():
        bundle = {"post_for_date": "2026-09-08", "scheduled_slot": "school_call"}
        RF._record_day(bundle, "life_safety", "review")
        assert LG.done("2026-09-08", "life_safety")
        assert LG.done("2026-09-08", "school_call")
        assert RF.determine_slot(now=_at(6, 2)) is None


def test_an_ordinary_post_records_only_its_own_slot(monkeypatch):
    monkeypatch.delenv("WX_DRY_LEDGER", raising=False)
    with _TempState():
        RF._record_day({"post_for_date": "2026-09-08"}, "school_call", "pass")
        assert set(LG.load()["2026-09-08"]) == {"school_call"}
