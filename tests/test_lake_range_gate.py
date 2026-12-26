"""
The site publishes a spread behind every lake high and low. A post that quotes
the figure and never shows that spread is the one place "ranges, not point
values" never reached, because lake_temp_mismatch requires the figure itself be
quoted exactly. Offline: fixtures and the repo's own published posts, no model
call.
"""
import json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

from wx import guardrails as G
from test_lake_temp_gate import BASE, bundle as lake_bundle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Today has a spread on both sides; tomorrow on the high only.
DAYS = [
    {"date": "2026-11-29", "high": {"value": 47, "range": [45, 51]},
     "low": {"value": 22, "range": [18, 25]}},
    {"date": "2026-11-30", "high": {"value": 44, "range": [42, 46]},
     "low": {"value": 19, "range": None}},
]
NO_RANGE = [{"date": "2026-11-29", "high": {"value": 47, "range": None},
             "low": {"value": 22, "range": None}}]


def post(sentence):
    return BASE + ("Vallecito and the Florida (7,650'+) stay dry. " + sentence
                   + "\n\nHow's it looking out your way?")


def found(sentence, days=None):
    return G.lake_range_unprinted(days or DAYS, post(sentence), "2026-11-29")


def verdict(sentence, days=None):
    b = lake_bundle()
    b["lake_forecast"] = {"days": days or DAYS}
    return G.evaluate(b, post(sentence))


# --- the rule itself --------------------------------------------------------

def test_bare_value_with_a_site_range_is_found():
    r = found("A high of 47 today and a low of 22 tonight.")
    assert r is not None
    assert r["kind"] == "high" and r["value"] == 47 and r["range"] == [45, 51]


def test_the_range_printed_beside_it_is_clean():
    assert found("A high of 47 today (range 45-51) and a low of 22.") is None


def test_the_to_form_of_the_range_is_clean():
    assert found("A high of 47 today (range 45 to 51), low 22.") is None


def test_a_range_dash_is_not_a_minus_sign():
    # "45-51" must read as 45 and 51. Read as 45 and -51 the rule would fire
    # on a post that prints its range, which is the whole point of the check.
    assert G._printed_numbers("a high of 47 (range 45-51)", (0, 0)) == [47, 45, 51]


def test_a_negative_low_still_reads_as_negative():
    assert G._printed_numbers("low 7 (range -1 to 10)", (0, 0)) == [7, -1, 10]


def test_no_site_range_means_nothing_to_print():
    assert found("A high of 47 today and a low of 22 tonight.", NO_RANGE) is None


def test_a_bucket_is_not_a_point_value():
    assert found("Highs in the upper 40s up here.") is None


def test_one_range_shown_anywhere_keeps_the_whole_post_clean():
    # The gate takes only what it can prove. A post that prints one spread and
    # leaves another bare is an emphasis judgement, and the editor keeps it.
    assert found("A high of 47 today (range 45-51). Tomorrow a high of 44.") is None


def test_a_figure_that_is_not_the_sites_is_left_to_the_mismatch_rule():
    assert found("A high of 60 today.") is None


def test_no_lake_forecast_is_quiet():
    assert G.lake_range_unprinted(None, post("A high of 47."), "2026-11-29") is None


# --- inside the real gate ---------------------------------------------------

def test_the_gate_reviews_and_never_blocks():
    v, why = verdict("A high of 47 today and a low of 22 tonight.")
    assert v == G.REVIEW, why
    assert any("bare value" in r and "45-51" in r for r in why)


def test_a_printed_range_passes_the_gate():
    assert verdict("A high of 47 today (range 45-51), low 22.")[0] == G.PASS


def test_a_mismatch_is_reported_once_not_twice():
    # 60 is not the site's 47. That is lake_temp_mismatch's BLOCK, and the
    # range rule must not pile a second finding onto the same sentence.
    v, why = verdict("A high of 60 today.")
    assert v == G.BLOCK
    assert not any("bare value" in r for r in why)


def test_a_fault_in_the_detector_costs_no_morning(monkeypatch):
    def boom(*a, **k):
        raise RuntimeError("detector fault")
    monkeypatch.setattr(G, "lake_range_unprinted", boom)
    assert verdict("A high of 47 today (range 45-51), low 22.")[0] == G.PASS


# --- replay: the days the audit record names --------------------------------

def _published(slug):
    path = os.path.join(ROOT, "site", "weather", slug + ".md")
    if not os.path.exists(path):
        return None, None, None
    raw = open(path, encoding="utf-8").read()
    m = re.search(r'^lakeForecast:\s*(\{.*\})\s*$', raw, re.M)
    fd = re.search(r'^forDate:\s*"([\d-]+)"', raw, re.M)
    if not m or not fd:
        return None, None, None
    body = raw.split("---", 2)[2]
    return json.loads(m.group(1))["days"], body, fd.group(1)


def test_fires_on_the_post_the_audit_named():
    days, body, fd = _published("2026-12-26-cold-start-wind-easing")
    if days is None:
        return
    r = G.lake_range_unprinted(days, body, fd)
    assert r is not None and r["range"] == [35, 41]


def test_quiet_on_the_control_day():
    # 12-22 is the morning the audit record keeps as its control. It prints
    # "(range 29-35)" and "(range -1 to 10)" and must stay quiet.
    days, body, fd = _published("2026-12-22-wind-day-deep-cold-ahead")
    if days is None:
        return
    assert G.lake_range_unprinted(days, body, fd) is None


def test_quiet_on_12_25_which_printed_its_range():
    days, body, fd = _published("2026-12-25-dry-christmas-day")
    if days is None:
        return
    assert G.lake_range_unprinted(days, body, fd) is None
