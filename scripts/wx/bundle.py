"""
Assembles the day's data bundle -- the single object the composer reasons over.

DESIGN RULE: the bundle carries provenance for every value, and it is explicit
about what is MISSING. An LLM handed a dict with holes in it will cheerfully
fill them. An LLM handed a dict that says {"snotel": {"ok": false, "error":
"..."}} will not, because the absence is stated rather than implied.
"""

import datetime as _dt
from zoneinfo import ZoneInfo

from . import constants as C
from . import observations as OB
from . import passes as PASSES
from . import snowline as SL
from .sources import caic, cdot, nws, openmeteo, site_forecast, snotel, water

TZ = ZoneInfo(C.TIMEZONE)


def build(days=5, want_model_spread=True, calibration_offset_ft=0.0,
          fetchers=None):
    """Fetch everything and shape it for composition.

    `fetchers` lets tests inject fakes without touching the network. Production
    passes nothing.
    """
    f = {
        "alerts": nws.fetch_alerts,
        "afd": nws.fetch_afd,
        "bands": openmeteo.fetch_all_bands,
        "spread": openmeteo.fetch_model_spread,
        "snotel": snotel.fetch_stations,
        "flow": water.fetch_streamflow,
        "reservoir": water.fetch_reservoir,
        "caic": caic.resolve_zone,
        "roads": cdot.fetch_conditions,
        "passes": PASSES.fetch,
        "site_forecast": site_forecast.fetch,
    }
    if fetchers:
        f.update(fetchers)

    now = _dt.datetime.now(TZ)
    # The date a post is FOR is not always the date it was composed. The school
    # call written at 10pm is for tomorrow morning; the same call at 5:45am is
    # for today. Getting this wrong put "its Sunday" at the top of a post dated
    # Monday - a single word, and exactly the kind a local stops trusting over.
    target = now.date() + _dt.timedelta(days=1) if now.hour >= 12 else now.date()
    out = {
        "generated_at": now.isoformat(),
        "local_date": now.date().isoformat(),
        "post_for_date": target.isoformat(),
        "post_for_weekday": target.strftime("%A"),
        "post_for_stamp": target.strftime("%m/%d/%y"),
        "season": _season(now),
        # The school call frame only makes sense on a school day. On 2026-09-06
        # it ran on a Sunday and the post opened by fumbling for a reason to
        # exist. The composer now knows what kind of day it is writing into.
        "day_type": C.day_type(target),
        # A post landing at 7:40 must not pretend it arrived at 5:45. Only the
        # school call has a time to miss, so only the morning window is
        # measured: an evening run composing tomorrow's post is early, not
        # late, and an earlier version called it late. See _is_late().
        "is_late": _is_late(now.hour),
        "composed_hour": now.hour,
        # What the last few posts opened and closed with. Three drafts in a row
        # opened "Morning, its <day>." and closed with a near identical
        # question. Sameness across days is what makes an account read as a
        # bot, and the model cannot avoid repeating what it cannot see.
        "recent_posts": _recent_post_shapes(),
        "sources": {},
        "missing": [],
        "bands": {},
    }

    # The only number the post may attribute to the gauge or the stake, and
    # None is the ordinary case: nobody has ever written into home_gauge.json.
    # It is carried explicitly rather than left out, because the composer says
    # "NO READING TODAY" out loud when it is missing. See
    # observations.read_home_gauge_for_post.
    out["home_gauge"] = OB.read_home_gauge_for_post(target.isoformat(), now=now)

    def record(key, result):
        out["sources"][key] = result.to_dict() if hasattr(result, "to_dict") else result
        ok = getattr(result, "ok", bool(result))
        if not ok:
            out["missing"].append(key)
        return result

    alerts = record("alerts", f["alerts"]())
    out["alerts"] = alerts.data if alerts.ok else []
    out["life_safety_alerts"] = [a for a in (out["alerts"] or []) if a.get("life_safety")]

    afd = record("afd", f["afd"]())
    if afd.ok:
        # Trimmed hard. The AFD is long, and the composer needs the forecaster's
        # reasoning, not the boilerplate aviation and marine sections.
        out["afd_excerpt"] = _trim_afd(afd.data.get("text", ""))
        out["afd_issued"] = afd.data.get("issued")

    band_results = f["bands"](days=days)
    for key, res in band_results.items():
        record(f"band:{key}", res)
        band_meta = next(b for b in C.BANDS if b["key"] == key)
        entry = {"label": band_meta["label"], "elevation_ft": band_meta["elevation_ft"],
                 "nws_zone": band_meta["nws_zone"], "ok": res.ok}
        if res.ok:
            entry["summary"] = openmeteo.summarize_hourly(res.data)
            entry["snow_line_series"] = SL.series_from_payload(
                res.data, calibration_offset_ft=calibration_offset_ft)
        out["bands"][key] = entry

    # THE lake high and low come from govallecito.com, so Facebook and the
    # website never disagree about the one number both of them print. The
    # Vallecito band keeps Open-Meteo for everything else (precip, snow line,
    # gusts); only its high/low is replaced. MISSING is recorded like any other
    # source, which puts it in the brief's "do not have" list, and
    # guardrails.evaluate() holds the draft for a person: the fallback is the
    # Open-Meteo band, which is exactly the number that may not match the site.
    lake = record("site_forecast",
                  f["site_forecast"](start_date=target.isoformat(), now=now))
    out["lake_forecast"] = lake.data if lake.ok else None
    van_entry = out["bands"].get("vallecito")
    if van_entry is not None:
        van_entry["temps_from"] = "govallecito.com" if lake.ok else "open-meteo"
        if lake.ok:
            van_entry["site_hi_lo"] = lake.data["days"]

    # Snow line is derived from the Vallecito band -- the middle of our spread
    # and the point the product is named for.
    van = out["bands"].get("vallecito", {})
    out["snow_line"] = SL.summarize(van.get("snow_line_series") or [])
    out["precip_type_by_band"] = SL.classify_bands(out["snow_line"], C.BANDS)

    if want_model_spread:
        spread = f["spread"](next(b for b in C.BANDS if b["key"] == "vallecito"), days=days)
        out["model_spread"] = {}
        for model, res in spread.items():
            record(f"model:{model}", res)
            if res.ok:
                s = openmeteo.summarize_hourly(res.data)
                out["model_spread"][openmeteo.MODEL_LABELS.get(model, model)] = {
                    "total_snow_in": s["total_snow_in"] if s else None,
                    "total_precip_in": s["total_precip_in"] if s else None,
                }
        out["model_disagreement"] = _disagreement(out["model_spread"])

    sn = record("snotel", f["snotel"]())
    if sn.ok:
        out["snotel"] = sn.data
        out["basin"] = snotel.basin_percent_of_median(sn.data)
        out["home_snotel"] = sn.data.get(C.HOME_SNOTEL)

    flow = record("streamflow", f["flow"]())
    if flow.ok:
        out["streamflow"] = flow.data

    res = record("reservoir", f["reservoir"]())
    if res.ok:
        out["reservoir"] = res.data

    # Roads are best-effort. The pass card is valuable but it is not
    # load-bearing -- a missing CDOT key must never cost the forecast.
    roads = f["roads"]()
    out["sources"]["roads"] = roads.to_dict()
    if roads.ok:
        out["roads"] = roads.data
        out["pass_card"] = cdot.format_pass_card(roads.data)

    pf = f["passes"]()
    out["sources"]["passes"] = pf.to_dict()
    if pf.ok:
        out["passes"] = pf.data
        out["pass_card"] = PASSES.format_card(pf.data)
        out["passes_notable"] = PASSES.worth_leading_with(pf.data)

    cz = f["caic"](C.VALLECITO["lat"], C.VALLECITO["lon"])
    out["sources"]["caic"] = cz.to_dict()
    out["caic_zone"] = cz.data if cz.ok else None

    return out


def _is_late(hour):
    """True when a school call is going out past the hour it can still keep.

    Lateness belongs to the school call and to nothing else. 5:45am is the
    promise, and C.LATE_AFTER_HOUR is the point a post stops being able to
    pretend it kept it. The evening look has no published time to miss, so it
    is never late.

    THE BUG THIS FIXES: the old version scanned EVERY window and returned
    `hour > its start`, so any run at 20:00-21:59 was "late" for the evening
    window. On 2026-09-25 a school call composed at 21:56 for the next morning
    was handed RUNNING LATE and opened "Late start this morning." It was
    neither late nor morning: it was four hours early for a post that had not
    gone out yet. C.LATE_AFTER_HOUR has documented the real threshold since it
    was written, and nothing read it.
    """
    lo, hi = C.SCHOOL_CALL_WINDOW
    return lo <= hour < hi and hour >= C.LATE_AFTER_HOUR


def _recent_post_shapes(n=6):
    """First and last sentence of the last n PUBLISHED posts, newest first.

    Read from the site directory, not from state/drafts, because these shapes
    exist to stop the writer repeating itself to READERS: the editor is told
    the opener, the pivot and the closing question must not reuse the
    construction of any recent post, and a reader can only have seen what was
    published. Cwd-relative so the test suite cannot reach real content.

    THE BUG THIS FIXES: this used to glob state/drafts, which archives EVERY
    draft, held or published. Its docstring claimed that stayed "true to what
    actually went out", and that stopped being true on 2026-09-19, the first
    day a draft was held. From then on every draft was judged against posts no
    reader had ever seen, and each hold added another phantom to the avoid
    list, so a hold made the next hold more likely. On 2026-09-26 the editor
    rejected the closer for echoing 2026-09-20, a draft still sitting
    unpublished in site/weather/_pending. Eight days, no post.

    Note that _pending/ is a SUBDIRECTORY of the site dir, so this top-level
    glob excludes held drafts by construction, which is the whole point.
    """
    import glob
    import os as _os
    root = _os.environ.get("WX_SITE_DIR") or _os.path.join("site", "weather")
    out = []
    for path in sorted(glob.glob(_os.path.join(root, "20*.md")), reverse=True)[:n]:
        try:
            with open(path, encoding="utf-8") as fh:
                raw = fh.read()
        except OSError:
            continue
        # A published post fences its front matter in ---, so the body starts
        # after the CLOSING fence. (The archived drafts this used to read had a
        # single --- rule instead, which is why one split used to be enough.)
        body = (raw.split("---", 2)[-1] if raw.startswith("---") else raw).strip()
        lines = [ln.strip() for ln in body.splitlines() if ln.strip()]
        if not lines:
            continue
        opener = lines[0]
        # Drop the timestamp so the model sees the greeting shape, not the clock.
        if ":" in opener[:20]:
            opener = opener.split(":", 2)[-1].strip()
        out.append({
            "date": _os.path.basename(path)[:10],
            "opened": opener[:120],
            "closed": lines[-1][:120],
        })
    return out


def _season(dt):
    """Colorado seasons as this audience experiences them, not astronomical ones.

    Copied from the model persona's own stated convention: Fall Sep-Nov,
    Winter Dec-Feb, Spring Mar-May, Summer Jun-Aug.
    """
    m = dt.month
    if m in (12, 1, 2):
        return "winter"
    if m in (3, 4, 5):
        return "spring"
    if m in (6, 7, 8):
        return "summer"
    return "fall"


AFD_SECTIONS_WANTED = ("SYNOPSIS", "SHORT TERM", "LONG TERM", "DISCUSSION",
                       "FIRE WEATHER", "HYDROLOGY")


def _trim_afd(text, limit=6000):
    """Keep the reasoning sections, drop aviation/marine/boilerplate."""
    if not text:
        return ""
    lines = text.splitlines()
    keep, on = [], False
    for line in lines:
        upper = line.strip().upper()
        if upper.startswith(".") or upper.startswith("&&"):
            on = any(s in upper for s in AFD_SECTIONS_WANTED)
        if on:
            keep.append(line)
    result = "\n".join(keep) if keep else text
    return result[:limit]


_LEVEL_RANK = {"none -- all models dry": 0, "tight": 1, "moderate": 2, "wide": 3}


def _model_totals(spread, key):
    return {k: v.get(key) for k, v in (spread or {}).items()
            if v.get(key) is not None}


def _level(vals):
    """(level, lo_model, hi_model, span) for one metric across the models."""
    lo_k = min(vals, key=vals.get)
    hi_k = max(vals, key=vals.get)
    lo, hi = vals[lo_k], vals[hi_k]
    span = hi - lo
    if hi <= 0.1:
        level = "none -- all models dry"
    elif span < 0.15 * max(hi, 0.01):
        level = "tight"
    elif span < 0.5 * max(hi, 0.01):
        level = "moderate"
    else:
        level = "wide"
    return level, lo_k, hi_k, span


def _disagreement(spread):
    """Turn four model totals into the sentence the forecaster actually says.

    Model disagreement IS the uncertainty statement in this voice. A blended
    mean would erase the most characteristic thing the forecaster does.

    Judged on TWO totals, liquid (rain plus melted snow) and snowfall, and the
    result carries whichever disagrees more. It used to look at snowfall only.
    On 2026-09-25 all four models had 0.54-0.93in of rain at Vallecito and
    0.0in of snow, so the brief said "none -- all models dry" beside a band
    forecast of 0.79in, and the draft invented a Euro-versus-the-rest split
    to reconcile the two. "Dry" means liquid is dry; snow is only ever the
    frozen part of it.
    """
    liquid = _model_totals(spread, "total_precip_in")
    snow = _model_totals(spread, "total_snow_in")
    judged = {}
    if len(liquid) >= 2:
        judged["liquid"] = (liquid,) + _level(liquid)
    if len(snow) >= 2:
        judged["snow"] = (snow,) + _level(snow)
    if not judged:
        return None
    # Liquid wins a tie, so a wet day with no snow is described by its rain.
    basis = max(judged, key=lambda b: (_LEVEL_RANK[judged[b][1]], b == "liquid"))
    vals, level, lo_k, hi_k, span = judged[basis]
    return {
        "level": level,
        "basis": basis,
        "low_model": lo_k, "low_in": round(vals[lo_k], 2),
        "high_model": hi_k, "high_in": round(vals[hi_k], 2),
        "spread_in": round(span, 2),
        "all": {k: round(v, 2) for k, v in vals.items()},
        "all_liquid": {k: round(v, 2) for k, v in liquid.items()},
        "all_snow": {k: round(v, 2) for k, v in snow.items()},
    }
