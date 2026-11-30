"""
govallecito.com's own lake forecast: the site's Valley Forecaster.

WHY THIS EXISTS. The website and this bot used to forecast the lake twice. The
site runs the Valley Forecaster (a weighted, bias-corrected blend scored every
day against the lakeside stations, see docs/VALLEY-FORECASTER-MOS.md in the
site repo); the bot runs Open-Meteo at 7,650 ft. On 2026-11-26..28 the two
could not both be right, and a reader who saw 47 on the site and "low 50s" on
Facebook had no way to know which to believe. So the site's number is THE
Vallecito high and low. The bot keeps its own Open-Meteo bands for Durango,
Bayfield and the Weminuche, and everything else about Vallecito (snow line,
precip, gusts), but it quotes the lake's high and low from here.

THE CONTRACT, same as every adapter: never raise, never return a partial
structure that looks complete. A payload that is stale, malformed or missing a
day we need is a MISSING result with the reason in `error`, and the bundle
says so out loud. A day is never invented, interpolated or borrowed from a
neighbouring day.

The parse is a pure function so it can be tested against fixtures with no
network at all. `fetch` is the thin network half.

Shape read (valley-forecast.json):
  {asof: ISO, mode: "watching"|"correcting",
   daily7: [{date: "YYYY-MM-DD",
             high: {value, raw, range?: {lo, hi}},
             low:  {value, raw, range?: {lo, hi}},
             precipPct, icon, engine?: "mos"}],
   correctionGate: {open, reason}}
"""

import datetime as _dt
import math

from .http import SourceResult, get_json

URL = "https://govallecito.com/data/valley-forecast.json"
SOURCE = "govallecito.com lake forecast (Valley Forecaster)"

# The site's own threshold (VALLEY_MAX_AGE_MS in public/assets/js/hub-render.js):
# the Worker rebuilds the file every 30 minutes, and past 3 hours the site
# itself stops calling it "the forecast" and falls back to the NWS. The bot
# must not quote a number the site has stopped showing.
MAX_AGE_S = 3 * 3600
# An asof further in the future than this is a clock problem, not a forecast.
# Same allowance the site uses.
MAX_FUTURE_S = 3600
# How many days, starting with the day the post is for.
DAYS = 3
# A temperature outside this is a unit bug or a corrupt row, never the lake.
PLAUSIBLE_F = (-50.0, 115.0)


def site_round(x):
    """Round the way the site does when it prints the number.

    hub-render.js shows Math.round(value), which rounds a half UP (46.5 -> 47).
    Python's round() rounds a half to even (46.5 -> 46), so using it here would
    put a number on Facebook one degree off the website on exactly the days the
    two are meant to agree.
    """
    return int(math.floor(x + 0.5))


def _num(v):
    """A finite number, or None. Booleans are not numbers here."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    return float(v) if math.isfinite(v) else None


def _parse_asof(raw):
    if not isinstance(raw, str) or not raw.strip():
        return None
    try:
        t = _dt.datetime.fromisoformat(raw.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    # A naive time cannot be aged honestly: we would be guessing its zone.
    return t if t.tzinfo is not None else None


def _side(obj, name, date):
    """(record, error) for one of a day's `high` / `low` objects."""
    if not isinstance(obj, dict):
        return None, f"{date} {name} is not an object"
    value = _num(obj.get("value"))
    if value is None:
        return None, f"{date} {name}.value is missing or not a number"
    if not PLAUSIBLE_F[0] <= value <= PLAUSIBLE_F[1]:
        return None, f"{date} {name}.value {value} is not a plausible temperature"
    rec = {"value": site_round(value), "raw": _num(obj.get("raw")), "range": None}
    if "range" in obj and obj["range"] is not None:
        rng = obj["range"]
        lo = _num(rng.get("lo")) if isinstance(rng, dict) else None
        hi = _num(rng.get("hi")) if isinstance(rng, dict) else None
        if lo is None or hi is None or lo > hi:
            return None, f"{date} {name}.range is malformed"
        rec["range"] = [site_round(lo), site_round(hi)]
    return rec, None


def parse(payload, *, start_date, now, days=DAYS):
    """(data, error). Exactly one of them is None.

    `start_date` is the date the post is FOR (a date or "YYYY-MM-DD"); the
    result is that day and the next `days - 1`, consecutive. Every one of them
    must be present and well-formed, or the whole thing is refused: a post
    that quotes the site for today and Open-Meteo for tomorrow is the exact
    disagreement this source exists to remove.

    `now` must be timezone-aware.
    """
    if isinstance(start_date, str):
        try:
            start_date = _dt.date.fromisoformat(start_date)
        except ValueError:
            return None, f"bad start date {start_date!r}"
    if not isinstance(payload, dict):
        return None, "payload is not a JSON object"
    if isinstance(payload.get("error"), str) and payload["error"].strip():
        return None, f"the site reports an error: {payload['error'][:120]}"
    if payload.get("status") == "cold":
        # The site's own "not warmed up" state; hub-render.js refuses it too.
        return None, "the site's forecaster reports status 'cold'"

    asof = _parse_asof(payload.get("asof"))
    if asof is None:
        return None, "asof is missing or not a timezone-aware ISO time"
    age_s = (now - asof).total_seconds()
    if age_s > MAX_AGE_S:
        return None, (f"stale: asof {payload.get('asof')} is "
                      f"{age_s / 3600:.1f} h old (limit {MAX_AGE_S // 3600} h)")
    if -age_s > MAX_FUTURE_S:
        return None, f"asof {payload.get('asof')} is in the future"

    daily = payload.get("daily7")
    if not isinstance(daily, list) or not daily:
        return None, "daily7 is missing or empty"
    by_date = {}
    for row in daily:
        if isinstance(row, dict) and isinstance(row.get("date"), str):
            by_date.setdefault(row["date"], row)

    out_days = []
    for i in range(days):
        d = (start_date + _dt.timedelta(days=i)).isoformat()
        row = by_date.get(d)
        if row is None:
            return None, f"daily7 has no row for {d}"
        high, err = _side(row.get("high"), "high", d)
        if err:
            return None, err
        low, err = _side(row.get("low"), "low", d)
        if err:
            return None, err
        if low["value"] > high["value"]:
            return None, f"{d} low {low['value']} is above high {high['value']}"
        pct = _num(row.get("precipPct"))
        out_days.append({
            "date": d,
            "weekday": _dt.date.fromisoformat(d).strftime("%A"),
            "high": high,
            "low": low,
            "precip_pct": pct,
            "engine": row.get("engine") if isinstance(row.get("engine"), str) else None,
        })

    gate = payload.get("correctionGate")
    gate = gate if isinstance(gate, dict) else {}
    mode = payload.get("mode")
    return {
        "asof": payload.get("asof"),
        "age_minutes": max(0, round(age_s / 60)),
        "mode": mode if isinstance(mode, str) else None,
        "correction_gate": {"open": gate.get("open") is True,
                            "reason": gate.get("reason") if isinstance(gate.get("reason"), str) else None},
        "days": out_days,
    }, None


def fetch(start_date, now=None, get=None):
    """SourceResult for the site's lake forecast, `DAYS` days from start_date.

    `get` is injectable so tests never touch the network.
    """
    get = get or get_json
    now = now or _dt.datetime.now(_dt.timezone.utc)
    try:
        payload = get(URL)
    except Exception as exc:  # noqa: BLE001 -- adapters convert, never raise
        return SourceResult(False, source=SOURCE, url=URL, error=f"fetch failed: {exc}")
    data, err = parse(payload, start_date=start_date, now=now)
    if err:
        return SourceResult(False, source=SOURCE, url=URL, error=err)
    return SourceResult(True, data, source=SOURCE, url=URL,
                        age_note=f"asof {data['asof']}, {data['age_minutes']} min old")
