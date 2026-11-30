"""
The Vallecito high and low are govallecito.com's: bundle, brief, gate, panel
and front matter. Offline: fixtures and injected fakes only, no model call.
"""
import json, os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

from test_end_to_end import fake_fetchers
from wx import bundle as B, compose as CO, guardrails as G, site as SITE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORPUS = json.load(open(os.path.join(ROOT, "tools", "fixtures", "lake-temp-cases.json"),
                        encoding="utf-8"))


# --- the shared corpus (draft-lint rule 10 runs the same file) -------------

def test_guardrails_agree_with_the_lake_corpus():
    wrong = []
    for c in CORPUS["cases"]:
        got = G.lake_temp_mismatch(CORPUS["days"], c["text"], CORPUS["forDate"])
        verdict = "mismatch" if got else "match"
        if verdict != c["verdict"]:
            wrong.append(f"wanted {c['verdict']} got {verdict}: {c['text']} ({c['note']})")
    assert not wrong, "\n".join(wrong)


# --- evaluate(): the rule inside the real gate ------------------------------

DAYS = CORPUS["days"]          # 2026-11-29: high 47, low 22
BASE = ("11/29/26 5:45am: Morning, its Sunday. The truck windows were fogged "
        "solid. Durango and the Animas Valley (6,500') stay dry, highs in the "
        "upper 50s. Bayfield and up the Pine (6,900') about the same.\n\n")


def bundle(**extra):
    b = {"missing": [], "post_for_date": "2026-11-29",
         "bands": {k: {"ok": True} for k in ("durango", "bayfield", "vallecito",
                                              "weminuche")},
         "life_safety_alerts": [], "lake_forecast": {"days": DAYS}}
    b.update(extra)
    return b


def lake(sentence):
    return BASE + ("Vallecito and the Florida (7,650'+) stay dry. " + sentence
                   + "\n\nHow's it looking out your way?")


def verdict(sentence, b=None):
    return G.evaluate(b or bundle(), lake(sentence))


def test_upper_40s_against_47_passes():
    v, why = verdict("Highs in the upper 40s.")
    assert v == G.PASS, why


def test_low_50s_against_47_blocks_and_is_text_fixable():
    v, why = verdict("Highs in the low 50s.")
    assert v == G.BLOCK
    assert any("Vallecito temperature" in r and "47" in r for r in why)
    assert G.text_fixable(why), "one rewrite must be allowed for this"
    assert "VALLECITO (THE LAKE)" in G.correction_note(why)


def test_exact_47_passes_and_52_blocks():
    assert verdict("A high of 47 up here.")[0] == G.PASS
    assert verdict("A high of 52 up here.")[0] == G.BLOCK


def test_other_bands_are_untouched():
    # Durango's "upper 50s" in BASE would fail against the lake's 47 if the
    # rule leaked past the lake. It does not.
    v, why = G.evaluate(bundle(), BASE + "The high Weminuche sits in the 20s. "
                        "How's it looking?")
    assert v == G.PASS, why


def test_no_site_forecast_means_no_lake_check_and_no_review():
    # A hand-built bundle with neither the forecast nor a recorded miss is how
    # the rest of the suite calls evaluate(); it must not change behaviour.
    b = bundle()
    del b["lake_forecast"]
    v, why = verdict("Highs in the low 50s.", b)
    assert v == G.PASS, why


# --- bundle + brief ---------------------------------------------------------

def test_bundle_uses_the_sites_values_and_labels_them():
    b = B.build(fetchers=fake_fetchers())
    assert "site_forecast" not in b["missing"]
    days = b["lake_forecast"]["days"]
    assert days[0]["date"] == b["post_for_date"] and len(days) == 3
    assert (days[0]["high"]["value"], days[0]["low"]["value"]) == (47, 22)
    van = b["bands"]["vallecito"]
    assert van["temps_from"] == "govallecito.com" and van["site_hi_lo"] == days
    brief = CO.render_bundle(b)
    assert CO.LAKE_LABEL.upper() in brief
    assert "high 47, low 22" in brief
    assert "EXACTLY as given" in brief
    # No competing lake temperature: the Vallecito band prints none of its own.
    van_block = brief.split("Vallecito and the Florida (7650 ft, zone")[1].split("The high Weminuche")[0]
    assert "temperatures: NOT HERE" in van_block
    assert "F, snow" not in van_block
    # The other bands keep their Open-Meteo temperatures.
    dur_block = brief.split("Durango and the Animas Valley (6500 ft, zone")[1].split("Bayfield")[0]
    assert "F, snow" in dur_block


def test_brief_carries_a_site_range_when_given():
    b = B.build(fetchers=fake_fetchers())
    b["lake_forecast"]["days"][1]["high"]["range"] = [42, 46]
    assert "(range 42-46)" in CO.render_bundle(b)


def test_missing_site_forecast_is_said_out_loud_and_falls_back():
    b = B.build(fetchers=fake_fetchers(site_ok=False))
    assert "site_forecast" in b["missing"] and b["lake_forecast"] is None
    assert b["bands"]["vallecito"]["temps_from"] == "open-meteo"
    brief = CO.render_bundle(b)
    assert "GOVALLECITO.COM'S LAKE FORECAST IS UNAVAILABLE" in brief
    assert "simulated outage" in brief
    # The fallback: the Open-Meteo Vallecito band, temperatures included.
    van_block = brief.split("Vallecito and the Florida (7650 ft, zone")[1].split("The high Weminuche")[0]
    assert "F, snow" in van_block
    assert "DATA YOU DO NOT HAVE TODAY" in brief and "site_forecast" in brief


def test_missing_site_forecast_escalates_to_review_not_silence():
    b = B.build(fetchers=fake_fetchers(site_ok=False))
    v, why = G.evaluate(b, lake("Highs in the low 50s."))
    assert v == G.REVIEW, why
    assert any(r.startswith(G.SITE_FORECAST_MISSING) for r in why)
    assert G.holds_past_panel(why)
    # A data problem for the person, but it must not stop a wording rewrite.
    assert not G.holds_past_panel(["first-30-days policy: review everything"])


def test_the_dead_man_switch_does_not_fire_for_a_missing_site_forecast():
    b = B.build(fetchers=fake_fetchers(site_ok=False))
    assert G.require_or_abort(b) == []


def test_magistrate_approval_does_not_clear_a_missing_site_forecast(monkeypatch):
    from wx import run_forecast as RF, review_panel as RP
    draft = lake("Highs in the upper 40s.")
    monkeypatch.setattr(RP, "enabled", lambda: True)
    monkeypatch.setattr(RP, "run_panel", lambda *a, **k: {
        "text": draft, "approved": True, "reason": "approved", "title": None})
    held = {}

    def hold(text, verdict, reasons, bundle, slot, site_dir):
        held.update(verdict=verdict, reasons=reasons)
        return 0
    monkeypatch.setattr(RF, "_hold_for_review", hold)
    b = B.build(fetchers=fake_fetchers(site_ok=False))
    with tempfile.TemporaryDirectory() as d:
        monkeypatch.setenv("WX_STATE_DIR", d)
        os.chdir(d)
        rc = RF.run(slot="school_call", llm=lambda m: draft, review_llm=lambda m: "",
                    first_30_days=False, dry_bundle=b, site_dir=d)
    assert rc == 0
    assert held.get("verdict") == G.REVIEW, held
    assert any("lake forecast was missing" in r for r in held["reasons"])


# --- front matter, for draft-lint rule 10 ----------------------------------

def test_front_matter_carries_the_sites_values_for_the_linter():
    b = B.build(fetchers=fake_fetchers())
    fm = SITE.front_matter(b, "school_call", "t")
    assert fm["lakeForecast"]["days"][0] == {
        "date": b["post_for_date"], "high": {"value": 47, "range": None},
        "low": {"value": 22, "range": None}}
    missing = B.build(fetchers=fake_fetchers(site_ok=False))
    assert SITE.front_matter(missing, "school_call", "t")["lakeForecast"] is None
