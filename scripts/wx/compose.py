"""
The composer: data bundle + persona prompt -> post text.

Two design decisions worth stating.

FIRST, the bundle is rendered to compact, labelled text rather than dumped as
raw JSON. A model handed 500 hourly rows will find patterns in them that are
not there. A model handed "Vallecito, 7,650 ft: 0.42in snow 6pm-midnight, snow
line about 7,200 falling" reasons about the actual forecast. The rendering is
where a lot of the quality lives.

SECOND, the composer is told what it does NOT have. Every missing source is
listed explicitly in the prompt, because an absence that is stated does not get
filled in, and an absence that is merely implied does.

The LLM call is injected rather than hardcoded so the whole pipeline is
testable offline and so swapping providers later touches one function.
"""

import datetime as _dt
import json
import re
import os

from . import constants as C
from .passes import gust_range

PROMPT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prompts")


def load_system_prompt():
    with open(os.path.join(PROMPT_DIR, "system.md"), encoding="utf-8") as fh:
        return fh.read()


# The publication time each slot is stamped for. Only stated where it is
# actually known: 5:45am is the school call's promise, the same figure the TASK
# line below hands the writer, so both read it from here and cannot drift. For
# any other slot the brief says what the stamp time is NOT, which is what the
# reviewers were missing, rather than inventing a clock nobody has agreed on.
_PUBLISH_TIME = {"school_call": "5:45am"}


def _clock(iso):
    """'2026-09-25T07:40:00-06:00' -> '7:40am'. None if it will not parse."""
    try:
        t = _dt.datetime.fromisoformat(iso)
    except (TypeError, ValueError):
        return None
    return f"{t.hour % 12 or 12}:{t.minute:02d}{'am' if t.hour < 12 else 'pm'}"


# How far past a slot's published time a run may compose and still stamp that
# time. A few minutes is the honest slack of a job that started on schedule;
# beyond it the stamp states the real clock time instead.
STAMP_DRIFT_MINUTES = 10

# How far AHEAD of a slot's published time a run may compose and still stamp
# that time. Deliberately not STAMP_DRIFT_MINUTES: the two directions are not
# the same kind of wrong. A late run stamping the promise denies a commitment it
# already missed, so it gets ten minutes of slack. An early run stamping the
# promise is simply making the promise, which is what the run-up to 5:45am is
# for, so it gets the whole run-up -- 45 minutes, exactly the 05:00 that
# SCHOOL_CALL_WINDOW opened at before 2026-09-28. Past that it is no longer a
# run-up: a 04:10 run would be claiming a time an hour and a half out.
EARLY_STAMP_ALLOWANCE_MINUTES = 45


def _minutes_past(iso, published):
    """Minutes the ISO time `iso` is past the clock time `published` ('5:45am')
    on the same day. 0 when it is not past, or when either will not parse."""
    try:
        t = _dt.datetime.fromisoformat(iso)
        p = str(published).strip().lower()
        hm, half = p[:-2], p[-2:]
        h, m = (int(x) for x in hm.split(":"))
        if half not in ("am", "pm") or not (1 <= h <= 12 and 0 <= m < 60):
            return 0
    except (TypeError, ValueError):
        return 0
    pub = (h % 12 + (12 if half == "pm" else 0)) * 60 + m
    return max(0, t.hour * 60 + t.minute - pub)


def _minutes_before(iso, published):
    """Minutes the ISO time `iso` is BEFORE the clock time `published`
    ('5:45am') on the same day. The mirror of _minutes_past: 0 when it is not
    before, or when either will not parse."""
    try:
        t = _dt.datetime.fromisoformat(iso)
        p = str(published).strip().lower()
        hm, half = p[:-2], p[-2:]
        h, m = (int(x) for x in hm.split(":"))
        if half not in ("am", "pm") or not (1 <= h <= 12 and 0 <= m < 60):
            return 0
    except (TypeError, ValueError):
        return 0
    pub = (h % 12 + (12 if half == "pm" else 0)) * 60 + m
    return max(0, pub - (t.hour * 60 + t.minute))


def _writing_for_today(bundle):
    """Is this run composing the post for the same day it is running on?

    Not optional. An evening run at 21:56 writes the NEXT morning's post, and
    without this check it would be told to stamp 9:56pm on a 5:45am post.
    """
    try:
        ran = _dt.datetime.fromisoformat(bundle.get("generated_at")).date()
    except (TypeError, ValueError):
        return False
    return ran.isoformat() == str(bundle.get("post_for_date") or "")


def _stamp_time_lines(bundle, post_type):
    """What the stamp's clock time IS, stated rather than left to be derived.

    Two cases that want opposite answers. A run that is late goes out when it
    finishes, so its stamp carries roughly the time it is writing; handing it
    5:45am would be the exact pretence RUNNING LATE exists to prevent, the post
    claiming the time it missed in the same breath as admitting it missed it.
    Every other run goes out at its slot's published time, which for the school
    call is 5:45am and for anything else is not a figure anyone has agreed on.

    In every case the brief states the answer outright. Telling the model
    how to work the time out would put COMPOSED AT back in play, and the review
    panel is told COMPOSED AT is never evidence about the stamp.
    """
    if bundle.get("is_late"):
        now = _clock(bundle.get("generated_at"))
        tail = f"is {now}" if now else "is the time it finishes"
        return ["  -> This run is late, so the post goes out as it finishes and",
                f"     the stamp's clock time {tail}, not the usual time."]
    when = _PUBLISH_TIME.get(post_type)
    # Drifted but not late: a 6:21 run is inside the hour LATE_AFTER_HOUR
    # forgives, so it used to stamp 5:45am, 36 minutes that did not happen.
    # Survivable on a dated web page; not beside Facebook's own timestamp.
    # Says nothing about lateness: is_late owns that word and its apology.
    # Looks both ways since the window opened at 04:00 on 2026-09-28: a 04:10
    # run stamping 5:45am would claim a time that has not happened yet.
    late = _minutes_past(bundle.get("generated_at"), when) if when else 0
    early = _minutes_before(bundle.get("generated_at"), when) if when else 0
    drifted = (late > STAMP_DRIFT_MINUTES
               or early > EARLY_STAMP_ALLOWANCE_MINUTES)
    if when and _writing_for_today(bundle) and drifted:
        now = _clock(bundle.get("generated_at"))
        why = ("this run is ahead of it"
               if early > EARLY_STAMP_ALLOWANCE_MINUTES
               else "that time has already passed")
        return [f"  -> This post goes out as it finishes, so the stamp's clock "
                f"time is {now}.",
                f"     Do NOT stamp {when}; {why}."]
    hint = f", about {when}" if when else ""
    return [f"  -> The stamp's clock time is when the post GOES OUT{hint},",
            "     not when you are writing. It is never the COMPOSED AT time below."]


LAKE_LABEL = "Vallecito (the lake): from govallecito.com's lake forecast"


def _lake_forecast_lines(bundle):
    """The site's lake high and low, or the loud statement that it is missing.

    Always one of the two. The bundle records the source either way, so a
    bundle with neither (a hand-built test dict) prints nothing.
    """
    lake = bundle.get("lake_forecast")
    src = (bundle.get("sources") or {}).get("site_forecast")
    if lake:
        L = [f"{LAKE_LABEL.upper()} (as of {lake.get('asof')}). THESE are the "
             "Vallecito high and low.",
             "govallecito.com prints these exact numbers, so the post must too:"]
        for d in lake.get("days") or []:
            def side(name):
                x = d[name]
                rng = x.get("range")
                return (f"{name} {x['value']}"
                        + (f" (range {rng[0]}-{rng[1]})" if rng else ""))
            L.append(f"  {d['weekday']} {d['date']}: {side('high')}, {side('low')}")
        L += [
            "  -> Quote a Vallecito, lake or 'up here' temperature EXACTLY as given:",
            "     'a high of 47', 'down to 22 by morning'. When a number is given, do",
            "     not round it into 'upper 40s' or 'mid 40s'. Where a range is given",
            "     you may say 'between 42 and 46' instead of the single number.",
            "  -> Durango, Bayfield and the Weminuche keep their own numbers from the",
            "     bands below. Only the lake's high and low come from here.",
            "",
        ]
        return L
    if src is not None and not src.get("ok"):
        return [
            "VALLECITO (THE LAKE): GOVALLECITO.COM'S LAKE FORECAST IS UNAVAILABLE "
            f"({src.get('error')}).",
            "  -> The Vallecito temperatures in the band below are Open-Meteo's, not",
            "     the website's, and may not match what govallecito.com shows. This",
            "     draft will be held for a person to check before it goes anywhere.",
            "  -> Do not mention the website's forecast and do not guess its numbers.",
            "",
        ]
    return []


def _local(iso):
    """An ISO time from the alert feed as a Denver datetime, or None."""
    if not iso:
        return None
    try:
        t = _dt.datetime.fromisoformat(str(iso).replace("Z", "+00:00"))
    except ValueError:
        return None
    if t.tzinfo is None:
        return None
    return t.astimezone(_tz())


def _tz():
    from zoneinfo import ZoneInfo
    return ZoneInfo(C.TIMEZONE)


def _say(t):
    return t.strftime("%A %b %-d, %-I:%M%p").replace("AM", "am").replace("PM", "pm")


def _alert_says(a):
    """The alert's own WHAT / IMPACTS lines, word for word and attributed.

    Jan 1 2027: the warning said 8 to 16 inches and "travel could be very
    difficult to impossible", but the brief printed only the headline, so the
    post gave the models' 3 to 6" and never the Weather Service's numbers.
    """
    text = " ".join((a.get("description") or "").split())
    out = []
    for key in ("WHAT", "IMPACTS"):
        m = re.search(r"\* " + key + r"\.\.\.(.*?)(?=\* [A-Z]+\.\.\.|$)", text)
        if m and m.group(1).strip():
            out.append(f"NWS {key} (the Weather Service's own words; if you use "
                       f"them, attribute them to the NWS and keep them apart "
                       f"from the model numbers): {m.group(1).strip()}")
    return out


def _alert_timing(a, generated_at):
    """When an alert starts and ends, in words the writer can't misread.

    The feed's `expires` is when the message is replaced, not when the hazard
    ends, so it is never offered as an end. An alert whose onset is still
    ahead is "not yet in effect": on Jan 1 2027 the draft called a warning
    that began the next morning "in effect" (held after three rounds).
    """
    onset, ends = _local(a.get("onset")), _local(a.get("ends"))
    now = _local(generated_at)
    out = []
    if onset and now and onset > now:
        out.append(f"STARTS {_say(onset)}. NOT YET IN EFFECT: say it starts "
                   f"then, never that it is in effect now.")
    elif onset:
        out.append(f"in effect since {_say(onset)}")
    else:
        out.append("start time: not given")
    if ends:
        out.append(f"ENDS {_say(ends)}")
    else:
        out.append("end time: not given in the alert. Take it from the "
                   "headline above if it says one, otherwise give no end time.")
    return out


def render_bundle(bundle, post_type="school_call"):
    """Turn the bundle into the compact brief the model actually reads."""
    L = []
    A = L.append

    A(f"POST TYPE: {post_type}")
    A(f"THIS POST IS FOR: {bundle.get('post_for_weekday')}, "
      f"{bundle.get('post_for_date')}")
    A(f"  -> Open with the stamp {bundle.get('post_for_stamp')} and, if you name")
    A(f"     the day, it is {bundle.get('post_for_weekday')}. Use no other weekday.")
    # The clock time in the stamp had nowhere to come from. The brief handed
    # over the DATE and stopped, so the model invented a time and the review
    # panel, reading the same brief, had nothing to check it against -- and
    # reached for COMPOSED AT, which sits two lines below. On 2026-09-25 both
    # the fact checker and the magistrate called a correct 5:52am stamp
    # "fabricated (claims 5:52am when composed at 9:56pm)", and the magistrate
    # rejected the post partly on that. Same failure as the road block: an
    # absence that is merely implied gets filled in.
    for line in _stamp_time_lines(bundle, post_type):
        A(line)
    A(f"COMPOSED AT: {bundle.get('generated_at')} (this is NOT necessarily the")
    A("  date OR the time the post is for. An evening run writes tomorrow's")
    A("  post, and the stamp above is the one to use.)")
    A(f"SEASON: {bundle.get('season')}")
    A(f"DAY TYPE: {bundle.get('day_type')} (approximate calendar, hedge it)")
    if bundle.get("day_type") == "school day" and post_type == "school_call":
        # The writer's task says this; the fact checker sees only the brief, and
        # held 2026-12-11 for "the 6:30 decision time is not in the brief".
        A("  SCHOOL DECISION: the districts decide by 6:30. That is a standing")
        A("     fact you may state. Never announce a closure or a delay.")
    if bundle.get("day_type") != "school day" and post_type == "school_call":
        A("  -> There is no school run to write about. Do NOT open with a bus,")
        A("     a district decision, or the drive in. Write the same forecast")
        A("     for whoever is actually out today: the drive to town, the boat")
        A("     ramp, hunting camp, the trail, the yard work window.")
    # Only the school call has a publication time to miss, and only it can say
    # "this morning" about the post it is in. The gate is here as well as in
    # bundle._is_late() because the wording below is morning-specific: an
    # evening look must never carry it, however is_late was arrived at.
    if bundle.get("is_late") and post_type == "school_call":
        A(f"RUNNING LATE: composed at hour {bundle.get('composed_hour')}, past the")
        A(f"  {_PUBLISH_TIME['school_call']} promise. Say so plainly in the first"
          " line, one short")
        A("  clause, no apology and no explanation, then move on. Write that")
        A("  clause fresh; do not reuse the wording a previous late post used.")
    A("")

    # Anti-repetition. Three consecutive drafts opened "Morning, its <day>."
    # and closed with a near identical question to the reader.
    recent = bundle.get("recent_posts") or []
    if recent:
        A("YOUR LAST FEW POSTS OPENED AND CLOSED LIKE THIS:")
        for r in recent:
            A(f"  {r.get('date')} opened: {r.get('opened')}")
            A(f"  {r.get('date')} closed: {r.get('closed')}")
        A("  -> These exact sentences are forbidden. Do not reuse their")
        A("     construction with different numbers or nouns swapped in.")
        A("     A new opener, a new pivot, a new closing question, every day.")
        A("")

    # --- alerts first: they change what kind of post this is ---
    alerts = bundle.get("alerts") or []
    if alerts:
        A("ACTIVE NWS ALERTS (from the Grand Junction office):")
        for a in alerts:
            zones = ", ".join(a.get("zones", []))
            zone_note = ""
            if zones == C.ZONE_VALLECITO:
                zone_note = "  [COZ019 ONLY, Vallecito and up, NOT Durango/Bayfield]"
            elif zones == C.ZONE_ANIMAS:
                zone_note = "  [COZ022 ONLY, Durango/Bayfield, NOT Vallecito]"
            A(f"  - {a['event']} ({zones}){zone_note}")
            A(f"    {a.get('headline','')}")
            for line in _alert_timing(a, bundle.get("generated_at")):
                A(f"    {line}")
            for line in _alert_says(a):
                A(f"    {line}")
        A("")
    else:
        A("ACTIVE NWS ALERTS: none for COZ019 or COZ022.")
        A("")

    # --- the snow line: the signature number ---
    sl = bundle.get("snow_line")
    if not sl:
        A("SNOW LINE: no precipitation forecast, so no snow line. Do not state one.")
        A("")
    else:
        if sl.get("above_terrain"):
            # Accurate and useless. See snowline.TERRAIN_CEILING_FT: the figure
            # is a real freezing level minus a real melt offset, but it sits
            # above the highest peak in the San Juans, so it describes ground
            # nobody stands on. Nine days of posts printed one, and to a local
            # reader a snow line above the summits reads as a broken
            # instrument even when the arithmetic behind it is right.
            # No figure appears in this branch, deliberately, not even as an
            # example of what not to write. The entire mechanism here is that
            # the model is not shown the number; spelling it out inside a
            # prohibition hands it back and makes it salient, and a negation
            # is the weakest instruction there is.
            A("SNOW LINE: higher today than anywhere anybody here goes.")
            A("  -> DO NOT STATE A SNOW LINE FIGURE. Not in feet, not rounded,")
            A("     not approximate, not 'well up above the passes'. You have")
            A("     not been given the number. It is above the passes, above")
            A("     the Weminuche, above every road, trail and drainage anyone")
            A("     is on today, so it is rain for all of them and the figure")
            A("     tells a reader nothing. Say that plainly, all rain")
            A("     everywhere including up high, and move on to what actually")
            A("     matters today.")
        else:
            A("SNOW LINE (derived, UNCALIBRATED HEURISTIC, hedge it):")
            A(f"  representative {sl['representative_ft']} ft, {sl['trend']} "
              f"({sl['start_ft']} -> {sl['end_ft']} ft)")
            A(f"  precipitating hours: {sl['hours_with_precip']}, "
              f"{sl['first_precip_hour']} to {sl['last_precip_hour']}")
        A("")
        types = bundle.get("precip_type_by_band") or {}
        A("PRECIP TYPE BY BAND:")
        for key in C.BAND_ORDER:
            t = types.get(key)
            if t:
                A(f"  {t['label']} ({t['elevation_ft']} ft): {t['precip_type']} "
                  f"[{t['feet_above_snow_line']:+d} ft vs line]")
        A("")

    # --- the lake's own high and low: govallecito.com's number ---
    for line in _lake_forecast_lines(bundle):
        A(line)
    lake_from_site = bool(bundle.get("lake_forecast"))

    # --- per-band forecast ---
    A("FORECAST BY ELEVATION BAND (Open-Meteo, elevation-corrected):")
    for key in C.BAND_ORDER:
        b = bundle.get("bands", {}).get(key) or {}
        if not b.get("ok"):
            A(f"  {key}: UNAVAILABLE. Do not forecast for this band")
            continue
        s = b.get("summary") or {}
        A(f"  {b['label']} ({b['elevation_ft']} ft, zone {b['nws_zone']}):")
        A(f"    next 48h totals: {s.get('total_snow_in', 0)}in snow, "
          f"{s.get('total_precip_in', 0)}in liquid")
        # Vallecito's temperatures are NOT printed here when the site's are
        # in hand. Two sets of lake temperatures in one brief is how a post
        # ends up quoting the one the website does not show.
        no_temps = key == "vallecito" and lake_from_site
        if no_temps:
            A("    temperatures: NOT HERE. Use the VALLECITO (THE LAKE) high and "
              "low above, and only those.")
        for blk in (s.get("blocks") or [])[:8]:
            temp = ("" if no_temps
                    else f"{blk['temp_f_min']}-{blk['temp_f_max']}F, ")
            A(f"    {blk['from']} -> {blk['to']}: {temp}"
              f"snow {blk['snow_in']}in, liquid {blk['precip_in']}in, "
              f"gusts {gust_range(blk['gust_mph_max'] or 0)}mph, pop {blk['pop_max']}%")
    A("")

    # --- model disagreement: this IS the uncertainty statement ---
    dis = bundle.get("model_disagreement")
    if dis:
        A(f"MODEL DISAGREEMENT at Vallecito (next 48h): {dis['level']}")
        A(f"  liquid precipitation (rain plus melted snow): {dis['all_liquid']} inches")
        A(f"  snowfall: {dis['all_snow']} inches")
        A(f"  judged on {dis['basis']}: {dis['low_model']} {dis['low_in']}in ... "
          f"{dis['high_model']} {dis['high_in']}in "
          f"(spread {dis['spread_in']}in)")
        A("  -> Name the models and their disagreement. Do not average them.")
        A("")

    # --- ground truth ---
    home = bundle.get("home_snotel")
    if home:
        A(f"HOME SNOTEL ({home['name']}, {home['elev_ft']} ft):")
        # 2026-09-19: "The Vallecito SNOTEL is showing 4\" on the ground still
        # from earlier this week," after a week the snow line sat above every
        # summit in the range. The ultrasonic depth sensor reads grass, frost
        # heave and its own noise as a few inches all summer. Snow that
        # actually lies on the ground has water in it, so a depth with no SWE
        # behind it is not snow and must never reach the post as snow.
        swe = home.get("swe_in")
        depth = home.get("snow_depth_in")
        if swe is None or swe < 0.1:
            A(f"  No snow on the ground at the SNOTEL (no snow water). "
              f"temp {home['temp_f']}F (as of {home['as_of']})")
            A("  -> Do not quote a SNOTEL snow depth today. Any depth the "
              "sensor shows without snow water is sensor noise.")
        else:
            A(f"  SWE {swe}in, {home['pct_of_median']}% of median, "
              f"depth {depth}in, temp {home['temp_f']}F "
              f"(as of {home['as_of']})")
    # The only gauge number the post is allowed to use, and usually there
    # is not one. 2026-09-17 said the snow stake at the house was "still
    # sitting at 5 inches" on an all-rain day with the snow line at 14,000 ft.
    # Nothing was behind it. Saying the hole is there is the fix: an
    # absence that is stated does not get filled in.
    gauge = bundle.get("home_gauge")
    if gauge:
        A("VALLECITO GAUGE AND STAKE (hand-entered for this morning). These are")
        A("the ONLY numbers you may attribute to the gauge or the stake:")
        for k, v in gauge.items():
            if k == "for_date" or v is None:
                continue
            A(f"  {k}: {v}")
        A("")
    else:
        A("VALLECITO GAUGE AND STAKE: NO READING TODAY.")
        A("  -> Nobody entered one, so do not mention the gauge or the stake")
        A("     today, and do not invent a personal detail in its place. Do not")
        A("     write 'the gauge caught / showed / read ...' at all today, and")
        A("     if a reviewer's suggested wording does, that wording is wrong.")
        A("")

    basin = bundle.get("basin")
    if basin:
        A(f"BASIN ({basin['basin']}): {basin['pct_of_median']}% of median "
          f"across {basin['station_count']} stations, range {basin['range']}")
    if bundle.get("snotel"):
        A("OTHER SNOTEL:")
        for k, s in bundle["snotel"].items():
            if k == C.HOME_SNOTEL or s.get("swe_in") is None:
                continue
            A(f"  {s['name']} ({s['elev_ft']}ft): {s['swe_in']}in SWE, "
              f"{s['pct_of_median']}% of median")
    A("")

    flow = bundle.get("streamflow") or {}
    live_flow = {k: v for k, v in flow.items() if v.get("cfs") is not None}
    if live_flow:
        A("STREAMFLOW:")
        for k, v in live_flow.items():
            A(f"  {v['name']}: {v['cfs']} cfs")
    res = bundle.get("reservoir")
    if res:
        A(f"VALLECITO RESERVOIR: {res['storage_af']} AF, {res['pct_full']}% of full pool"
          + (f", elev {res['elevation_ft']} ft" if res.get("elevation_ft") else ""))
    A("")

    # --- roads: the absence that was never stated --------------------------
    #
    # This block is unconditional and it is about every road, not only the
    # passes. Both of those were the bug.
    #
    # The road discipline used to live inside `if pass_card` under the heading
    # THE PASSES. A model applies a constraint to what the constraint names, so
    # it governed Coal Bank and Molas and said nothing about the 501, the 240,
    # the bus run or the pavement in town -- which is where four of the last
    # five drafts put their road claim. 2026-09-21 opened a paragraph with
    # "Dry roads for the bus run this morning," which is almost word for word
    # one of the examples system.md lists as forbidden.
    #
    # The old wording also said "say what the passes are GETTING," and got back
    # "The passes are getting wet pavement at most." That was the instruction
    # working as written. Present progressive is present tense, and a reader
    # can drive up and disprove it, which is the persona's own test. Nothing
    # here is phrased in the present.
    #
    # Same mechanism as the gauge block above, for the same reason: an absence
    # that is stated does not get filled in. sources["roads"] has been ok=false
    # every morning since CDOT withdrew public feed registration, but roads is
    # written into the bundle outside record(), so it never enters
    # bundle["missing"] and the DATA YOU DO NOT HAVE list below has never once
    # mentioned it. The forbidden forms are spelled out rather than gestured
    # at, because "do not report road status" and "dry roads for the bus run"
    # do not look like the same sentence to the thing writing them.
    if bundle.get("roads"):
        A("LIVE ROAD STATUS (CDOT). This IS data. State it flat, name CDOT as")
        A("the source, and do not soften it into a forecast.")
    else:
        A("LIVE ROAD STATUS: YOU HAVE NONE. Not for the passes, not for US-550")
        A("or US-160, not for the 501, the 240 or the Florida Road, and not for")
        A("the pavement in town. There is no road-status source in this bundle")
        A("and there was not one yesterday either.")
        A("  -> So you never write what a road IS. Not 'the passes are dry',")
        A("     not 'dry roads for the bus run', not 'wet pavement for the")
        A("     commute', not 'the 501 is fine', not 'clear conditions', and")
        A("     not 'the passes are getting wet pavement'. An adjective sitting")
        A("     in front of 'roads' or 'pavement' is the same claim with the")
        A("     verb left out, and that is the form that keeps getting through.")
        A("  -> Write what they will GET, in the future or the conditional,")
        A("     every time: 'the 501 should be fine for the bus run', \"I'd")
        A("     expect wet pavement by the afternoon commute\", 'Coal Bank")
        A("     should stay rain at pass level'. The test: if a reader could")
        A("     drive out the door and prove you wrong inside ten minutes, you")
        A("     needed 'should', \"I'd expect\" or \"looks like it'll\".")
        A(f"  -> Then send them to CDOT for the status: {C.CDOT_STATUS_URL}")
        A("     The forecast is yours. The status is theirs. Say which is which.")
    A("")

    if bundle.get("pass_card"):
        A("THE PASSES, FORECAST ONLY, under the road rule above. The three")
        A("US-550 passes close as a unit. 'The pass is closed' unqualified")
        A("means Red Mountain in Durango and Wolf Creek in Bayfield.")
        A(bundle["pass_card"])
        if bundle.get("passes_notable"):
            A("  -> A pass is getting enough that it belongs near the top.")
        A("")

    obs = bundle.get("observed")
    if obs:
        A("WHAT ACTUALLY FELL (for the totals post):")
        if obs.get("cocorahs_block"):
            A("  Station reports, already ranked, print these VERBATIM, in this order:")
            for line in obs["cocorahs_block"].splitlines():
                A(f"    {line}")
        for item in obs.get("scored", []):
            for band, d in (item.get("score", {}).get("per_band") or {}).items():
                A(f"  {band}: you called {d['predicted_range_in']}\", it came in "
                  f"{d['observed_in']}\", {d['direction']}")
        tr = obs.get("track_record") or {}
        if tr.get("verified_events"):
            A(f"  Track record so far: {tr['verified_events']} events, "
              f"mean hit rate {tr.get('mean_hit_rate')}")
        A("")

    vy = bundle.get("verified_yesterday")
    if vy:
        A(f"YOUR LAST FORECAST, SCORED (valid {vy['valid_date']}, {vy['age_days']} "
          "day(s) ago). The ONLY track-record numbers you")
        A("have. Do not round them into a different claim:")
        for b in vy.get("bands", []):
            lo, hi = b["called_in"]
            A(f"  {b['band']}: you called {lo}-{hi}in, it came in "
              f"{b['observed_in']}in, {b['direction']}")
        A(f"  {vy.get('bands_in_range')} of {vy.get('bands_scored')} bands in range")
        if vy.get("missed"):
            A("  -> You MISSED a band. Spend ONE sentence owning it, early in the post:")
            A("     the range you called, what actually fell, and the physical mechanism")
            A("     (a band that set up east, a snow line that hung higher than you had")
            A("     it, a downslope hole). No apology, no hedging, and no blaming")
            A("     \"the models\" without a mechanism.")
        else:
            A("  -> Every band was in range, so say NOTHING about it. A post that")
            A("     congratulates itself for calling a dry day dry is worse than silence.")
        A("")
    else:
        A("YOUR LAST FORECAST, SCORED: NOTHING SCORED YET. No track record is")
        A("available to you this morning. Do not claim one, and do not say how your")
        A("recent calls have gone. Do not say the models have been running wet, dry,")
        A("warm or inconsistent run to run either: the pipeline keeps no prior model")
        A("run, so any such statement would be invented.")
        A("")

    if bundle.get("afd_excerpt"):
        A("GRAND JUNCTION FORECAST DISCUSSION (the NWS forecaster's own reasoning --")
        A("read it for which model they trust today and why. DO NOT QUOTE IT.):")
        A(bundle["afd_excerpt"][:3000])
        A("")

    cz = bundle.get("caic_zone")
    if cz:
        A(f"CAIC ZONE: {cz.get('zone_name')}, link it, never interpret it.")
        A("")

    missing = bundle.get("missing") or []
    if missing:
        A("DATA YOU DO NOT HAVE TODAY (say nothing about these; do not estimate):")
        for m in missing:
            err = (bundle.get("sources", {}).get(m) or {}).get("error")
            A(f"  - {m}: {err}")
        A("")

    return "\n".join(L)


def build_messages(bundle, post_type="school_call", recent_posts=None,
                   yesterday_forecast=None, extra_instruction=None):
    """Assemble the full model input."""
    system = load_system_prompt()
    parts = [render_bundle(bundle, post_type)]

    if recent_posts:
        parts.append("YOUR LAST FEW POSTS (do not repeat their openers, "
                     "phrasing or structure):\n" +
                     "\n---\n".join(p[:600] for p in recent_posts[-4:]))

    if yesterday_forecast:
        parts.append(
            "YESTERDAY YOU FORECAST THIS, and here is what actually happened. "
            "If you missed, say so plainly, give the physical mechanism, and "
            "find the upside. Do not apologize:\n"
            + json.dumps(yesterday_forecast, indent=2))

    task = {
        "school_call": (
            f"Write the morning school call. It publishes at "
            f"{_PUBLISH_TIME['school_call']} and the "
            "districts decide by 6:30, so lead with what a parent driving the "
            "501 or the 240 needs. Give the snow line in feet. Walk the bands "
            "in order. Say plainly which routes the weather puts in question "
            "this morning -- what they will GET, never what they are -- and "
            "that the districts decide by 6:30, never announce a closure."),
        "evening": (
            "Write the evening look. Pattern first, then the next 3-5 days. No "
            "snow amounts beyond day 3."),
        "storm_setup": (
            "Write the storm setup post. Emotion-first opener with the brake in "
            "the same sentence. Name the pattern in local terms. Go model by "
            "model with your verdict on each. Hard clock windows. Amounts by "
            "band as ranges. Mandatory caveat block."),
        "totals": (
            "Write the totals post. Lead with a reaction, then the reports, "
            "then the honest scoring of what you called. End with the question."),
        "life_safety": (
            "Write the life-safety post. Threat plainly in sentence one with the "
            "NWS product named and its exact valid times. Bound it "
            "geographically so people outside the box can relax. One plain "
            "imperative. Link the official product. Keep it under 200 words and "
            "keep it flat, no caps, no emoji, no exclamation points."),
    }.get(post_type, "Write today's post.")

    parts.append("TASK: " + task)
    if extra_instruction:
        parts.append("ALSO: " + extra_instruction)

    return [{"role": "system", "content": system},
            {"role": "user", "content": "\n\n".join(parts)}]


def compose(bundle, llm, post_type="school_call", **kw):
    """`llm` is any callable taking messages -> string. Injected for testability."""
    return llm(build_messages(bundle, post_type=post_type, **kw))
