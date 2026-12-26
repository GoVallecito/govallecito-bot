"""
The gate. Nothing publishes without passing through here.

The governing asymmetry: silence is recoverable, a confidently wrong 5:45am
forecast is not. People make school, travel and livestock decisions on this.
So every rule below fails toward NOT POSTING, and the ones that involve
life-safety fail toward a human reading it first.

Three tiers:
  PASS   -- publish automatically
  REVIEW -- hold for a person; write the draft to output/ and notify
  BLOCK  -- do not publish, do not queue; something is wrong with the inputs
"""

import re

PASS, REVIEW, BLOCK = "pass", "review", "block"

# Data a forecast cannot be honestly written without. A conditions card can
# survive a missing lake level; a forecast cannot survive a missing forecast.
REQUIRED_SOURCES = ["alerts"]
REQUIRED_BANDS = ["durango", "bayfield", "vallecito"]

# Phrases that would make the forecaster sound like something it is not.
FORBIDDEN_PATTERNS = [
    # Credential claims, in any grammatical dress. The persona is emphatically
    # NOT a credentialed meteorologist, and in a county of 55,000 someone will
    # check. This is the one failure that would be unrecoverable, so the pattern
    # is deliberately broad and a false positive is cheap.
    (r"\b(?:certified|degreed|professional|trained|career)\s+meteorologist\b",
     "claims a credential"),
    (r"\b(?:I am|I'm|as)\s+a\s+meteorologist\b", "claims a credential"),
    (r"\bmy (?:degree|PhD|doctorate|masters|master's|training) in\b",
     "claims a credential"),
    (r"\bI (?:studied|majored in|have a degree in)\b", "claims a credential"),
    (r"\bNational Weather Service (?:has|is) (?:cancel|lift)", "speaks for the NWS"),
    (r"\bschool(?:s)? (?:is|are) (?:closed|cancelled|canceled)\b", "announces a closure decision"),
    (r"\b(?:president|democrat|republican|GOP)\b", "politics"),
    (r"\blake[- ]effect\b", "lake-effect at Vallecito is physically wrong here"),
]

# Route numbers.
#
# A bare 550 or 160 is not automatically a road. This persona writes elevations
# as "(6,500')" and flows as "running 160 cfs", and a word boundary sits on
# both sides of the number in each case, so `\b501\b` matched them. That is how
# "Durango and the Animas Valley (6,500') stay dry today" -- a weather sentence
# with no road in it at all -- read as a road-status claim.
#
# tools/draft-lint.mjs solved this by requiring the article ("the 550"), which
# is how the persona usually writes it. That costs the unadorned "550 is
# closed", so instead the number stays bare and the two numeric contexts are
# excluded directly: nothing may run into it from the left, which is what the
# comma in "6,500" does, and no unit may follow it. US-550, CR 501 and "the
# 160" all still match.
# The apostrophe in that exclusion is the FOOT MARK, 7,650', and it must not
# also swallow the possessive. "The 550's closed this morning" is the most
# direct closure claim there is and it matched nothing here, while
# draft-lint.mjs caught it on its "the 550" literal -- the two gates
# disagreeing on the easiest case. So a quote only excludes when it is not
# followed by an s.
_ROUTE = (r"(?<![\d,])(?:550|160|172|240|500|501)"
          r"""(?!\s*(?:cfs|ft|feet|af|%|,\d|"|'(?!s\b)))""")

# Live road-status claims. We forecast the passes; we never report their state.
# CDOT's public feed documentation has been withdrawn, so there is no source
# behind a sentence like "Red Mountain is closed" -- and a wrong one sends
# somebody on a three-hour detour or at a pass that is actually shut. Allowed
# only when live roads data is present in the bundle.
# Open/closed lives in CLOSURE_CLAIMS below, which is not hedgeable. Surface
# claims live in the three named patterns below it. What remains here is the
# handful that are neither.
#
# This list used to carry surface patterns of its own as well, a second copy
# written before the named ones existed. They had unbounded windows, a bare
# `passes` that also matched the verb, and their own ad-hoc hedging by negative
# lookahead, and they were what actually fired on "Snow piles up on Red
# Mountain and the window is clear" -- four review rounds of fixing the named
# patterns never touched them, because nothing said there were two sets.
ROAD_STATUS_CLAIMS = [
    (r"\bchain law(?:'s| is| are)?\s*(?:on|in effect|up)\b", "asserts chain law status"),
    (r"\btraction law(?:'s| is)?\s*(?:on|in effect|up)\b", "asserts traction law status"),
    (r"\bthey(?:'re| are) doing control work\b", "asserts avalanche control is underway"),

]

# THE SECOND GAP. Every pattern in ROAD_STATUS_CLAIMS is anchored on a verb --
# "X is dry", "X are clear" -- so a surface claim with the verb left out is
# invisible to it. Four of the five drafts to 2026-09-24 made one:
#
#   "Dry roads for the bus run this morning."
#   "Bayfield and up the Pine same story, dry pavement and clear conditions."
#
# Those went out to review as PASS-on-this-rule, which meant correction_note()
# never fired and the model was never asked to rewrite them. tools/draft-lint.mjs
# caught them hours later on the review issue, because its rule 2 does carry an
# adjective-first pattern. Two gates for one rule had drifted apart, and the one
# that runs early enough to fix anything was the weaker of the two.
#
# So this mirrors draft-lint.mjs rule 2 on purpose: same surface words, same
# clause split, same hedge list, same conditional-opener rule. The two are meant
# to agree, and where they disagree scripts/wx/prompts/system.md decides.
#
# Tense is the whole distinction, exactly as above. "I'd expect dry pavement by
# the 6:30 call" is the phrasing system.md asks for and must pass; "dry roads
# for the 6:30 call" is the phrasing it forbids and must not.
_SURFACE = (r"dry|wet|icy|slick|snow[- ]?packed|clear|closed|open|plowed|bare|"
            r"greasy|sanded|passable|impassable|fine|good|clean")
_ROAD_NOUN = r"roads?|pavement|highways?|blacktop"
# Route numbers come from _ROUTE, so this rule and the ones above agree about
# what counts as a road and neither of them reads an elevation as one.
#
# "pass" and "passes" need care, because "passes" is also the verb the persona
# uses for weather moving through: "The cold front passes through around noon,
# closing out the showers" has no road in it, and a bare `passes` made that a
# road claim.
#
# Two forms, and no attempt to guess from the surrounding words. A determiner
# immediately before, or a copula immediately after. Between them they cover
# "the passes", "both passes", "The passes over the divide are closed",
# "The high passes are closed" and a bare "Passes are closed", while "the front
# passes midday" and "that band passes east of us" are neither.
#
# An earlier cut allowed one word of slack plus a list of words only a moving
# weather system takes. It read "the front passes" as a road while the
# two-word "the cold front passes" was fine, and its guard list threw away
# "The passes over the divide are closed" -- those are ordinary prepositions
# after the noun. The copula lookahead does the same work without guessing.
#
# "Wolf Creek Pass" matches on the proper name. "at pass level" correctly does
# not -- that phrase is an elevation, not a road.
_ROAD_NAME = (rf"(?:the|these|those|both|all|either|our)\s+pass(?:es)?|"
              rf"pass(?:es)?(?=\s+(?:is|are|'s|was|were|remains?|stays?|"
              rf"looks?|runs?|sits?|gets?))|"
              rf"coal bank|molas|red mountain|wolf creek|cumbres|"
              rf"lizard head|hesperus|florida road|vallecito road|"
              rf"bayfield parkway|elmore|middle mountain road|"
              rf"missionary ridge road|{_ROUTE}")

# The gap between the road and the closure word may not cross a coordination.
# "Molas and Coal Bank both pick up snow and the districts may close" is a
# snow sentence whose subject changes at the "and", and a plain 50-character
# window reached straight over it -- an unrecoverable BLOCK, since closures are
# hedge-exempt. It is also the exact sentence road_status_claim's docstring
# cites as the reason this is judged per clause.
_GAP = r"(?:(?!\s+and\s+)[^.\n])"

# "clear roads", "dry pavement" -- a condition with no verb at all.
#
# The lookbehind is load-bearing. "wet" is a verb as often as an adjective in
# this register, and "enough to wet pavement for the evening commute" is a
# forecast of what the rain will do, not a report of what the road is. An
# infinitive is never a present-tense claim.
_ROAD_NOUN_CLAIM = re.compile(
    rf"(?<!\bto )\b(?:{_SURFACE})\s+(?:{_ROAD_NOUN})\b", re.IGNORECASE)

# The telegraphic form, noun then adjective, copula dropped: system.md forbids
# "Roads wet, no ice." by name. The trailing lookahead keeps it to that clipped
# register -- the adjective has to end the clause -- so an ordinary noun phrase
# like "Vallecito Road, fine gravel past the turn" is not a road-status claim.
# A coordination ends the claim as surely as punctuation does: "roads wet and
# icy on the 550" states "roads wet" whatever follows. That used to come for
# free because the clause splitter broke on a bare "and"; it no longer does,
# so the boundary is named here instead. "Vallecito Road, fine gravel past the
# turn" is still an ordinary noun phrase, because a noun follows the adjective.
# The road side is the generic nouns plus the four pass names, which is the
# scope the rule this replaced had. NOT route numbers: "heavy enough to make
# the 240 and the upper 501 slick this evening" forecasts what the rain will
# do, and including them re-broke 2026-09-22, one of the drafts whose lint
# failure started all this.
#
# The trailing time words are PRESENT ones only, for the same reason. In a
# 5:45am post "this morning" is now and "this evening" is a forecast, so a bare
# "this" let the future in.
_ROAD_TELEGRAPHIC_CLAIM = re.compile(
    rf"\b(?:{_ROAD_NOUN}|coal bank|molas|red mountain|wolf creek)\b"
    rf"{_GAP}{{0,30}}?\s(?:all\s+|both\s+)?(?:{_SURFACE})\s*"
    rf"(?=[,.;:!?]|\s+(?:and|but)\b"
    rf"|\s+(?:this morning|right now|today|so far|out there|up there)\b"
    rf"|\s+(?:to|above|over|past|below|down|up)\b|$)",
    re.IGNORECASE)

# "All clear over Molas and Coal Bank" -- the surface word first. The deleted
# duplicate rule set covered this and none of the named patterns did, so it
# went missing entirely when that copy came out.
_ROAD_REVERSE_CLAIM = re.compile(
    rf"\b(?:all|both)\s+(?:clear|dry|open|passable)\b{_GAP}{{0,60}}"
    rf"\b(?:{_ROAD_NAME}|{_ROAD_NOUN})\b", re.IGNORECASE)

# "the 501 is fine", "Molas stays clear", "the passes are getting wet pavement".
# "getting" is here because the brief used to ask for it in as many words.
# The gap uses _GAP for the same reason CLOSURE_CLAIMS does: "The front moves
# through Wolf Creek and the ski area is open" changes subject at the "and",
# and a plain window reached from the pass name to a state that is not the
# pass's. Where the coordination really is two roads -- "The 501 and the 240
# are both dry" -- the scan simply starts again at the second one.
_ROAD_STATE_CLAIM = re.compile(
    rf"\b(?:{_ROAD_NAME}|{_ROAD_NOUN})\b{_GAP}{{0,50}}?"
    rf"(?:\b(?:is|are|'s|re|remains?|sits?|stays?|looks?|runs?|gets?|turns?|"
    rf"(?:is|are)\s+getting)|\w's)\s+"
    rf"(?:still\s+|both\s+|all\s+|already\s+|completely\s+|currently\s+)?"
    rf"(?:{_SURFACE})\b", re.IGNORECASE)

# CLOSURES ARE NOT HEDGEABLE. This is the one road rule the hedge tiers below
# do not apply to.
#
# A weather-contingent conditional opener still exempts it, deliberately: "If
# CDOT has closed the 550, the detour through Pagosa is long" does not claim
# the 550 is closed. A reader-addressed one does not exempt anything -- see
# _READER_ADDRESSED below.
#
# A surface forecast is a weather claim: we have the weather, so "Coal Bank
# should stay rain at pass level" is ours to make and hedging is exactly what
# makes it honest. Whether a gate is down is not weather. It is an operational
# decision that CDOT makes and publishes, we have no feed for it, and a
# forecast of one is not a hedged version of a fact we hold -- it is invention
# about somebody else's decision. "Wolf Creek will likely be closed if this
# verifies" reads to a parent at 5:45am exactly like "Wolf Creek is closed",
# and both send the same person on the same three-hour detour.
#
# So the verb set is deliberately wide where the surface rules are narrow: the
# copulas, the modal forms ("will be closed", "should stay open"), and the
# plain verbs ("closes at six", "reopens"). Chain law and traction law are NOT
# here -- constants.py holds up "expect traction law by morning" as the honest
# product, and tests/test_passes.py pins that. Those stay hedgeable above.
# NOT a bare "close". It is the ordinary adjective far more often than a verb
# in this register -- "the snow line ends up close to 11,000 feet on the
# passes", "Coal Bank and Molas are close to the freezing line" -- and because
# this rule is exempt from the hedges, a match is an unrecoverable BLOCK on a
# snow-line sentence about the passes, which is the product's signature output.
# The finite forms are what a closure actually reads like, plus the modal
# forms, which are safe now that this is judged per clause.
# The modal branch has NO optional "be". "will be close to 11,000 feet" is the
# adjective again, and putting `(?:be\s+)?` in front of a bare "close" re-admits
# through the modal exactly what dropping the bare alternative removed -- the
# first version of this fix did that, in the same hunk whose comment claims to
# prevent it. "will be closed" needs no help here: the copula branch already
# has `be` and `closed`.
#
# "close out" and "closing out" are about weather, not roads: "the front passes
# through around noon, closing out the showers".
_CLOSURE_STATE = (
    r"(?:\b(?:is|are|'s|re|was|were|be|been|being|gets?|got|stays?|stayed|"
    r"remains?|remained)\s+(?:still\s+|already\s+|back\s+|all\s+)?"
    r"(?:closed|open|shut)\b"
    r"|\b(?:will|would|may|might|could|should|gonna)\s+(?:close|shut|reopen)\b"
    # The infinitive, licensed by the verb IN FRONT of it rather than by a list
    # of what may follow. "close to" is the adjective nearly every time it
    # appears here -- "drops down to close to 11,000 feet", "adds up to close
    # to a foot" -- and an allowlist of following words kept letting one shape
    # or another through. "set to close", "going to close" is what a closure
    # actually reads like, and "set to close to traffic" still matches.
    r"|\b(?:set|going|expects?|expected|due|scheduled|slated|plans?|planning)"
    r"\s+to\s+(?:close\b(?!\s+out\b)|shut|reopen)\b"
    rf"|\bclos(?:es|ing|ed)\b(?!\s+out\b)|\breopen(?:s|ed|ing)?\b|\bshuts?\b)")

CLOSURE_CLAIMS = [
    (rf"\b(?:{_ROAD_NAME}|{_ROAD_NOUN})\b{_GAP}{{0,50}}{_CLOSURE_STATE}",
     "states whether a road is open or closed"),
    (rf"{_CLOSURE_STATE}{_GAP}{{0,40}}\b(?:{_ROAD_NAME})\b",
     "states whether a road is open or closed"),
    (r"\bCDOT has (?:closed|opened|lifted)\b", "asserts a CDOT action"),
]


# ONLY A MODAL HEDGES. system.md lists "should", "I'd expect" and "looks like
# it'll" as the required repairs, so all three have to count or the gate
# contradicts the prompt.
#
# A time window used to hedge as well, and it was wrong twice over. It says
# WHEN, never WHETHER: "The passes are dry through the morning" asserts that
# they are dry right now, and a reader can drive up and disprove it, which is
# the persona's own test. An earlier cut of this tried to keep the time tier
# and exempt clauses carrying a present indicative, but the verbless forms this
# whole rule exists to catch never carry one -- so "Dry roads all day" and "Wet
# pavement through the morning" sailed through while "Roads are wet tonight"
# blocked. A time window now hedges nothing at all, which is simpler and
# stricter, and the corpus stays clean because the copy that needs a hedge
# already carries a modal.
_MODAL_HEDGE = re.compile(
    r"\b(?:should|shouldn't|will|won't|\w+'ll|\w+'d|would|expect|expected|"
    r"likely|probably|could|may|might|if|watch for|look for|plan (?:on|for)|"
    r"forecast)\b", re.IGNORECASE)

# A clause with no finite verb is not a claim of its own -- it is the second
# half of a coordination, and it inherits the hedge that governs the first.
# _CLAUSE_SPLIT breaks on a bare "and", which also splits coordinated noun
# phrases and strips the modal off the back one: "I'd expect wet pavement in
# town and icy roads on the 550" left "icy roads on the 550" to be judged
# alone, and blocked the phrasing compose.py prescribes.
def _hedged_at(clause, end):
    """Does a modal govern the claim ending at `end`?

    A MODAL GOVERNS WHAT FOLLOWS IT, NOT WHAT PRECEDES IT. That is the whole
    rule, and asking it per claim rather than per clause is what makes the
    coordination cases work without trying to parse them.

    "I'd expect wet pavement in town and icy roads for the bus run" hedges both
    conjuncts, because the modal opens the sentence. "Roads are wet and it
    should dry out by noon" hedges neither: the claim is stated flat and the
    advice comes after. An earlier cut tested the clause as a whole, so the
    trailing modal laundered the leading claim -- and report-then-advice is the
    more common of the two shapes.

    The window runs to the END of the match, not its start, because the modal
    usually sits inside the claim it governs: "Coal Bank should stay dry" is
    one _ROAD_STATE_CLAIM match with the "should" in the middle of it.
    """
    if _MODAL_HEDGE.search(clause[:end]):
        return True
    # A trailing subordinator is the one thing that does scope backwards: "the
    # 550 is icy if that band sets up" is conditional on the band, and "if" is
    # in _MODAL_HEDGE precisely for that form. Only the unambiguous
    # conditionals -- a trailing "when" is as often temporal as conditional.
    return bool(re.search(r"\b(?:if|unless)\b", clause[end:], re.IGNORECASE))

# A sentence that opens conditionally hedges every clause in it, including the
# ones after "and": "If that band sets up, the 550 is icy by 6am and Molas is
# slick" is a forecast throughout.
_CONDITIONAL_OPEN = re.compile(r"^(?:if|when|once|unless|should)\b", re.IGNORECASE)

# Unless the conditional is about the READER rather than about the weather.
#
# "If that band sets up" makes everything after it contingent, because what is
# uncertain is the forecast. "If you are heading north" makes nothing
# contingent: it picks out an audience and then states a flat fact at them, so
# "If you are heading north, Red Mountain is closed" is a closure claim wearing
# conditional dress, and it is the form a local would actually write.
#
# The distinction is the subject of the conditional -- a person, or the
# weather. "we" is deliberately absent: the persona writes "If we do see rain
# it'd be brief," which is forecast-contingent, not an address to anybody.
# The opener list matches _CONDITIONAL_OPEN exactly, "should" included:
# "Should you be heading over Molas, it's closed" is the inverted conditional
# and is every bit as reader-addressed as "If you are". Leaving it out here
# while _CONDITIONAL_OPEN accepted it meant that one form was exempt.
_READER_ADDRESSED = re.compile(
    r"^(?:if|when|once|unless|should)\s+(?:you|your|you're|youre|ya|anyone|"
    r"anybody|someone|somebody|folks|people|drivers?|kids|the kids)\b",
    re.IGNORECASE)


# "if" is also in the modal tier, for the trailing form ("the 550 is icy if
# that band sets up"), and at the head of a reader-addressed sentence it would
# hedge the clause all over again: "If you're running the 550 this morning, the
# pass is icy" is one clause and contains an "if". So the opener is dropped
# before the clause is judged. What is left, "you're running the 550 this
# morning, the pass is icy", is the claim actually being made.
_LEADING_CONDITIONAL = re.compile(r"^(?:if|when|once|unless|should)\s+",
                                  re.IGNORECASE)


def _sentence_is_conditional(sentence):
    """Does opening on "if" make the rest of this sentence contingent?"""
    return bool(_CONDITIONAL_OPEN.search(sentence)
                and not _READER_ADDRESSED.search(sentence))


def _claim_body(sentence):
    """The sentence with a reader-addressing opener removed."""
    if _READER_ADDRESSED.search(sentence):
        return _LEADING_CONDITIONAL.sub("", sentence)
    return sentence

_SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")
# NOT a bare "and" or "but". Those coordinate objects as often as clauses --
# "wet pavement in town and icy roads for the bus run" is one predicate over
# two objects -- and splitting there strips the governing modal off the second.
#
# THE COST, stated plainly: "Coal Bank should stay dry and Molas is clear right
# now" is now one clause, the "should" hedges all of it, and the flat claim in
# the second half is missed. With the comma the persona usually writes, ", and
# Molas is clear right now" splits and is still caught. That miss is deliberate
# and is the cheaper of the two errors: a false BLOCK on the phrasing
# compose.py prescribes cannot be fixed by the rewrite loop, because there is
# nothing wrong with the sentence, so it burns the morning.
_CLAUSE_SPLIT = re.compile(r",\s*(?:and|but)\s+|;\s*", re.IGNORECASE)


def road_status_claim(text):
    """(sentence, why) for the first road-status claim, or (None, None).

    One clause walk for both rule sets. ROAD_STATUS_CLAIMS used to be matched
    flat against the whole draft, which made it the only road rule in the
    project with no notion of tense: it blocked "If that band sets up, the 550
    is icy by 6am", a forecast, and it blocked "expect chain law up on Red
    Mountain by morning", which is the phrasing constants.py holds up as the
    honest product. Both now pass on the modal, and everything is judged per
    clause, so a "should" in one half of a sentence cannot launder "the 501 is
    fine" in the other.

    CLOSURE_CLAIMS is the exception: the hedge does not apply to it, though a
    weather-contingent conditional opener still does. Surface is weather and is
    ours to forecast; a gate being down is CDOT's decision and is not ours to
    predict at all. It is still judged per clause -- matching it against the
    whole sentence let a road at one end reach a closure word at the other,
    which is how "Molas and Coal Bank both pick up snow, and the districts may
    close" became a road claim.

    A newline ends a sentence here as surely as a period does. Collapsing them
    into spaces merged an unpunctuated line into the next one, so a single
    conditional opener exempted both, and it made the `\\n` in every `[^.\\n]`
    class inert.
    """
    for line in (text or "").splitlines():
        for sentence in _SENTENCE_SPLIT.split(line):
            sentence = sentence.strip()
            if not sentence:
                continue
            if _sentence_is_conditional(sentence):
                continue
            found = _claim_in_sentence(sentence)
            if found:
                return sentence, found
    return None, None


def _claim_in_sentence(sentence):
    """The reason this sentence is a road-status claim, or None."""
    for clause in _CLAUSE_SPLIT.split(_claim_body(sentence)):
        if not clause:
            continue
        # Ahead of the hedge, which does not apply to it: see CLOSURE_CLAIMS.
        for pattern, why in CLOSURE_CLAIMS:
            if re.search(pattern, clause, re.IGNORECASE):
                return why
        # Every match, not just the first: a hedged claim earlier in the clause
        # must not stop us looking at an unhedged one after it.
        for pattern, why in ROAD_STATUS_CLAIMS:
            for m in re.finditer(pattern, clause, re.IGNORECASE):
                if not _hedged_at(clause, m.end()):
                    return why
        for rx in (_ROAD_NOUN_CLAIM, _ROAD_TELEGRAPHIC_CLAIM, _ROAD_STATE_CLAIM,
               _ROAD_REVERSE_CLAIM):
            for m in rx.finditer(clause):
                if not _hedged_at(clause, m.end()):
                    return "states a present-tense road surface condition"
    return None


# A reading attributed to the Vallecito gauge or snow stake.
#
# 2026-09-17: "the snow stake here is still sitting at 5 inches" on an all-rain
# day with the snow line at 14,000 ft. state/home_gauge.json is {} and always
# has been, so nobody had ever entered a reading and the bundle carried no
# gauge value at all. The model supplied a number for it, because a plausible number is what a language model
# produces where a number is expected.
#
# The prompt now states the absence in as many words, which is the fix. This is
# the backstop for the mornings it does not hold. A qualitative mention is
# fine and the voice needs it -- "the gauge is dry," "nothing in it" -- so only
# a FIGURE is caught.
_GAUGE_WORD = r"(?:rain gauge|snow stake|gauge|guage|stake)"
_FIGURE = (r"(?:\d+(?:\.\d+)?|a couple(?: of)?|a few|half an?|one|two|three|four|"
           r"five|six|seven|eight|nine|ten|eleven|twelve)")
# NOT a bare "in". It is the English preposition far more often than an inch
# abbreviation, and this persona writes in exactly the register that trips it:
# "nothing in the gauge, and I was up at 4 in the morning" matched, and the
# consequence of a match is a BLOCK. Any decimal near the gauge is caught by
# the unitless patterns below anyway, so dropping it costs almost nothing.
_INCHES = r'(?:"|inch(?:es)?\b)'

HOME_READING_PATTERNS = [
    re.compile(rf"\b{_GAUGE_WORD}\b[^.\n]{{0,60}}?({_FIGURE})\s*{_INCHES}", re.IGNORECASE),
    re.compile(rf"({_FIGURE})\s*{_INCHES}[^.\n]{{0,60}}?\b{_GAUGE_WORD}\b", re.IGNORECASE),
    # A liquid total needs no unit and the persona's own example has none:
    # "The gauge showed 0.12 overnight" is given as the model of a good
    # personal detail. A decimal point is required precisely so this does not
    # fire on the road numbers and elevations that surround it -- the 550, the
    # 501, 7,200 ft -- which are integers every time.
    re.compile(rf"\b{_GAUGE_WORD}\b[^.\n]{{0,30}}?(\d+\.\d+)", re.IGNORECASE),
    re.compile(rf"(\d+\.\d+)[^.\n]{{0,30}}?\b{_GAUGE_WORD}\b", re.IGNORECASE),
]


# A gust given as a single number. "gusts 15-25" and "gusts 15 to 25" pass;
# "gusts to 15mph", "gusts up to 20", "gusts near 25 mph" do not.
POINT_GUST = re.compile(
    r"\bgust(?:s|ing)?\s+(?:(?:up\s+)?to|of|near|around|to\s+around|"
    r"approaching|topping out (?:at|near))\s+(?:around\s+)?\d+(?!\d)"
    r"(?!\s*(?:-|\u2013|to)\s*\d)\s*(?:mph)?",
    re.IGNORECASE)

# Every model name the bundle can carry, plus the non-model sources the voice
# legitimately names in the same grammatical slot ("the NWS is calling for").
MODEL_NAMES = {"EURO", "ECMWF", "GFS", "ICON", "GEM", "NAM", "HRRR", "NBM",
               "RAP", "CMC", "UKMET", "NWS", "CDOT", "CAIC", "SNOTEL", "USGS",
               "AFD", "NRCS", "CPC", "ECENS", "EPS", "GEFS", "GEPS",
               "GDPS", "RDPS", "HREF", "SREF", "WPC", "SPC"}
_MODEL_SLOT = re.compile(
    r"\b[Tt]he\s+([A-Z]{2,6})\s+(?:is|are|has|was|keeps|shows|showing|wants|"
    r"brings|hints|hinting|looks|cranks|cranking|puts|paints|runs|went|came)\b")


def unknown_model_name(text):
    for m in _MODEL_SLOT.finditer(text or ""):
        if m.group(1).upper() not in MODEL_NAMES:
            return m.group(1)
    return None


def _gauge_supports(gauge, stated):
    """Is `stated` a figure the hand-entered reading actually contains?"""
    if not gauge:
        return False
    try:
        value = float(stated)
    except (TypeError, ValueError):
        # A spelled number ("about three inches on the stake") is never treated
        # as supported. If a real reading is behind it, a person can say so in
        # ten seconds; the cost of the false positive is one glance.
        return False
    for key, v in gauge.items():
        if key == "for_date" or v is None:
            continue
        try:
            if abs(float(v) - value) < 0.05:
                return True
        except (TypeError, ValueError):
            continue
    return False


def unsupported_home_reading(bundle, text):
    """The offending phrase, or None. See HOME_READING_PATTERNS above."""
    for pattern in HOME_READING_PATTERNS:
        m = pattern.search(text or "")
        if not m:
            continue
        if _gauge_supports(bundle.get("home_gauge"), m.group(1)):
            continue
        return m.group(0).strip()
    return None


# Saying Florida with first-syllable stress is the number one newcomer tell.
#
# CAREFUL: the persona writes the plain word "Florida" constantly and correctly
# -- "the Florida Road," "Vallecito and the Florida," "the Florida drainage."
# Only a PRONUNCIATION GLOSS with first-syllable stress is wrong. So this
# requires an explicit syllable separator, which the ordinary word never has.
# An earlier version omitted that and blocked every correct use of the word.
FLORIDA_MISPRONUNCIATION = re.compile(
    r"\bflor[-\s]+i?h?[-\s]*d(?:a|uh)\b", re.IGNORECASE)


# --- the lake's temperature is govallecito.com's ------------------------------
#
# THE RULE. The site's Valley Forecaster is THE Vallecito high and low; the
# brief hands it over in the VALLECITO (THE LAKE) block and system.md tells the
# writer to quote it exactly. This is the backstop. Any explicit temperature
# the draft gives for Vallecito, the lake or "up here" must be within
# LAKE_TEMP_TOLERANCE_F of the site's value for that day (or inside the site's
# range, with the same slack). A decade phrase ("upper 40s") passes only when
# its bucket contains the site's value. Durango, Bayfield and the Weminuche are
# not touched: they are the bot's own Open-Meteo numbers.
#
# MIRRORED in tools/draft-lint.mjs rule 10, case for case, and both are pinned
# to tools/fixtures/lake-temp-cases.json. Where they disagree, system.md
# decides and the linter is the one that is wrong.
#
# HOW A NUMBER IS TIED TO THE LAKE, because this persona writes one zone per
# paragraph and rarely repeats the zone name in each sentence:
#   0. the last anchor BEFORE it in the same clause ("Durango tops out near
#      55 while the lake ..." is Durango's 55), else
#   1. an anchor AFTER the number in the same clause ("47 up here"), else
#   2. the last anchor BEFORE it in the sentence, else
#   3. the last anchor in an earlier sentence of the same paragraph.
# A paragraph starts with no zone, so an unanchored number is never checked.
# WHICH DAY: the last day word before it (sentence, then paragraph), default
# the day the post is for. "tonight"/"overnight" may mean that day or the next.
# A day outside the site's window, or a vague one ("next week"), is unchecked:
# a false BLOCK on a sentence the site cannot speak to burns the morning.
# WHICH SIDE: the nearest "high(s)"/"low(s)" in the clause, else either.

LAKE_TEMP_TOLERANCE_F = 2

_LAKE_ANCHOR = re.compile(
    r"(?<!snotel at )(?<!snotel )"
    r"\b(?:vallecito\b(?!\s+(?:creek|snotel)\b)|the lake\b|lakeside\b|"
    r"up here\b|the florida\b(?!\s+road\b))", re.IGNORECASE)
_OTHER_ANCHOR = re.compile(
    r"\b(?:vallecito\s+(?:creek|snotel)|snotel|durango|animas|the valley|town|"
    r"bayfield|up the pine|the pine|ignacio|south county|weminuche|"
    r"high country|up high|the passes|coal bank|molas|red mountain|wolf creek|"
    r"lizard head|cumbres|elmore|the summits|the peaks|pass level)\b",
    re.IGNORECASE)

# "low to mid 50s" and "mid-to-upper 40s" are one phrase whose bucket is the
# union of the two modifiers; reading only the second one blocked honest copy.
_TEMP_BUCKET = re.compile(
    r"(?<![\w-])(?:(low|lower|mid|middle|upper|high)"
    r"(?:[- ]?(?:to|or)[- ]?(low|lower|mid|middle|upper|high))?[- ])?"
    r"(single digits|teens|([1-9])0'?s)\b", re.IGNORECASE)
_TEMP_NOT_UNIT = (r"""(?!\d|[.,:]\d|['"%]|\s*(?:%|percent|in\b|inch|ft\b|"""
                  r"""feet|cfs|mph|am\b|pm\b)|s\b)""")
_TEMP_DEGREE = re.compile(
    r"(?<![\w.,/:-])(-?\d{1,3})(?:\s*(?:-|to|and)\s*(-?\d{1,3}))?"
    r"\s*(?:°\s*F?|degrees?\b|deg\b|F\b)", re.IGNORECASE)
_TEMP_AFTER_KIND = re.compile(
    r"\b(?:highs?|lows?|high temps?|low temps?|tops? out|topping out|"
    r"bottoms? out|bottoming out)\b"
    r"(?:\s+(?:of|in|the|near|around|about|at|right|only|just|up|to|into|"
    r"reaching|somewhere|maybe|probably|close|between|roughly|a|for))*"
    r"\s+(-?\d{1,3})(?:\s*(?:-|to|and)\s*(-?\d{1,3}))?" + _TEMP_NOT_UNIT,
    re.IGNORECASE)
# These two only count in a sentence that is about temperature at all.
_TEMP_BETWEEN = re.compile(
    r"\bbetween\s+(-?\d{1,3})\s+and\s+(-?\d{1,3})" + _TEMP_NOT_UNIT,
    re.IGNORECASE)
_TEMP_BEFORE_ANCHOR = re.compile(
    r"(?<![\w.,/:-])(-?\d{1,3})\s+(?=(?:up here|at the lake|on the lake|"
    r"by the lake|at vallecito|lakeside)\b)", re.IGNORECASE)
_TEMP_CONTEXT = re.compile(
    r"\b(?:highs?|lows?|temps?|temperatures?|degrees|warm\w*|cold\w*|chilly|"
    r"freez\w*|tops? out|bottoms? out)\b|°", re.IGNORECASE)
_WIND_BEFORE = re.compile(r"\b(?:gusts?|gusting|winds?|mph)\b", re.IGNORECASE)

# Not "low"/"high" as half of a compound bucket ("low to mid 50s"): that is
# the size of the number, not which end of the day it is.
_KIND_WORD = re.compile(
    r"(?<!up )\b(?:(highs?|tops? out|topping out)|"
    r"(lows?|bottoms? out|bottoming out))\b"
    r"(?!\s+(?:country|weminuche|terrain|elevations?|ground|clouds?|end|"
    r"pressure|water)\b)"
    r"(?![- ]?(?:to|or)[- ]?(?:low|lower|mid|middle|upper|high)\b)",
    re.IGNORECASE)
_DAY_WORD = re.compile(
    r"\b(?:(sunday|monday|tuesday|wednesday|thursday|friday|saturday)|"
    r"(tomorrow)|(tonight|overnight)|(today|this morning|this afternoon)|"
    r"(next week|this weekend|the weekend|later this week|later in the week|"
    r"late week))\b", re.IGNORECASE)
_TEMP_CLAUSE_BREAK = re.compile(r",|;|\s(?:and|but)\s", re.IGNORECASE)
_WEEKDAYS = ["monday", "tuesday", "wednesday", "thursday", "friday",
             "saturday", "sunday"]


def _bucket_bounds(mod, mod2, body, digit):
    body = body.lower()
    if body == "single digits":
        return 0, 9
    base = 10 if body == "teens" else int(digit) * 10

    def one(m):
        m = (m or "").lower()
        if m in ("low", "lower"):
            return base, base + 3
        if m in ("mid", "middle"):
            return base + 3, base + 7
        if m in ("upper", "high"):
            return base + 7, base + 9
        return base, base + 9
    a = one(mod)
    b = one(mod2) if mod2 else a
    return min(a[0], b[0]), max(a[1], b[1])


def _temp_tokens(sentence):
    """Temperature mentions in one sentence: dicts with start, end, and
    either `bucket` (lo, hi) or `nums` [int, ...]. Non-overlapping, bucket
    phrases first."""
    toks = []

    def free(a, b):
        return all(b <= t["start"] or a >= t["end"] for t in toks)

    def nums_of(m, end):
        out = []
        for g in range(1, m.re.groups + 1):
            if m.group(g) is not None:
                out.append(int(m.group(g)))
        if re.match(r"\s+below\b", sentence[end:], re.IGNORECASE):
            out = [-abs(n) for n in out]
        return out

    for m in _TEMP_BUCKET.finditer(sentence):
        if _WIND_BEFORE.search(sentence[max(0, m.start() - 25):m.start()]):
            continue
        if free(m.start(), m.end()):
            toks.append({"start": m.start(), "end": m.end(),
                         "bucket": _bucket_bounds(m.group(1), m.group(2),
                                                   m.group(3), m.group(4))})
    contextual = [(_TEMP_DEGREE, True), (_TEMP_AFTER_KIND, True),
                  (_TEMP_BETWEEN, False), (_TEMP_BEFORE_ANCHOR, False)]
    has_context = bool(_TEMP_CONTEXT.search(sentence))
    for rx, always in contextual:
        if not always and not has_context:
            continue
        for m in rx.finditer(sentence):
            a = m.start(1)
            b = (m.end(2) if m.re.groups >= 2 and m.group(2) is not None
                 else m.end(1))
            if rx is _TEMP_DEGREE:
                b = m.end()
            if not free(a, b):
                continue
            nums = nums_of(m, m.end())
            if not nums or any(n < -40 or n > 110 for n in nums):
                continue
            toks.append({"start": a, "end": b, "nums": nums})
    toks.sort(key=lambda t: t["start"])
    return toks


def _day_choice(m, days, post_for_date):
    """The candidate day indexes a day word points at, or None (unchecked)."""
    import datetime as _dt
    if m.group(1):
        want = m.group(1).lower()
        for i, d in enumerate(days):
            wd = _WEEKDAYS[_dt.date.fromisoformat(d["date"]).weekday()]
            if wd == want:
                return [i]
        return None
    if m.group(2):
        return [1]
    if m.group(3):
        return [0, 1]
    if m.group(4):
        return [0]
    return None


def _clause_span(sentence, pos):
    starts = [0] + [m.end() for m in _TEMP_CLAUSE_BREAK.finditer(sentence)
                    if m.end() <= pos]
    start = max(starts)
    nxt = [m.start() for m in _TEMP_CLAUSE_BREAK.finditer(sentence)
           if m.start() >= pos]
    return start, (min(nxt) if nxt else len(sentence))


def _walk_lake_temps(days, text, post_for_date):
    """Yield (sentence, token, cands) for every lake-anchored temperature.

    The zone, day and kind resolution here is the whole of the lake rules'
    judgement, so both lake_temp_mismatch and lake_range_unprinted read it
    from this one place. `cands` is the [(day, kind), ...] the token was
    resolved against; a token the walk cannot place is not yielded at all.
    """
    if not days:
        return
    if post_for_date and days[0]["date"] != post_for_date:
        # The window must start on the post's own day; parse() guarantees it.
        return
    body = text or ""
    if body.lstrip().startswith("---"):
        parts = body.lstrip().split("---", 2)
        if len(parts) == 3:
            body = parts[2]
    for para in re.split(r"\n\s*\n", body):
        zone = None
        day_ctx = [0]
        for line in para.split("\n"):
            for sentence in _SENTENCE_SPLIT.split(line.strip()):
                if not sentence:
                    continue
                anchors = sorted(
                    [(m.start(), "lake") for m in _LAKE_ANCHOR.finditer(sentence)]
                    + [(m.start(), "other") for m in _OTHER_ANCHOR.finditer(sentence)])
                toks = _temp_tokens(sentence)
                masked = list(sentence)
                for t in toks:
                    for i in range(t["start"], t["end"]):
                        masked[i] = " "
                masked = "".join(masked)
                day_words = list(_DAY_WORD.finditer(sentence))
                for t in toks:
                    c0, c1 = _clause_span(sentence, t["start"])
                    after = [z for p, z in anchors if t["end"] <= p < c1]
                    before = [z for p, z in anchors if p < t["start"]]
                    # An anchor earlier in the SAME clause is nearer than one
                    # after it: "Durango tops out near 55 while the lake ...".
                    in_clause = [z for p, z in anchors if c0 <= p < t["start"]]
                    tz = (in_clause[-1] if in_clause else
                          after[0] if after else (before[-1] if before else zone))
                    if tz != "lake":
                        continue
                    prior = [m for m in day_words if m.start() < t["start"]]
                    idx = _day_choice(prior[-1], days, post_for_date) if prior else day_ctx
                    if idx is None:
                        continue
                    idx = [i for i in idx if i < len(days)]
                    if not idx:
                        continue
                    kinds = None
                    before_k = [m for m in _KIND_WORD.finditer(masked[c0:t["start"]])]
                    after_k = [m for m in _KIND_WORD.finditer(masked[t["end"]:c1])]
                    km = before_k[-1] if before_k else (after_k[0] if after_k else None)
                    if km is not None:
                        kinds = ["high"] if km.group(1) else ["low"]
                    else:
                        kinds = ["high", "low"]
                    cands = [(days[i], k) for i in idx for k in kinds]
                    yield sentence, t, cands
                if anchors:
                    zone = anchors[-1][1]
                if day_words:
                    last = _day_choice(day_words[-1], days, post_for_date)
                    day_ctx = last


def _site_says(cands):
    return ", ".join(f"{d['date']} {k} {d[k]['value']}"
                     + (f" (range {d[k]['range'][0]}-{d[k]['range'][1]})"
                        if d[k].get("range") else "")
                     for d, k in cands)


def lake_temp_mismatch(days, text, post_for_date):
    """The first lake temperature the site does not support, or None.

    `days` is the site's days as bundle["lake_forecast"]["days"] carries them
    (date, high/low {value, range}). Returns a dict: phrase, sentence, date,
    kind, site (the site's value(s) it was checked against).
    """
    for sentence, t, cands in _walk_lake_temps(days, text, post_for_date):
        if not _temp_supported(t, cands):
            return {
                "phrase": sentence[t["start"]:t["end"]].strip(),
                "sentence": sentence,
                "date": cands[0][0]["date"],
                "kind": "/".join(dict.fromkeys(k for _, k in cands)),
                "site": _site_says(cands),
            }
    return None


def _printed_numbers(sentence, skip):
    """Every integer in the sentence except the ones inside `skip` (start, end).

    A leading minus counts, because the site's winter lows reach below zero
    and "(range -1 to 10)" has to read as -1, not 1. A hyphen sitting between
    two digits is a range dash, not a sign: "(range 35-41)" is 35 and 41.
    """
    out = []
    for m in re.finditer(r"(?<![\w.])-?\d+", sentence):
        if m.start() >= skip[0] and m.end() <= skip[1]:
            continue
        out.append(int(m.group(0)))
    return out


def lake_range_unprinted(days, text, post_for_date):
    """The first lake temperature printed as a bare value where the site gives
    a range and the post does not print it, or None.

    This is the point-value rule reaching the one place it never covered.
    `lake_temp_mismatch` *requires* govallecito.com's own high and low be
    quoted exactly, so the figure itself cannot be a range -- which left the
    post free to print "a high of 37 and a low of 10" with [35,41] and [2,12]
    sitting unused in its own frontmatter. The 12-25 and 12-22 posts printed
    the range beside the value and read as this voice is supposed to read;
    12-26 did not, and the editor could only call it taste. The ask is not to
    stop quoting the site's number, it is to print the spread the site gives
    with it.

    The width is the whole post, not the sentence, and that was settled by
    replay rather than taste. Sentence width fires on 7 of the 11 published
    posts that carry lake data, 12-22 among them -- the morning the audit
    record keeps as its control, which prints "(range 29-35)" and "(range -1
    to 10)" and reads exactly as it should. A rule that cannot tell 12-22
    from 12-26 belongs with the editor. So the gate takes only what it can
    prove: a post that quotes the site's lake figures and never once shows
    the reader the spread behind any of them. A post that prints one range
    and leaves another bare is a judgement about emphasis, and the editor
    keeps it.

    Returns a dict: phrase, sentence, date, kind, value, range, site.
    """
    first_bare = None
    for sentence, t, cands in _walk_lake_temps(days, text, post_for_date):
        if len(cands) != 1:
            continue          # which side it is was never settled; say nothing
        day, kind = cands[0]
        side = day.get(kind) or {}
        rng = side.get("range")
        if not rng or len(rng) != 2 or rng[0] >= rng[1]:
            continue          # the site gives no spread, so there is none to print
        if "nums" not in t or len(t["nums"]) != 1:
            return None       # a range or a bucket: the post shows a spread
        if abs(t["nums"][0] - side.get("value", t["nums"][0])) > LAKE_TEMP_TOLERANCE_F:
            continue          # not the site's figure; lake_temp_mismatch owns that
        printed = _printed_numbers(sentence, (t["start"], t["end"]))
        if rng[0] in printed and rng[1] in printed:
            return None       # the range is right there
        if first_bare is None:
            first_bare = {
                "phrase": sentence[t["start"]:t["end"]].strip(),
                "sentence": sentence,
                "date": day["date"],
                "kind": kind,
                "value": side.get("value"),
                "range": list(rng),
                "site": _site_says(cands),
            }
    return first_bare


def _temp_supported(tok, cands):
    if "bucket" in tok:
        lo, hi = tok["bucket"]
        return any(lo <= d[k]["value"] <= hi for d, k in cands)
    tol = LAKE_TEMP_TOLERANCE_F
    for n in tok["nums"]:
        good = False
        for d, k in cands:
            side = d[k]
            if abs(n - side["value"]) <= tol:
                good = True
            rng = side.get("range")
            if rng and rng[0] - tol <= n <= rng[1] + tol:
                good = True
        if not good:
            return False
    return True


SITE_FORECAST_MISSING = "lake forecast from govallecito.com unavailable"


def holds_past_panel(reasons):
    """Reasons that a magistrate approval does not clear.

    The panel can judge writing; it cannot know what the website shows. With
    the site's lake forecast missing, the Vallecito numbers are Open-Meteo's
    and may contradict the site, so a person sees it first.
    """
    return any(r.startswith(SITE_FORECAST_MISSING) for r in reasons or [])


def evaluate(bundle, draft_text, *, first_30_days=False, calibrated=False):
    """Returns (verdict, reasons). Most severe verdict wins."""
    reasons = []
    verdict = PASS

    def escalate(new, why):
        nonlocal verdict
        reasons.append(why)
        order = {PASS: 0, REVIEW: 1, BLOCK: 2}
        if order[new] > order[verdict]:
            verdict = new

    # --- input integrity: BLOCK ------------------------------------------
    missing_required = [s for s in REQUIRED_SOURCES if s in bundle.get("missing", [])]
    if missing_required:
        escalate(BLOCK, f"required source(s) unavailable: {missing_required}")

    bad_bands = [b for b in REQUIRED_BANDS
                 if not bundle.get("bands", {}).get(b, {}).get("ok")]
    if bad_bands:
        escalate(BLOCK, f"forecast unavailable for band(s): {bad_bands} -- "
                        "a partial elevation forecast is worse than none")

    if not draft_text or len(draft_text.strip()) < 120:
        escalate(BLOCK, "draft is empty or implausibly short")

    # --- content safety: BLOCK -------------------------------------------
    for pattern, why in FORBIDDEN_PATTERNS:
        if re.search(pattern, draft_text, re.IGNORECASE):
            escalate(BLOCK, f"draft {why}")
    if FLORIDA_MISPRONUNCIATION.search(draft_text):
        escalate(BLOCK, "draft mispronounces Florida (it is fluh-REE-duh)")

    for symptom, evidence in prose_damage(draft_text):
        escalate(BLOCK, f"draft is malformed: {symptom} ({evidence!r})")

    stray = unsupported_home_reading(bundle, draft_text)
    if stray:
        escalate(BLOCK,
                 f"draft attributes a reading to the gauge or stake ({stray!r}) "
                 "that no hand-entered observation supports; there is nothing "
                 "in state/home_gauge.json for this date")

    # The lake's high and low are govallecito.com's. See lake_temp_mismatch.
    lake = bundle.get("lake_forecast")
    if lake:
        bad = lake_temp_mismatch(lake.get("days"), draft_text,
                                 bundle.get("post_for_date") or lake["days"][0]["date"])
        if bad:
            escalate(BLOCK,
                     f"draft gives a Vallecito temperature ({bad['phrase']!r}, "
                     f"in {bad['sentence']!r}) that does not match "
                     f"govallecito.com's lake forecast ({bad['site']}); quote "
                     "the site's number exactly, or a range only where the "
                     "site gives one")

        # "Ranges, not point values" never reached the lake line, because
        # lake_temp_mismatch requires the site's figure be quoted exactly.
        # That left the spread the site publishes sitting unread in the
        # post's own frontmatter: 12-26 printed "a high of 37 and a low of
        # 10" with [35,41] and [2,12] behind them, and the editor could only
        # call it taste. REVIEW, not BLOCK: the reader loses nothing they can
        # prove wrong from their porch, and a held morning is the one failure
        # this pipeline exists to prevent. A fault in the detector returns
        # nothing rather than costing a post.
        try:
            bare = lake_range_unprinted(
                lake.get("days"), draft_text,
                bundle.get("post_for_date") or lake["days"][0]["date"])
        except Exception:
            bare = None
        if bare and not bad:
            escalate(REVIEW,
                     f"draft prints the site's lake {bare['kind']} as a bare "
                     f"value ({bare['phrase']!r}, in {bare['sentence']!r}) and "
                     f"never shows the spread behind any lake figure; "
                     f"govallecito.com gives {bare['range'][0]}-{bare['range'][1]} "
                     f"for it -- print the range beside the number, as the "
                     "12-22 and 12-25 posts did")

    # Road status without a road-status source.
    if not bundle.get("roads"):
        stated, road_why = road_status_claim(draft_text)
        if stated:
            escalate(BLOCK, f"draft {road_why} ({stated!r}) with no live CDOT "
                            "data behind it -- forecast the roads and the "
                            "passes, link CDOT for status")

    # The persona rule "never a percentage," which the prompt has always
    # stated and nothing has ever enforced. The 2026-09-08 draft: "Pop's at 4%
    # this afternoon which is basically nothing." A probability of
    # precipitation expressed as a number is exactly the forecaster-voice tic
    # this persona is built to avoid; uncertainty is supposed to be expressed
    # by naming which models disagree.
    #
    # Two percentages are legitimate and must pass: percent of median, which is
    # the standard snowpack unit and appears in the local-language list, and
    # percent of full pool, which is how reservoir storage is reported.
    for m in re.finditer(r"\d+(?:\.\d+)?\s*(?:%|percent)", draft_text or "",
                         re.IGNORECASE):
        tail = draft_text[m.end():m.end() + 30].lower()
        if re.match(r"\s*(?:of\s+)?(?:median|average|full pool|capacity|normal)",
                    tail):
            continue
        escalate(BLOCK, f"draft states a bare percentage ({m.group(0).strip()!r}); "
                        "this voice never gives one, it names which models "
                        "disagree instead")
        break

    # "Ranges, never point values" is in the persona's Numbers section and
    # nothing enforced it. Every single draft reviewed 09-09 through 09-19 said
    # "gusts to 15mph" / "gusts up to 20mph" somewhere and every one had to be
    # hand-edited to "gusts 15-25" before it could publish. A point gust is
    # the easiest thing a reader can prove wrong from their own porch.
    m = POINT_GUST.search(draft_text or "")
    if m:
        escalate(BLOCK, f"draft gives a point-value gust ({m.group(0).strip()!r}); "
                        "gusts are always a range, e.g. 'gusts 15-25'")

    # 2026-09-19: "The GD is hinting at moisture returning by Tuesday." There
    # is no GD. The bundle carries exactly the models in MODEL_NAMES, so a
    # model the reader cannot look up is either a typo or an invention.
    bad_model = unknown_model_name(draft_text)
    if bad_model:
        escalate(BLOCK, f"draft names a model ({bad_model!r}) that is not in the "
                        "data; use Euro, GFS, ICON, GEM or the NWS discussion")

    # Should be unreachable: sanitize.clean() runs first. If this fires, the
    # sanitizer has a gap worth knowing about rather than shipping past.
    from . import sanitize as _san
    tells = _san.has_tells(draft_text)
    if tells:
        escalate(BLOCK, f"draft still contains {', '.join(tells)} after sanitising")

    # --- the site's lake forecast is missing: REVIEW ----------------------
    if "site_forecast" in (bundle.get("missing") or []):
        err = ((bundle.get("sources") or {}).get("site_forecast") or {}).get("error")
        escalate(REVIEW, f"{SITE_FORECAST_MISSING} ({err}); the Vallecito "
                         "high and low came from Open-Meteo and may not match "
                         "what the website shows")

    # --- life safety: REVIEW ---------------------------------------------
    if bundle.get("life_safety_alerts"):
        events = sorted({a["event"] for a in bundle["life_safety_alerts"]})
        escalate(REVIEW, f"active life-safety alert(s): {events}")

    if re.search(r"burn scar|416 (?:fire|scar)|missionary ridge", draft_text, re.IGNORECASE):
        escalate(REVIEW, "mentions a burn scar -- debris flows here have been "
                         "triggered by ordinary sub-two-year storms")

    if re.search(r"\bavalanche\b", draft_text, re.IGNORECASE):
        escalate(REVIEW, "mentions avalanche conditions -- link CAIC, never interpret")

    # --- forecast discipline: REVIEW -------------------------------------
    if _states_snow_beyond_3_days(draft_text, bundle):
        escalate(REVIEW, "appears to state snow amounts beyond day 3")

    if (bundle.get("snow_line") or {}).get("above_terrain"):
        stated = states_a_terrain_impossible_snow_line(draft_text)
        if stated:
            escalate(REVIEW,
                     f"states a snow line of {stated} ft on a day the derived "
                     "line sits above the passes, the Weminuche and everywhere "
                     "else anyone here goes; the post should say it is rain "
                     "everywhere including up high, rather than print a figure "
                     "for ground nobody stands on")

    if bundle.get("snow_line") and not calibrated:
        if not re.search(r"grain of salt|uncertain|could go either way|rough|best guess|not settled",
                         draft_text, re.IGNORECASE):
            escalate(REVIEW, "publishes an uncalibrated snow line without a hedge")

    if first_30_days:
        escalate(REVIEW, "first-30-days policy: review everything")

    return verdict, reasons


_DAY_WORDS = r"(?:four|five|six|seven|next week|late next week)"


def _states_snow_beyond_3_days(text, bundle):
    """Rough check for the cardinal sin: a snow number attached to a far-out day.

    Deliberately conservative -- it escalates to REVIEW, not BLOCK, because a
    false positive that makes a person glance at a draft costs almost nothing
    and a false negative costs the brand.
    """
    window = re.compile(
        rf"\d+\s*(?:-\s*\d+)?\s*(?:\"|inch|inches|in\b|ft|feet)[^.\n]{{0,80}}{_DAY_WORDS}",
        re.IGNORECASE)
    if window.search(text):
        return True
    reverse = re.compile(
        rf"{_DAY_WORDS}[^.\n]{{0,80}}\d+\s*(?:-\s*\d+)?\s*(?:\"|inch|inches)",
        re.IGNORECASE)
    return bool(reverse.search(text))


def states_a_terrain_impossible_snow_line(text):
    """An elevation figure at or above the terrain ceiling, next to "snow line".

    The range is read from snowline.TERRAIN_CEILING_FT rather than written out
    here. An earlier version hardcoded 13,000-19,999 to match a 13,000 ft
    ceiling, which is two copies of one number and therefore one lowering away
    from silently checking the wrong thing. That is the same defect that let
    publish._auto_title drift from its twin.

    Only meaningful on a day the bundle already flagged `above_terrain`. The
    prompt tells the model not to print a figure at all; this is the belt for
    those braces, and it catches the rounding case too, where a line computed
    just under the ceiling is written just over it. REVIEW rather than BLOCK:
    the figure is accurate, it is only useless, so a false positive costs one
    person one glance.
    """
    from . import snowline as _sl
    for m in re.finditer(r"\b(\d{1,2}),?(\d{3})\b", text or ""):
        value = int(m.group(1) + m.group(2))
        if not (_sl.TERRAIN_CEILING_FT <= value <= 20000):
            continue
        near = (text[max(0, m.start() - 60):m.end() + 60]).lower()
        if "snow line" in near or "snowline" in near or "snow-line" in near:
            return m.group(0)
    return None


def require_or_abort(bundle):
    """Hard precondition check before we even call the LLM.

    Saves a model call, and more importantly makes 'we had no data' a distinct,
    loudly-logged outcome rather than something the composer papers over.
    """
    problems = []
    if "alerts" in bundle.get("missing", []):
        problems.append("NWS alerts unavailable")
    for b in REQUIRED_BANDS:
        if not bundle.get("bands", {}).get(b, {}).get("ok"):
            problems.append(f"no forecast for {b}")
    return problems


# --- self-correction -------------------------------------------------------
#
# A BLOCK is not one thing. Two of them mean the data is wrong and no amount of
# rewriting will help. The rest mean the model wrote a sentence it was told not
# to write, and it will almost always fix that if you show it the complaint.
#
# This distinction is what turns a blocked morning into a published one. On
# 2026-09-08 the run landed on time, built a complete and accurate forecast,
# and was blocked over a single sentence: "The passes are dry." Blocking was
# right, the sentence was a road-status claim with no CDOT data behind it. But
# the outcome was a silent morning, which is the failure the whole rebuild was
# supposed to stop. One rewrite costs a few cents and about ten seconds.

_DATA_BLOCK_PREFIXES = (
    "required source(s) unavailable",
    "forecast unavailable for band(s)",
    "draft is empty",
)


def text_fixable(reasons):
    """True when every reason is about the writing rather than the inputs."""
    if not reasons:
        return False
    return not any(r.startswith(_DATA_BLOCK_PREFIXES) for r in reasons)


def correction_note(reasons):
    """The instruction handed back to the model on a rewrite.

    Phrased as a specific edit, not as a scolding and not as a restatement of
    the rules it already has. A model given "you violated rule 7" tends to
    rewrite everything and lose the good parts; a model given "that one
    sentence, here is why, change only it" keeps the post.
    """
    bullets = "\n".join(f"  - {r}" for r in reasons)
    return (
        "YOUR PREVIOUS DRAFT WAS REJECTED BY THE PUBLISHING GATE.\n\n"
        "Write the post again. Keep everything that was right: the same "
        "forecast, the same numbers, the same structure, the same voice. "
        "Change only what these complaints name.\n\n"
        f"{bullets}\n\n"
        "On road and pass conditions specifically, if that is what was "
        "flagged: you have weather data, not road data, for the passes and "
        "equally for the 501, the 240 and the pavement in town. Never write "
        "that a road IS dry, clear, icy, open or closed, and never write the "
        "adjective on its own either -- 'dry roads', 'wet pavement', 'clear "
        "conditions' are the same claim with the verb left out. Forecast it "
        "instead, in the future or conditional, and point at CDOT for the "
        "status. 'Coal Bank should stay dry through the morning' and \"I'd "
        "expect wet pavement by the afternoon commute\" are right. "
        "'The passes are dry' and 'Dry roads for the bus run' are not.\n\n"
        "On the gauge or snow stake specifically, if that is what was "
        "flagged: there is no reading from either one today. Take the mention "
        "out, and do not put a personal detail in its place.\n\n"
        "On wind, if that is what was flagged: every gust figure is a range. "
        "'Gusts 15-25 this afternoon' is right. 'Gusts to 15mph' is not.\n\n"
        "On model names, if that is what was flagged: the only models in "
        "your data are the Euro, GFS, ICON and GEM. Name one of those.\n\n"
        "On a Vallecito temperature, if that is what was flagged: the lake's "
        "high and low are the numbers in the VALLECITO (THE LAKE) block, the "
        "same ones govallecito.com prints. Quote them exactly, 'a high of 47', "
        "never a decade phrase that does not contain the number and never a "
        "figure from anywhere else. A range like 'between 42 and 46' only "
        "where the block gives one.\n\n"
        "Return only the post."
    )



# --- prose integrity -------------------------------------------------------
#
# THE BUG THIS CATCHES: 2026-10-03 published this, from the website, in public:
#
#   "Morning, its Saturday. Saturday, and the air's got that October bite..."
#   "...over the high country by afternoon., with just a slight chance of an
#    isolated afternoon shower over the high terrain."
#
# Both came out of the final-round auto-patch. Neither broke a single rule in
# this file: the figures were right, the roads were hedged, the models were
# real, the stamp matched the weekday. The gate passed it, the magistrate
# approved it, and the page got broken English.
#
# Every other check here asks whether a CLAIM is supportable. This one asks
# whether the text is well-formed English, which no amount of rebalancing the
# reviewers will establish, because a reviewer who writes a replacement
# sentence does not see the seam it will be spliced into.
#
# Deliberately narrow. It looks only for damage no human writer produces on
# purpose, so a false positive should be close to unheard of; the published
# corpus is checked against it in tests/test_prose_integrity.py.

# "Saturday. Saturday," and "the the". Three letters or more, so "in in" and
# ranges like "15 15" stay out of it. "had had" and "that that" are real
# English, rare in this voice, and not worth a false block.
_LEGITIMATE_DOUBLES = {"had", "that"}
# Not a possessive: "reaching down to -13 Wednesday. Wednesday's high is only
# 23." is ordinary English, and blocked round 1 of 2026-12-22 as malformed.
_DOUBLED_WORD = re.compile(r"\b([A-Za-z]{3,})\b([.,;:!?]*\s+)\1\b(?!['\u2019])",
                           re.IGNORECASE)

# A sentence that ended and then kept going: "by afternoon., with just a..."
# Also ",." and " ," and ",,". Two dots exactly, so an ASCII "..." is left
# alone. Doubled ! and ? are caught at two.
_ORPHAN_PUNCT = [
    (re.compile(r"[.!?][ \t]*[,;:]"), "a sentence ends and then continues with a comma"),
    (re.compile(r",[ \t]*\."), "a comma immediately followed by a full stop"),
    (re.compile(r"[ \t]+,"), "a space before a comma"),
    (re.compile(r",,"), "a doubled comma"),
    (re.compile(r"(?<!\.)\.\.(?!\.)"), "a doubled full stop"),
    (re.compile(r"[!?]{2,}"), "doubled terminal punctuation"),
]

_SHINGLE = 5


def _shingles(paragraph, n=_SHINGLE):
    words = re.findall(r"[a-z0-9']+", paragraph.lower())
    for i in range(len(words) - n + 1):
        yield " ".join(words[i:i + n])


def duplicated_phrase(text, n=_SHINGLE):
    """A run of n words repeated inside one paragraph.

    This is what a half-overwritten sentence looks like after the fact: the
    replacement and the orphaned tail of the original say the same thing twice.
    Five words rather than three or four, so ordinary repetition across a
    paragraph is not an offence; the duplication this is after is verbatim.
    """
    for para in re.split(r"\n\s*\n", text):
        seen = set()
        for sh in _shingles(para, n):
            if sh in seen:
                return sh
            seen.add(sh)
    return None


def prose_damage(text):
    """Returns a list of (symptom, quoted evidence). Empty when the text is clean.

    Only broken English, never weak writing. duplicated_phrase() is on purpose
    NOT in here: replayed over the saved corpus it fires on 2026-09-25's "a
    couple inches at most ... by tonight" twice in one paragraph, which is
    repetitive but not malformed. Blocking on it would disqualify a round the
    publish floor currently ships, and the floor is worth more than the
    repetition. It is reported to the review issue instead.

    Frontmatter is skipped: a YAML block legitimately holds "---" and repeated
    keys, and it is not prose.
    """
    body = text
    if body.lstrip().startswith("---"):
        parts = body.lstrip().split("---", 2)
        if len(parts) == 3:
            body = parts[2]

    found = []

    m = _DOUBLED_WORD.search(body)
    if m and m.group(1).lower() not in _LEGITIMATE_DOUBLES:
        found.append(("a word repeated back to back", m.group(0).strip()))

    for pattern, why in _ORPHAN_PUNCT:
        m = pattern.search(body)
        if m:
            start = max(0, m.start() - 40)
            found.append((why, body[start:m.end() + 40].strip()))
            break

    return found
