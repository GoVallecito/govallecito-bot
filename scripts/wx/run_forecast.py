"""
Orchestrator. The entry point GitHub Actions calls.

FLOW
  slot check -> build bundle -> hard precondition gate -> compose -> guardrails
  -> review panel (fact checker + editor -> magistrate, looping; see
     review_panel.py) -> publish on approval, else hold for a human
  -> log the forecast for tomorrow's verification

Like the existing bot's main.py, this runs hourly and checks the clock itself
in America/Denver rather than trusting a fixed UTC cron, so the 5:45am promise
survives both DST transitions without anyone editing YAML twice a year.
"""

import argparse
import json
import os
import sys
from datetime import datetime, timedelta as _timedelta
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from wx import bundle as B          # noqa: E402
from wx import compose as CO        # noqa: E402
from wx import constants as C       # noqa: E402
from wx import guardrails as G      # noqa: E402
from wx import notify as N         # noqa: E402
from wx import publish as P         # noqa: E402
from wx import sanitize as SAN     # noqa: E402
from wx import site as SITE        # noqa: E402
from wx import render_forecast_card as RC  # noqa: E402
from wx import email_digest as ED   # noqa: E402
from wx import verify as V          # noqa: E402
from wx import review_panel as RP    # noqa: E402

TZ = ZoneInfo(C.TIMEZONE)

# The model used when the WX_MODEL repo variable is unset. claude-sonnet-4-5
# was retired on 2026-11-30 (every call answered 404 from then on, so no
# forecast, verify or storm-watch draft could be written). Its documented
# replacement is claude-sonnet-5-5, which is also cheaper per token.
DEFAULT_MODEL = "claude-sonnet-5-5"
# Kept for the tests and for anything that still wants the nominal hour, but
# the clock check no longer uses it. See C.SLOT_WINDOWS and the comment there.
SLOT_HOURS = {C.SCHOOL_CALL_HOUR: "school_call", C.EVENING_HOUR: "evening"}


def _enabled_slots():
    """Which slots actually post. Defaults to the school call alone.

    The research is blunt that cadence beats brilliance: one post a day that
    never misses beats three that are erratic. The evening slot gets switched
    on by setting WX_SLOTS once the morning one has gone a month without
    failing.
    """
    raw = (os.environ.get("WX_SLOTS") or "school_call").strip()
    return {s.strip() for s in raw.split(",") if s.strip()}


def slot_for_hour(hour):
    """The slot whose WINDOW contains this local hour, or None.

    Windows, not exact hours. The reason is in C.SLOT_WINDOWS: GitHub drops
    most scheduled runs, so requiring hour == 5 lost half of the first week.
    """
    for slot, (lo, hi) in C.SLOT_WINDOWS.items():
        if lo <= hour < hi:
            return slot
    return None


def determine_slot(now=None, forced=None, ledger=None):
    forced = forced or os.environ.get("FORCE_SLOT")
    if forced in ("school_call", "evening", "storm_setup", "totals", "life_safety"):
        # A forced run outside the slot's real window is a smoke test, and a
        # smoke test must not claim the day.
        #
        # THE BUG THIS FIXES: on 2026-09-24 at 22:02 a FORCE_SLOT smoke test
        # composed a school_call for 2026-09-25 and recorded the slot in the
        # ledger. Its draft was then thrown away (commit e6b2bbe, "wx: discard
        # smoke-test draft"), but the ledger entry stayed, so every real run on
        # 09-25 exited with "school_call for 2026-09-25 already went out at
        # 2026-09-24T22:02:12-06:00". 09-25 has no post at all, published or
        # staged: a test consumed the morning.
        lo, hi = C.SLOT_WINDOWS.get(forced, (None, None))
        at = now or datetime.now(TZ)
        in_window = lo is not None and lo <= at.hour < hi
        if not in_window and os.environ.get("WX_DRY_LEDGER") is None:
            os.environ["WX_DRY_LEDGER"] = "true"
        dry = _dry_ledger()
        where = ("inside" if in_window else "OUTSIDE") + " its real window"
        print(f"FORCE_SLOT={forced} -- skipping the clock check. "
              f"{at:%Y-%m-%d %H:%M %Z} is {where}; this run "
              + ("will NOT claim the slot (WX_DRY_LEDGER)."
                 if dry else "WILL claim the slot in the ledger."))
        return forced
    now = now or datetime.now(TZ)
    slot = slot_for_hour(now.hour)

    if slot is None:
        windows = ", ".join(f"{k} {lo}:00-{hi}:00" for k, (lo, hi)
                            in sorted(C.SLOT_WINDOWS.items()))
        print(f"{now:%Y-%m-%d %H:%M %Z} is outside every posting window "
              f"({windows} local). Exiting.")
        _report_miss_if_needed(now, ledger=ledger)
        return None

    if slot not in _enabled_slots():
        print(f"{slot} is not in WX_SLOTS ({sorted(_enabled_slots())}); skipping.")
        # Still worth checking, or the 19:00-22:00 evening hours would be a
        # blind spot for the morning miss alarm while the evening slot is off.
        _report_miss_if_needed(now, ledger=ledger)
        return None

    # Idempotency. A four hour window means several runs can land inside it;
    # exactly one of them may post. The ledger entry is written after a draft
    # exists, so a run that aborts on missing data leaves the day open.
    LG = _ledger(ledger)
    target = _target_date(now)
    if LG.done(target, slot):
        prior = (LG.load().get(target) or {}).get(slot) or {}
        print(f"{slot} for {target} already went out at {prior.get('at')}; "
              f"nothing to do.")
        return None

    lo, hi = C.SLOT_WINDOWS[slot]
    if now.hour > lo:
        print(f"NOTE: running at {now:%H:%M}, inside the {lo}:00-{hi}:00 window "
              f"but later than the {lo}:00 target. Posting anyway, flagged late.")
    return slot


def _ledger(injected=None):
    if injected is not None:
        return injected
    from wx import ledger as _lg
    return _lg


def _target_date(now):
    """The date a post is FOR. Must match bundle.build's own rule exactly."""
    from datetime import timedelta
    target = now.date() + timedelta(days=1) if now.hour >= 12 else now.date()
    return target.isoformat()


def _report_miss_if_needed(now, ledger=None):
    """Turn a silent miss into a signal, exactly once per day.

    THE FAILURE THIS EXISTS FOR: between 2026-08-31 and 2026-09-07 the school
    call went out on three days of eight. Nothing anywhere said so. Every run
    exited zero, every workflow was green, and the absence of a post looked
    identical to a day with nothing to say. Five missing mornings were only
    found by counting files in state/drafts a week later.

    A monitoring rule worth keeping: alert on the ABSENCE of the expected
    thing, not only on the presence of an error. Errors were never the
    problem here.
    """
    LG = _ledger(ledger)
    slot = "school_call"
    if slot not in _enabled_slots():
        return
    lo, hi = C.SLOT_WINDOWS[slot]
    # Only report once the window has genuinely closed, and only for the rest
    # of that day. A 2am run must not report the morning that has not happened.
    if not (hi <= now.hour < 23):
        return
    today = now.date().isoformat()
    if LG.done(today, slot) or LG.flagged(today, "miss_reported"):
        return
    streak = LG.missing_since(
        (now.date() - _timedelta(days=7)).isoformat(), slot, today) + [today]
    LG.flag(today, "miss_reported")
    print(f"MISS: no {slot} went out for {today}. Recent misses: {streak}")
    try:
        N.miss_reported(slot, today, streak)
    except Exception as exc:  # noqa: BLE001
        print(f"[notify] miss report failed: {exc}")
    # A missed day is also a day that published nothing, so the streak may have
    # crossed its threshold on a morning that never composed at all.
    _report_held_streak_if_needed(now=now, ledger=ledger)


HELD_STREAK_ALARM_AT = 3


def _report_held_streak_if_needed(now=None, ledger=None):
    """Turn a run of held days into a signal, at most once a day.

    held_day_streak() has counted this since the 2026-09 outage, but it only
    ever wrote the number into state/forecast-status.md, where it waits for
    somebody to go and read it. That is the same passivity that let eight days
    pass: the information existed and nothing carried it.

    Deliberately a different alarm from _report_miss_if_needed. That one fires
    when NO draft exists -- the schedule did not run, or every run aborted.
    This one fires when drafts exist and none of them reach the site, which is
    the failure a heartbeat cannot see, because every one of those runs
    succeeded.
    """
    streak = held_day_streak()
    if streak < HELD_STREAK_ALARM_AT:
        return
    now = now or C.local_now()
    today = now.date().isoformat()
    LG = _ledger(ledger)
    if LG.flagged(today, "held_streak_reported"):
        return
    LG.flag(today, "held_streak_reported")

    last_published, pending = None, None
    try:
        import glob
        pub = sorted(glob.glob(os.path.join(SITE.site_dir(), "20*.md")), reverse=True)
        last_published = os.path.basename(pub[0])[:10] if pub else "none on file"
        pending = ", ".join(SITE.list_pending()) or "nothing"
    except Exception:  # noqa: BLE001 -- detail is a nicety, the alarm is not
        pass

    print(f"HELD STREAK: {streak} consecutive days drafted and published nothing.")
    try:
        N.held_streak_reported(streak, last_published, pending)
    except Exception as exc:  # noqa: BLE001
        print(f"[notify] held-streak report failed: {exc}")


class LLMError(RuntimeError):
    """A model-call failure, translated into something actionable."""

    HINTS = {
        401: ("The API rejected the key. Nothing on your side was changed by "
              "storing it here - a secret is a read-only copy and cannot revoke "
              "the original. Almost always this is the pasted VALUE: a trailing "
              "newline, a leading space, a partial copy, or a key from a "
              "different account. Re-paste it (select the whole value, no "
              "surrounding whitespace). Do NOT regenerate a key other systems "
              "share - that would break them; create an additional key instead."),
        403: ("Authenticated but not permitted. The key is probably scoped to a "
              "workspace without access to this model."),
        404: ("Model not found. Check the WX_MODEL variable - the default is "
              f"{DEFAULT_MODEL}. A retired model also answers 404: see "
              "https://platform.claude.com/docs/en/about-claude/model-deprecations"),
        429: ("Rate limited or out of credit. The key is VALID; this is a "
              "quota or spend-limit issue, not an auth issue."),
        400: ("The request was rejected as malformed. Usually the model name."),
    }

    def __init__(self, status, body, model):
        self.status, self.body, self.model = status, body, model
        hint = self.HINTS.get(status, "Unexpected response from the API.")
        super().__init__(f"HTTP {status} calling model {model}. {hint}\n"
                         f"API said: {body}")


def request_body(model, max_tokens, system, messages):
    """The Messages API request, shaped for claude-sonnet-5-5 (2026-12-02).

    - No ``temperature``: Sonnet 5 and later answer 400 to any sampling
      parameter. The callers' ``temperature`` argument is kept so their
      intent (writer 0.7, review panel 0.2) stays readable, but is not sent.
    - Thinking off (``between_tools``, the lowest setting; ``disabled`` is a
      400). Sonnet 4.5 never thought, and thinking is billed as output, so this
      keeps each call about the size it was. With no tools it never thinks.
    - Effort ``high``: the API default, set explicitly as the migration guide
      asks. ``between_tools`` is only accepted at low, medium or high.
    """
    return {
        "model": model, "max_tokens": max_tokens, "system": system,
        "messages": messages,
        "thinking": {"type": "between_tools"},
        "output_config": {"effort": "high"},
    }


def _llm_from_env(model=None, temperature=0.7, max_tokens=2600):
    """Anthropic by default. Returns a callable(messages) -> str.

    Kept tiny and swappable on purpose -- everything upstream of this is
    provider-agnostic and offline-testable.
    """
    import urllib.request

    # .strip() is not cosmetic. Secrets are stored byte-for-byte, and a
    # trailing newline or leading space from a paste is the single most common
    # cause of a 401 that looks like a bad key but is not.
    key = (os.environ.get("ANTHROPIC_API_KEY") or "").strip()
    if not key:
        raise RuntimeError("ANTHROPIC_API_KEY is not set")
    model = (model or os.environ.get("WX_MODEL") or DEFAULT_MODEL).strip()

    def call(messages):
        system = next(m["content"] for m in messages if m["role"] == "system")
        user = [m for m in messages if m["role"] != "system"]
        body = json.dumps(request_body(model, max_tokens, system, user)).encode()
        req = urllib.request.Request(
            "https://api.anthropic.com/v1/messages", data=body,
            headers={"content-type": "application/json", "x-api-key": key,
                     "anthropic-version": "2023-06-01"})
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                payload = json.loads(resp.read().decode())
        except urllib.error.HTTPError as exc:
            # Surface WHICH failure this is. A traceback ending in "401" tells
            # you almost nothing; the API's own message distinguishes a bad key
            # from a wrong model name from a spend limit. The response body
            # never contains the key itself.
            try:
                body = exc.read().decode("utf-8", "replace")[:600]
            except Exception:  # noqa: BLE001
                body = ""
            raise LLMError(exc.code, body, model) from None
        # Why the model stopped. "max_tokens" means the reply was cut off, which
        # is the leading suspect for the review panel's unreadable JSON.
        call.last_stop_reason = payload.get("stop_reason")
        return "".join(b.get("text", "") for b in payload.get("content", []))

    call.last_stop_reason = None
    return call


def run(slot=None, llm=None, first_30_days=None, site_dir=None, dry_bundle=None,
        review_llm=None):
    now = datetime.now(TZ)
    slot = slot or determine_slot(now)
    if slot is None:
        return 0

    if first_30_days is None:
        first_30_days = (os.environ.get("WX_FIRST_30_DAYS") or "true").lower() \
            not in ("false", "0", "no")

    print(f"=== Vallecito forecast: {slot} @ {now:%Y-%m-%d %H:%M %Z} ===")

    cal_offset, calibrated = V.current_calibration()
    print(f"snow-line calibration: offset={cal_offset}ft active={calibrated}")

    bundle = dry_bundle or B.build(calibration_offset_ft=cal_offset)
    # The morning post could not see its own track record until now: the score
    # lived in forecast_log.json and only run_verify.py ever read it across.
    if bundle.get("verified_yesterday") is None:
        try:
            bundle["verified_yesterday"] = V.last_scored()
        except Exception as exc:  # noqa: BLE001
            # Never let the track record take down a morning.
            print(f"[forecast] track record unavailable ({type(exc).__name__}: {exc})")
            bundle["verified_yesterday"] = None

    problems = G.require_or_abort(bundle)
    if problems:
        # The dead-man switch. Silence is recoverable; a 5:45am forecast built
        # on half its inputs is not.
        print("ABORT -- preconditions not met, posting nothing:")
        for p in problems:
            print(f"  - {p}")
        # The dead-man switch firing is the case that most needs an explanation:
        # a silent 5:45am with no post and no reason is indistinguishable from
        # the agent being broken.
        write_status("aborted, data unavailable", "\n".join(problems), bundle, slot,
                     hint="No post went out, deliberately. A forecast built on "
                          "half its inputs is worse than silence at 5:45am. If "
                          "this repeats, check state/selftest-latest.md for which "
                          "source is down.")
        return 0

    if bundle.get("life_safety_alerts") and slot in ("school_call", "evening"):
        events = sorted({a["event"] for a in bundle["life_safety_alerts"]})
        print(f"life-safety alert(s) active {events} -- composing as life_safety")
        # Remember the slot this run was scheduled for. determine_slot() checks
        # the ledger under THAT name, so the day must be spent under it too
        # (see _record_day), or every later run in the window composes again.
        bundle["scheduled_slot"] = slot
        slot = "life_safety"

    if llm is None:
        try:
            llm = _llm_from_env()
        except RuntimeError as exc:
            # A missing key is a configuration state, not a bug. Crashing here
            # produced a red X whose only explanation lived in a log that is
            # genuinely hard to read after the fact.
            write_status("not configured", str(exc), bundle, slot,
                         hint="Add ANTHROPIC_API_KEY under Settings > Secrets and "
                              "variables > Actions > Secrets. Nothing else is missing.")
            print(f"ABORT -- {exc}")
            return 0
    if review_llm is None and RP.enabled():
        try:
            # Low temperature: reviewers and the magistrate should be the same
            # judge every morning. WX_REVIEW_MODEL lets the panel run on a
            # stronger model than the writer.
            # 5200, not the writer's 2600 (both raised ~30% for Sonnet 5.5's
            # tokenizer, which counts the same text as more tokens): the magistrate lists up to eight
            # required changes, each quoting a sentence and its replacement.
            review_llm = _llm_from_env(model=os.environ.get("WX_REVIEW_MODEL"),
                                       temperature=0.2, max_tokens=5200)
        except RuntimeError:
            review_llm = llm
    try:
        text = CO.compose(bundle, llm, post_type=slot)
    except LLMError as exc:
        write_status(f"model call failed (HTTP {exc.status})", str(exc), bundle, slot,
                     hint=LLMError.HINTS.get(exc.status, ""))
        print(f"ABORT -- {exc}")
        return 0

    # Strip the machine tells before the gate sees it, so the guardrail's
    # dash check only fires if the sanitizer somehow missed something.
    text = SAN.clean(text)

    verdict, reasons = G.evaluate(bundle, text, first_30_days=first_30_days,
                                  calibrated=calibrated)
    print(f"guardrails: {verdict.upper()}")
    for r in reasons:
        print(f"  - {r}")

    # One rewrite, when the gate objected to the writing rather than the data.
    # See guardrails.text_fixable for why this exists: 2026-09-08 produced a
    # complete, accurate, on-time forecast and published nothing because of one
    # sentence. A silent morning is the exact failure this rebuild was for.
    if verdict == G.BLOCK and G.text_fixable(reasons) and llm is not None:
        print("BLOCK is about the wording, not the data. Rewriting once.")
        try:
            retry = SAN.clean(CO.compose(bundle, llm, post_type=slot,
                                         extra_instruction=G.correction_note(reasons)))
        except LLMError as exc:
            print(f"  rewrite failed ({exc}); keeping the original draft")
            retry = None
        if retry:
            v2, r2 = G.evaluate(bundle, retry, first_30_days=first_30_days,
                                calibrated=calibrated)
            print(f"guardrails after rewrite: {v2.upper()}")
            for r in r2:
                print(f"  - {r}")
            if v2 != G.BLOCK:
                print("rewrite cleared the gate")
                text, verdict, reasons = retry, v2, r2
            else:
                # Keep the rewrite anyway: it is the model's better attempt and
                # it is what a reviewer should be reading. Say plainly that two
                # passes both failed, which is a different signal from one.
                text, verdict = retry, v2
                reasons = r2 + ["a rewrite was attempted and was blocked too"]

    # --- the review panel ------------------------------------------------
    # Two reviewers and a magistrate, looping, in place of a human. Only a
    # data BLOCK skips it: a forecast missing a band or the alert feed cannot
    # be fixed by editing, and the panel must not be asked to try.
    panel = None
    title = None
    site_only = False
    data_block = verdict == G.BLOCK and not G.text_fixable(reasons)
    if RP.enabled() and not data_block:
        print("review panel: fact checker + editor -> magistrate")
        try:
            panel = RP.run_panel(bundle, text, slot=slot, writer_llm=llm,
                                 review_llm=review_llm or llm,
                                 calibrated=calibrated,
                                 recent_bodies=_recent_published_bodies(site_dir))
        except Exception as exc:  # noqa: BLE001
            # Up to a dozen API calls: a timeout or a dropped connection is
            # likelier here than anywhere else in the run. Whatever it is, the
            # draft still goes to a human rather than dying with the run.
            why = getattr(exc, "status", None) or type(exc).__name__
            print(f"review panel failed ({exc}); holding for a human")
            panel = None
            reasons = reasons + [f"review panel could not run: {why}"]
            verdict = G.BLOCK if verdict == G.BLOCK else G.REVIEW
        if panel is not None:
            _write_panel_transcript(panel, bundle, slot)
            text = panel["text"]
            if panel["approved"]:
                # Belt and braces: the exact approved text goes through the
                # deterministic gate once more. The magistrate can clear the
                # judgement calls; it can never clear a hard BLOCK.
                v3, r3 = G.evaluate(bundle, text, first_30_days=False,
                                    calibrated=calibrated)
                if v3 == G.BLOCK:
                    verdict = G.BLOCK
                    reasons = r3 + ["magistrate approved, but the rule gate blocks "
                                    "the approved text"]
                elif G.holds_past_panel(r3):
                    # The panel judges writing; it cannot know what the
                    # website shows. Without the site's lake forecast the
                    # Vallecito numbers are Open-Meteo's, so a person looks.
                    verdict = G.REVIEW
                    reasons = r3 + ["magistrate approved, but govallecito.com's "
                                    "lake forecast was missing, so this is held "
                                    "for a person"]
                else:
                    print(f"MAGISTRATE APPROVED ({panel['reason']}); publishing "
                          "to the website")
                    verdict, reasons = G.PASS, [panel["reason"]] + r3
                    title = panel.get("title") or None
                    # The panel replaces the human for the website. Facebook and
                    # email stay behind WX_FIRST_30_DAYS until that is flipped.
                    site_only = first_30_days
            else:
                verdict = G.BLOCK if verdict == G.BLOCK else G.REVIEW
                reasons = [f"review panel: {panel['reason']}"] + [
                    r for r in reasons if not r.startswith("first-30-days")]

    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "draft.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    _archive_draft(text, bundle, slot, verdict)

    with open(os.path.join("output", "bundle.json"), "w", encoding="utf-8") as fh:
        json.dump(bundle, fh, indent=2, default=str)

    if verdict in (G.BLOCK, G.REVIEW):
        return _hold_for_review(text, verdict, reasons, bundle, slot, site_dir)

    if site_only:
        return _publish_site_only(text, reasons, bundle, slot, title, site_dir)

    # The day is now spent for this slot. On the publish path this stays where
    # it always was, before the post goes out: a second run inside the window
    # must not compose a different post for the same morning. An abort before
    # this line deliberately leaves the day open for a retry. The held and
    # blocked paths record their day inside _hold_for_review instead, and only
    # once a human has actually been told.
    _record_day(bundle, slot, verdict)

    # The site write is best effort and comes first, so a failure here is
    # visible in the log while the Facebook post still goes out. It writes into
    # this repo's own tree, which the workflow commits, so publishing needs no
    # second credential. See wx/site.py.
    if _site_publish_allowed():
        try:
            paths = SITE.publish(text, bundle, slot, title=title, out_dir=site_dir)
            print(f"site post -> {paths['post']}")
            print(f"site feed -> {paths['feed']}")
        except Exception as exc:  # noqa: BLE001
            print(f"[site] publish failed, posting anyway: {exc}")
    else:
        print("site publish skipped (WX_SITE_PUBLISH=false or a manual dry run)")

    # The card is best-effort: a rendering failure must not cost the forecast.
    card = None
    try:
        card = RC.render(RC.card_data_from_bundle(bundle),
                         os.path.join("output", "card.png"))
        print(f"card -> {card}")
    except Exception as exc:  # noqa: BLE001
        print(f"[card] render failed, posting text only: {exc}")

    result = (P.post_photo_to_page(text, card) if card else P.post_to_page(text))
    print(f"page: {result}")

    recipients = ED.load_recipients()
    if recipients:
        subject, plain, html = ED.render(text, bundle, card)
        print(f"email: {ED.send(subject, plain, html, recipients, card)}")
    if os.environ.get("FB_GROUP_ID"):
        print(f"group: {P.post_to_group(_group_caption(slot))}")

    fid = V.record_forecast(bundle, _predicted_ranges(bundle),
                            post_id=result.get("id"))
    print(f"logged forecast {fid} for tomorrow's verification")
    return 0


def _publish_site_only(text, reasons, bundle, slot, title, site_dir):
    """The panel-approved path while Facebook is still gated: the website is
    the whole publish, so the day is spent only once the post is really in the
    feed. A skipped publish (manual dry run) leaves the day open for the real
    scheduled run; a failed one falls back to a human so the approved text is
    not lost."""
    if not _site_publish_allowed():
        print("MAGISTRATE APPROVED, but site publish is off for this run "
              "(WX_SITE_PUBLISH=false or a manual dry run). Nothing published; "
              "the day is left open.")
        write_status("approved by review panel, NOT published (dry run)",
                     "\n".join(reasons), bundle, slot, draft=text)
        return 0
    try:
        paths = SITE.publish(text, bundle, slot, title=title, out_dir=site_dir)
    except Exception as exc:  # noqa: BLE001
        print(f"::error::site publish failed after approval: {exc}")
        return _hold_for_review(text, G.REVIEW,
                                [f"approved by the review panel, but the site "
                                 f"publish failed: {exc}"] + reasons,
                                bundle, slot, site_dir)
    print(f"site post -> {paths['post']}")
    print(f"site feed -> {paths['feed']}")
    _record_day(bundle, slot, G.PASS)
    _mirror_to_facebook(paths["post"], bundle, slot)
    write_status("published to website (approved by review panel)",
                 "\n".join(reasons), bundle, slot, draft=text,
                 hint="Email stays off until WX_FIRST_30_DAYS is set to false. "
                      "Facebook gets this post only if its slot is in "
                      "WX_FB_AUTO_SLOTS, or via the facebook-post workflow. "
                      "The panel transcript is in state/panel/.")
    try:
        fid = V.record_forecast(bundle, _predicted_ranges(bundle), post_id=None)
        print(f"logged forecast {fid} for tomorrow's verification")
    except Exception as exc:  # noqa: BLE001 -- the post is out; bookkeeping only
        print(f"[verify] could not log forecast: {exc}")
    return 0


def _fb_auto_slots():
    """Slots whose panel-approved post also goes to the Facebook Page on its
    own, from WX_FB_AUTO_SLOTS (comma separated). Empty by default: until a
    slot is named here, Facebook is reached only by a person running the
    facebook-post workflow. This is deliberately NOT DRY_RUN, which also gates
    the conditions bot, emergency alerts, the storm watch and the verification
    post; naming a slot here publishes that slot and nothing else."""
    raw = os.environ.get("WX_FB_AUTO_SLOTS") or ""
    return {s.strip() for s in raw.split(",") if s.strip()}


def _mirror_to_facebook(post_path, bundle, slot):
    """Post the just-published site post to the Page, if the slot is allowlisted.

    The body is read back off the file the site now serves, not taken from
    memory, so the Page cannot drift from the website. Never raises: the site
    post is already out and the day already spent, so a Facebook failure is a
    warning pointing at the manual workflow, not a crashed run.
    """
    allowed = _fb_auto_slots()
    if slot not in allowed:
        print(f"facebook: {slot} is not in WX_FB_AUTO_SLOTS "
              f"({sorted(allowed) or 'empty'}); not posting. Use the "
              "facebook-post workflow to mirror it by hand.")
        return
    date = bundle.get("post_for_date") or bundle.get("local_date")
    name = f"fb:{slot}"
    try:
        LG = _ledger()
        if LG.flagged(date, name):
            print(f"facebook: {slot} for {date} is already on the Page; not "
                  "posting again.")
            return
        body = SITE.read_post(post_path)["body"]
        result = P.post_to_page(body, force_live=True)
        post_id = (result or {}).get("id")
        if not post_id:
            raise RuntimeError(f"no post id in the Graph reply ({result!r})")
        LG.flag(date, name)
        print(f"facebook: posted {slot} for {date} to the Page: {post_id}")
    except Exception as exc:  # noqa: BLE001 -- the site post is already out
        print(f"::warning::facebook auto-post of {slot} for {date} failed: "
              f"{exc}. The website post is live. Mirror it by hand with the "
              "facebook-post workflow (mode: post).")


def _site_publish_allowed():
    if os.environ.get("WX_SITE_PUBLISH", "true").strip().lower() == "false":
        return False
    # A dispatched run (the external trigger or a manual "Run workflow")
    # publishes unless dry_run=true was passed; the input default is "false"
    # since 2026-09-29. The `or "true"` below only fires if DRY_RUN is empty,
    # which forecast.yml cannot produce for a dispatch. Scheduled runs read
    # vars.DRY_RUN, which only governs Facebook and must not stop the site.
    if (os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"
            and (os.environ.get("DRY_RUN") or "true").strip().lower() == "true"):
        return False
    return True


def _recent_published_bodies(site_dir=None, n=2):
    """The last n published post bodies, newest first, for the editor."""
    try:
        import glob
        d = site_dir or SITE.site_dir()
        paths = sorted(glob.glob(os.path.join(d, "20*.md")), reverse=True)[:n]
        return [SITE.read_post(p).get("body", "") for p in paths]
    except Exception:  # noqa: BLE001
        return []


def _write_panel_transcript(panel, bundle, slot):
    d = os.path.join(_state_dir(), "panel")
    name = f"{bundle.get('post_for_date') or bundle.get('local_date')}-{slot}.md"
    try:
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, name), "w", encoding="utf-8") as fh:
            fh.write(RP.transcript(panel, bundle, slot))
        print(f"panel transcript -> {os.path.join(d, name)}")
    except Exception as exc:  # noqa: BLE001
        print(f"[panel] could not write transcript: {exc}")


def _dry_ledger():
    """True when this run must not claim the day in the ledger.

    Set automatically for a FORCE_SLOT run outside the slot's real window (see
    determine_slot), or by hand with WX_DRY_LEDGER=true for any dry exercise of
    the pipeline. An explicit WX_DRY_LEDGER always wins over the default.
    """
    return (os.environ.get("WX_DRY_LEDGER") or "").strip().lower() in ("1", "true", "yes")


def _record_day(bundle, slot, verdict):
    """Mark the slot done for the day the post was FOR."""
    if _dry_ledger():
        print(f"[ledger] WX_DRY_LEDGER set -- NOT recording {slot} for "
              f"{bundle.get('post_for_date') or bundle.get('local_date')}. "
              f"The next in-window run for this date will compose normally.")
        return
    date = bundle.get("post_for_date") or bundle.get("local_date")
    # A school call or evening run that became a life-safety post spends the
    # slot it was scheduled as, as well as life_safety. Jan 1-2 2027: only
    # life_safety was recorded, determine_slot() kept finding school_call
    # open, and every hourly run from 5 to 8am composed a new storm post
    # (three full review panels each), published one at 6am and held another
    # at 7am, until Open-Meteo rate-limited the 8am run.
    slots = [slot]
    scheduled = bundle.get("scheduled_slot")
    if scheduled and scheduled != slot:
        slots.append(scheduled)
    for name in slots:
        try:
            _ledger().record(date, name, note=verdict)
        except Exception as exc:  # noqa: BLE001 -- never lose a post over bookkeeping
            print(f"[ledger] record failed: {exc}")


def _hold_for_review(text, verdict, reasons, bundle, slot, site_dir):
    """Stage the draft, tell a human, and only then spend the day.

    THE BUG THIS FIXES. The ledger entry used to be written before the notify
    attempt, and the attempt's result was thrown away. So one failed POST spent
    the slot permanently: every later run inside the window saw "already went
    out" and did nothing, the workflow exited 0, and the only record of the
    failure was a return value nobody read, in a log `tee` truncated 56 times a
    day. 2026-09-16 and 09-17 each produced a draft no issue was opened for,
    and nothing anywhere went red.

    Two changes, and neither is sufficient alone. The day is spent only after a
    human has been told, so the next run inside the window retries. And a
    failure returns non-zero, which fails the step, which skips the
    `if: success()` heartbeat, which is what makes healthchecks.io notice.
    """
    state = "blocked" if verdict == G.BLOCK else "held for review"
    print(("BLOCKED -- nothing published" if verdict == G.BLOCK
           else "HELD FOR REVIEW") + " -- draft saved to output/draft.txt")
    # A review gate nobody sees is not a safety mechanism. Open an issue so the
    # held draft actually reaches a human.
    _stage_for_site(text, bundle, slot, site_dir)
    result = N.review_requested(text, verdict, reasons, bundle, slot=slot) or {}
    for_date = bundle.get("post_for_date") or bundle.get("local_date")

    # One held draft is a bad morning and this issue is the whole response to
    # it. Several in a row is a different problem with a different fix, so it
    # gets its own alarm rather than another copy of this one.
    _report_held_streak_if_needed()

    if not result.get("notified"):
        why = result.get("reason") or "unknown"
        # Outside Actions there is no GITHUB_TOKEN and there never was one. The
        # draft has just been printed in full, there is nothing to retry and
        # nothing to alarm about, so a local or dry run does not get to look
        # like a fault. Inside Actions the token is always present, so a
        # failure there is real and must go red.
        if os.environ.get("GITHUB_ACTIONS") != "true":
            print(f"[notify] not running under Actions ({why}); "
                  "draft printed above rather than filed.")
            write_status(state, "\n".join(reasons), bundle, slot, draft=text)
            _record_day(bundle, slot, verdict)
            return 0
        write_status(f"{state}, NOT ANNOUNCED", "\n".join(reasons), bundle, slot,
                     draft=text,
                     hint=(f"The review issue for {for_date} could not be opened "
                           f"({why}). The draft is in state/drafts/ and staged "
                           f"in site/weather/_pending/, and the day has "
                           f"deliberately NOT been marked done, so the next run "
                           f"inside the window retries the notification. Check "
                           f"Settings > Actions > Workflow permissions is "
                           f"'Read and write'."))
        print(f"::error::review issue for {for_date} was not opened: {why}")
        return 1

    write_status(state, "\n".join(reasons), bundle, slot, draft=text)
    _record_day(bundle, slot, verdict)
    return 0


def _stage_for_site(text, bundle, slot, site_dir=None):
    """Park a held or blocked draft where a human can promote it in one step.

    Recomposing a held draft later would produce a different post from
    different data, so the thing that gets reviewed has to be the thing that
    gets published. Staging keeps them the same object.
    """
    try:
        path = SITE.stage(text, bundle, slot, out_dir=site_dir)
        print(f"staged for review -> {path}")
        print("  promote with: python scripts/wx/promote_draft.py "
              f"{bundle.get('post_for_date') or bundle.get('local_date')}")
    except Exception as exc:  # noqa: BLE001
        print(f"[site] could not stage draft: {exc}")


def held_day_streak(state_dir=None, site_dir=None):
    """Consecutive days, newest first, that produced a draft but no published post.

    THE SILENCE THIS ENDS: the forecaster composed a draft every morning from
    2026-09-19 to 2026-09-26 and the panel held all eight. Every run exited
    zero, every log looked ordinary, and nothing anywhere counted. One held
    draft is a bad morning; eight in a row is a broken pipeline, and the only
    way to tell them apart is to count.

    A day is held when state/drafts has a draft for it and site/weather has no
    post for it. The walk stops at the first day that published, so a normal
    morning resets the counter to 0.
    """
    import glob
    import re as _re
    try:
        drafts = {_re.match(r"(\d{4}-\d{2}-\d{2})", os.path.basename(p)).group(1)
                  for p in glob.glob(os.path.join(state_dir or _state_dir(), "drafts", "*.md"))
                  if _re.match(r"\d{4}-\d{2}-\d{2}", os.path.basename(p))}
        published = {_re.match(r"(\d{4}-\d{2}-\d{2})", os.path.basename(p)).group(1)
                     for p in glob.glob(os.path.join(site_dir or SITE.site_dir(), "20*.md"))
                     if _re.match(r"\d{4}-\d{2}-\d{2}", os.path.basename(p))}
    except Exception:  # noqa: BLE001 -- a counter must never break a run
        return 0
    streak = 0
    for day in sorted(drafts, reverse=True):
        if day in published:
            break
        streak += 1
    return streak


def write_status(state, detail, bundle=None, slot=None, hint=None, draft=None):
    """Leave a readable record of what this run did, committed to the repo.

    The self-test learned this the hard way: GitHub's raw logs sit behind
    short-lived signed URLs and the API log endpoint needs a token, so a failure
    is oddly hard to read after the fact. This runs twice a day, so it needs the
    same treatment even more.
    """
    import os as _os
    path = _os.path.join(_state_dir(), "forecast-status.md")
    L = [f"# Forecast run: {state}", ""]
    L.append(f"When: {C.local_now().isoformat(timespec='seconds')} (Mountain)")
    if slot:
        L.append(f"Slot: `{slot}`")
    held = held_day_streak()
    L.append(f"heldDays: {held}")
    if held > 2:
        L.append("")
        L.append(f"> **STANDING FAILURE: {held} consecutive days held, nothing published.** "
                 "This is a pipeline problem, not a run of bad drafts. Check the panel "
                 "transcripts in `state/panel/` for the same objection repeating, and "
                 "`site/weather/_pending/` for what is stacking up.")
    L.append("")
    if detail:
        L.append("## Detail")
        L.append("")
        L.append("```")
        L.append(str(detail).strip()[:3000])
        L.append("```")
        L.append("")
    if hint:
        L.append(f"**What to do:** {hint}")
        L.append("")
    if bundle:
        sl = (bundle.get("snow_line") or {}).get("representative_ft")
        L.append("## What the data looked like")
        L.append("")
        L.append(f"- Snow line: {sl if sl else 'no precipitation forecast'}")
        L.append(f"- Alerts: {[a['event'] for a in (bundle.get('alerts') or [])] or 'none'}")
        L.append(f"- Missing sources: {bundle.get('missing') or 'none'}")
        if bundle.get("pass_card"):
            L.append("- Pass forecast: built")
        L.append("")
    if draft:
        L.append("## Draft")
        L.append("")
        L.append("```")
        L.append(draft.strip()[:6000])
        L.append("```")
    try:
        _os.makedirs(_os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(L) + "\n")
        print(f"Wrote {path}")
    except Exception as exc:  # noqa: BLE001
        print(f"could not write status file: {exc}")


def _state_dir():
    """Where state files go.

    Deliberately relative to the working directory, not to __file__. The
    workflow runs from the repo root so this resolves identically there, but a
    test running in a tmpdir no longer reaches back into the real repo. It did:
    the suite wrote fixture drafts into state/drafts/ and overwrote a genuine
    one, which is a much worse failure than it looks - the archive is the thing
    a person reads to judge the voice.
    """
    import os as _os
    return _os.environ.get("WX_STATE_DIR") or "state"


def _archive_draft(text, bundle, slot, verdict):
    """Keep every draft in state/drafts/ so a week of them reads in one place.

    The review issues are the notification; this is the archive. Reading seven
    drafts side by side is how the voice actually gets tuned, and scrolling
    seven separate issues is a worse way to do it.
    """
    import os as _os
    d = _os.path.join(_state_dir(), "drafts")
    name = f"{bundle.get('post_for_date', bundle.get('local_date'))}-{slot}.md"
    try:
        _os.makedirs(d, exist_ok=True)
        with open(_os.path.join(d, name), "w", encoding="utf-8") as fh:
            fh.write(f"# {bundle.get('post_for_weekday')}, "
                     f"{bundle.get('post_for_date')}, {slot}\n\n")
            fh.write(f"Verdict: `{verdict}` | Snow line: "
                     f"{(bundle.get('snow_line') or {}).get('representative_ft', 'n/a')} | "
                     f"Alerts: {[a['event'] for a in (bundle.get('alerts') or [])] or 'none'}\n\n")
            fh.write("---\n\n")
            fh.write(text.strip() + "\n")
        print(f"Archived draft -> state/drafts/{name}")
    except Exception as exc:  # noqa: BLE001
        print(f"could not archive draft: {exc}")


def _group_caption(slot):
    return {"school_call": "Latest on the snow line and the roads this morning.",
            "evening": "A look at the next few days.",
            "totals": "What actually fell overnight.",
            "life_safety": "Heads up -- details in the post."}.get(slot, "Latest forecast.")


def _predicted_ranges(bundle):
    """What we will score ourselves against tomorrow.

    Derived from the band totals actually shown, widened into the kind of range
    a post states. Scoring against a range we published is the honest version;
    scoring against a raw model number we never said would be flattering and
    meaningless.
    """
    out = {}
    for key in C.BAND_ORDER:
        b = (bundle.get("bands") or {}).get(key) or {}
        s = b.get("summary") or {}
        total = s.get("total_snow_in")
        if total is None:
            continue
        lo = max(0.0, round(total * 0.6, 1))
        hi = round(total * 1.5, 1) if total > 0 else 0.5
        out[key] = {"snow_low_in": lo, "snow_high_in": hi, "model_total_in": total}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slot", nargs="?", default=None)
    ap.add_argument("--site-dir", default=None)
    args = ap.parse_args()
    return run(slot=determine_slot(forced=args.slot), site_dir=args.site_dir)


if __name__ == "__main__":
    try:
        _code = main()
    except Exception:
        import traceback
        _tb = traceback.format_exc()
        print(_tb)
        write_status("crashed", _tb)
        _code = 1
    sys.exit(_code)
