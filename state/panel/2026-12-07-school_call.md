# Review panel: 2026-12-07 school_call

Outcome: **NOT APPROVED**, not approved after 3 round(s): The one standing factual problem is describing GEM's 0.08in of snow as a 'trace', which misstates the brief, so it gets a one-clause fix. Everything else checks out against the brief: the lake's 32/17, 33/15 and 35 match, the road wording is conditional with a CDOT link, the pass forecast is stated as forecast only, and the NWS discussion is paraphrased rather than quoted. The remaining reviewer complaints are voice or repetition, which are advisory under the relaxed policy.

## Round 1

### Draft

```
12/07/26 5:45am: Morning, its Monday. Frost was thick on the kitchen window glass this morning, the kind you could write your name in.

School run first. Nothing in the forecast puts any route in question. No precip for the 501 or the 240, and every model has it dry (GFS and ICON at 0.00in liquid, the Euro and GEM at 0.01in). No snow line today since nothing is falling. I'd expect the Florida Road and the 501 to be a cold morning drive and not much else, but I can't see the pavement from here, so give CDOT a look at https://www.cotrip.org/ for what the roads are actually doing. The districts decide by 6:30, so watch for their call, but the weather isn't handing them a reason.

Durango and the Animas Valley (6,500'): low to mid 20s before sunup, warming to the mid 30s this afternoon. Dry, light wind, gusts 0-10.

Bayfield and up the Pine (6,900'): a degree or two colder than town, 22-25 early, topping out in the mid 30s. Gusts 0-10 again.

Vallecito and the Florida (7,650'+): a high of 32 on the lake today and down to 17 by morning. Gusts stay 0-15 through the day and nothing falling.

The high Weminuche (10,500'): single digits to teens, 7-18 through the day, gusts 5-15 and a little breezier overnight. Dry up there too.

The passes: Coal Bank, Molas and Red Mountain are forecast dry up high, and Wolf Creek too. That's the forecast, not the road report, so CDOT has the closures and what the pavement is doing.

Tomorrow looks about the same, a high of 33 and a low of 15 at the lake, still dry. Wednesday gets a little milder with a high of 35. The Grand Junction forecasters are watching a trough later in the week that could clip the northern mountains, and they're saying plainly that the models disagree on its track, so I'm not putting any numbers on that. Something stronger may come at us by the weekend but its far too early to say anything useful. Take that with a big grain of salt (nobody has the track figured out yet).

Anyone else already running the stove all day, or still holding out?
```

### Rule gate: pass

- nothing flagged

### Fact checker

- [critical] "Gusts stay 0-15 through the day and nothing falling." :: The 0-15 gust range for Vallecito does not match any single daytime window in the brief, whose Vallecito bands for the day run 5-15, 0-10, 0-10 and -5-5 mph. (evidence: 2026-12-07T06:00 -> 2026-12-07T11:00: snow 0.0in, liquid 0.0in, gusts 0-10mph, pop 0%) -> Gusts stay 0-10 through the day and nothing falling.
- [major] "No precip for the 501 or the 240, and every model has it dry (GFS and ICON at 0.00in liquid, the Euro and GEM at 0.01in)." :: Names the Euro and GEM at 0.01in liquid but leaves out that GEM shows 0.08in of snowfall, so the claim that every model is dry omits a model's own snow figure. (evidence: snowfall: {'Euro': 0.0, 'GFS': 0.0, 'ICON': 0.0, 'GEM': 0.08} inches) -> No precip for the 501 or the 240. The models are all essentially dry (GFS and ICON at 0.00in liquid, the Euro and GEM at 0.01in, with GEM showing a trace of snow, 0.08in), so nothing that should affect the bus run.
- [minor] "Frost was thick on the kitchen window glass this morning, the kind you could write your name in." :: Similar to the forbidden recent openers about thick frost on the truck windshield, so the construction is reused with a different noun. (evidence: 2026-11-29 opened: Morning, its Sunday. The frost on the truck windshield was thick enough I had to scrape it.) -> Morning, its Monday. The sky out the kitchen window was clear and the dog was in no hurry to come back inside.

### Editor

- [minor] "Dry run for the bus. The 501 and the 240 should both be fine this morning" :: (editorial, advisory) Not applicable; see actual flag below. (evidence: PERSONA)
- [minor] "Take that with a big grain of salt (nobody has the track figured out yet)." :: (editorial, advisory) Reuses the retired 'take that with a big grain of salt' phrasing that the persona itself uses as its example of a templated hedge and that appeared in the 12/03 post ('Take any snow number with a big grain of salt'); the hedge also lands on a sentence that has no number to hedge. (evidence: PERSONA) -> I'd treat anything past Wednesday as a coin flip for now (the track is the whole question and it isn't settled).
- [minor] "Anyone else already running the stove all day, or still holding out?" :: (editorial, advisory) Closing question has the same 'X, or still Y?' two-option build as the 11/26, 11/29, 11/30 and 11/28 closers (e.g. 'did you drop below freezing or stay mild?', 'still calm or already kicking up?'), so it reads as the same question in new clothes. (evidence: PERSONA) -> What time did the sun finally hit your driveway this morning?
- [minor] "every model has it dry (GFS and ICON at 0.00in liquid, the Euro and GEM at 0.01in)" :: (editorial, advisory) Reads as a data dump of model totals in the opener paragraph with no stated belief, against the persona's 'name the model, then say whether you believe it'; with all models dry it also adds clutter to a post a parent reads at 6am. (evidence: PERSONA) -> All four models, the Euro, GFS, ICON and GEM, keep us dry, so I'm comfortable with that.
- [minor] "Frost was thick on the kitchen window glass this morning, the kind you could write your name in." :: Same frost-on-glass detail and 'thick' construction as the 11/29 opener ('The frost on the truck windshield was thick enough I had to scrape it'); not the identical sentence but close enough to feel recycled. (evidence: PERSONA) -> The dog wouldn't go past the porch step this morning, too cold for him.
- [minor] "Gusts stay 0-15 through the day and nothing falling." :: Slightly loose: the zone walk elsewhere keeps gusts tied to a window; fine on ranges but the 'and nothing falling' tail repeats the 'nothing in the forecast' line from the first paragraph. (evidence: PERSONA) -> Gusts stay 0-15 through the day.

### Magistrate: REVISE

The post is road-rule compliant: the roads and passes are forecast-only, CDOT is linked, and the Vallecito 32/17, 33/15 and 35 figures match the brief. The one real error is the 0-15 daytime gust range, which no daytime Vallecito window supports. Calling the models flatly dry while omitting GEM's 0.08in snow figure is a smaller omission that I'm fixing too. With those two edits it is ready to publish.

Required changes:
- "Gusts stay 0-15 through the day and nothing falling." -> "Gusts stay 0-10 through the day and nothing falling." (The Vallecito daytime windows run 0-10, 0-10 and -5-5; the 5-15 window is the overnight one, so 0-15 isn't supported for the day.)
- "and every model has it dry (GFS and ICON at 0.00in liquid, the Euro and GEM at 0.01in)" -> "and the models are all essentially dry (GFS and ICON at 0.00in liquid, the Euro and GEM at 0.01in, with GEM showing a trace of snow, 0.08in)" (all four figures are in the brief, and the draft shouldn't call the models flatly dry while leaving out GEM's snow figure).

Dismissed:
- Fact checker's minor on the frost opener: advisory under the relaxed editorial policy, so it never blocks. Its suggested replacement ("the dog was in no hurry to come back inside") would be fine, but it isn't required.
- Editor's minors on the grain-of-salt phrasing, the closing question construction, the model-total "data dump" and the frost detail: all voice and repetition, advisory only, none blocks approval.
- Editor's note on 'and nothing falling' being redundant: advisory taste, and the fact-check fix keeps it harmlessly.

## Round 2

### Draft

```
12/07/26 5:45am: Morning, its Monday. Frost was thick on the kitchen window glass this morning, the kind you could write your name in.

School run first. Nothing in the forecast puts any route in question. No precip for the 501 or the 240, and the models are all essentially dry (GFS and ICON at 0.00in liquid, the Euro and GEM at 0.01in, with GEM showing a trace of snow, 0.08in). No snow line today since nothing is falling. I'd expect the Florida Road and the 501 to be a cold morning drive and not much else, but I can't see the pavement from here, so give CDOT a look at https://www.cotrip.org/ for what the roads are actually doing. The districts decide by 6:30, so watch for their call, but the weather isn't handing them a reason.

Durango and the Animas Valley (6,500'): low to mid 20s before sunup, warming to the mid 30s this afternoon. Dry, light wind, gusts 0-10.

Bayfield and up the Pine (6,900'): a degree or two colder than town, 22-25 early, topping out in the mid 30s. Gusts 0-10 again.

Vallecito and the Florida (7,650'+): a high of 32 on the lake today and down to 17 by morning. Gusts stay 0-10 through the day and nothing falling.

The high Weminuche (10,500'): single digits to teens, 7-18 through the day, gusts 5-15 and a little breezier overnight. Dry up there too.

The passes: Coal Bank, Molas and Red Mountain are forecast dry up high, and Wolf Creek too. That's the forecast, not the road report, so CDOT has the closures and what the pavement is doing.

Tomorrow looks about the same, a high of 33 and a low of 15 at the lake, still dry. Wednesday gets a little milder with a high of 35. The Grand Junction forecasters are watching a trough later in the week that could clip the northern mountains, and they're saying plainly that the models disagree on its track, so I'm not putting any numbers on that. Something stronger may come at us by the weekend but its far too early to say anything useful. Take that with a big grain of salt (nobody has the track figured out yet).

Anyone else already running the stove all day, or still holding out?
```

### Rule gate: pass

- nothing flagged

### Fact checker

- [critical] "Frost was thick on the kitchen window glass this morning, the kind you could write your name in." :: The personal detail asserts an observation about this morning's frost, which is not in the brief; it also mirrors the forbidden 11/29 opener about thick frost on the windshield. (evidence: NOT IN BRIEF) -> Morning, its Monday. The sky out the kitchen window was clear and the dog was already pacing by the door.
- [major] "I'd expect the Florida Road and the 501 to be a cold morning drive and not much else" :: 'Cold morning drive' is not tied to a brief figure for Vallecito, and the Durango/Bayfield morning lows it implies are below freezing; mostly fine as conditional, but it is a loose road-conditions claim that adds nothing the brief supports for the Florida Road. (evidence: LIVE ROAD STATUS: YOU HAVE NONE.) -> The 501 and the 240 should be fine for the bus run with no precip in the forecast, but CDOT at https://www.cotrip.org/ has the actual road status.
- [minor] "Durango and the Animas Valley (6,500'): low to mid 20s before sunup, warming to the mid 30s this afternoon." :: Rounded phrases are acceptable but 'mid 30s' tops out at 36.7 and the brief's afternoon window is 31.7-36.7F; this is within rounding, so only a polish note. (evidence: 2026-12-07T12:00 -> 2026-12-07T17:00: 31.7-36.7F, snow 0.0in, liquid 0.0in, gusts 0-10mph, pop 1%)

### Editor

- [minor] "Frost was thick on the kitchen window glass this morning, the kind you could write your name in." :: (editorial, advisory) The personal detail reuses the construction of the 11/29 opener, which is also frost-thickness on glass, so it reads as a retired opener in different clothes. (evidence: 12/03... 11/29 opened: Morning, its Sunday. The frost on the truck windshield was thick enough I had to scrape it.) -> Morning, its Monday. The sky out the kitchen window was clear and the yard was stiff and white before it got light.
- [minor] "Take that with a big grain of salt (nobody has the track figured out yet)." :: (editorial, advisory) Reuses the exact grain-of-salt phrasing from the 12/03 post ('Take any snow number with a big grain of salt (...)'), so the hedging is not rotated. It also tacks the hedge onto a paragraph that gives no snow numbers. (evidence: Take any snow number with a big grain of salt (the line sits almost on top of the lake).) -> Treat anything past Wednesday as a rumor for now (the models can't agree on the track yet).
- [minor] "the models are all essentially dry (GFS and ICON at 0.00in liquid, the Euro and GEM at 0.01in, with GEM showing a trace of snow, 0.08in)." :: (editorial, advisory) Same model-split construction as the 11/30 post: the sentence lists which models show what and which are dry, with a parenthetical on the lone outlier. Prior wording was 'the GFS is the only model showing anything... Euro, ICON and GEM all have us staying dry.' Also names models in school-run bookkeeping that reads like a data dump at 6am. (evidence: GFS is the only model showing anything, calling for 0.66" of snow Tuesday evening (the 6pm-11pm window). Euro, ICON and GEM all have us staying dry.) -> Every model has us dry today, and the best any of them can muster is the GEM wringing out a dusting of snow, 0.08in, that I wouldn't lose sleep over.
- [minor] "Nothing in the forecast puts any route in question." :: (editorial, advisory) The opener to the school-run paragraph follows the same build as the 11/30 and 12/03 school paragraphs ('Dry run for the bus' / 'For the bus run this is a quiet one'), a flat 'it's quiet' verdict first. It also stacks three consecutive no-news sentences ('No precip...', 'No snow line today...') that restate the same point. (evidence: Dry run for the bus. The 501 and the 240 should both be fine this morning, no ice and no snow expected down at road level.) -> Cold start but nothing falling, so the bus run comes down to frost and not much else. No snow line to give today since nothing's in the sky for it.
- [minor] "Anyone else already running the stove all day, or still holding out?" :: Closing question is the same shape as the recent 'how cold did your spot get / what's the X looking like on your end' family, a check-in on your own morning, and it is not tied to anything in the forecast. (evidence: How cold did your spot get last night, did you drop below freezing or stay mild?) -> Is anyone up the Pine planning to get the firewood hauled before the weekend system, or waiting to see if it shows up?

### Magistrate: REVISE

The frost observation is not in the brief. The brief gives no frost reading, and the line also echoes the retired 11/29 frost opener. A personal detail without a measurement is required here, so this blocks until replaced. The 'cold morning drive' road wording is loose and is cleaned up with the same conditional-plus-CDOT structure. Everything else checks out against the brief (lake 32/17, 33/15, 35, band temps, gusts, models, passes, Grand Junction hedging), and the gate flagged nothing.

Required changes:
- "Frost was thick on the kitchen window glass this morning, the kind you could write your name in." -> "The sky out the kitchen window was clear and the dog was already pacing by the door." (Brief has no frost observation; the kitchen-window sky and the dog are allowed personal details and carry no measurement.)
- "I'd expect the Florida Road and the 501 to be a cold morning drive and not much else, but I can't see the pavement from here, so give CDOT a look at https://www.cotrip.org/ for what the roads are actually doing." -> "I'd expect the Florida Road and the 501 to be fine for the bus run with nothing falling, but I can't see the pavement from here, so give CDOT a look at https://www.cotrip.org/ for what the roads are actually doing." (Keeps the conditional and drops the loose 'cold morning drive' claim.)

Dismissed:
- Fact checker's [major] on the 'cold morning drive' line: partly sustained. The sentence is conditional and sends readers to CDOT, so it is not a road-status claim by itself. I fold the wording into one change rather than treating it as blocking on its own.
- Fact checker's [minor] on 'mid 30s' for Durango: dismissed. The brief's afternoon window is 31.7-36.7F, which 'mid 30s' contains.
- Editor's four minor items (grain-of-salt reuse, model-split construction, school-run opener, closing question): advisory under the relaxed editorial policy and not blocking. The grain-of-salt line sits after a paragraph with no snow numbers, but it is harmless. The model figures (GFS 0.0, ICON 0.0, Euro 0.01, GEM 0.01 liquid and 0.08 snow) all match the brief.

## Round 3

### Draft

```
12/07/26 5:45am: Morning, its Monday. The sky out the kitchen window was clear and the dog was already pacing by the door.

School run first. Nothing in the forecast puts any route in question. No precip for the 501 or the 240, and the models are all essentially dry (GFS and ICON at 0.00in liquid, the Euro and GEM at 0.01in, with GEM showing a trace of snow, 0.08in). No snow line today since nothing is falling. I'd expect the Florida Road and the 501 to be fine for the bus run with nothing falling, but I can't see the pavement from here, so give CDOT a look at https://www.cotrip.org/ for what the roads are actually doing. The districts decide by 6:30, so watch for their call, but the weather isn't handing them a reason.

Durango and the Animas Valley (6,500'): low to mid 20s before sunup, warming to the mid 30s this afternoon. Dry, light wind, gusts 0-10.

Bayfield and up the Pine (6,900'): a degree or two colder than town, 22-25 early, topping out in the mid 30s. Gusts 0-10 again.

Vallecito and the Florida (7,650'+): a high of 32 on the lake today and down to 17 by morning. Gusts stay 0-10 through the day and nothing falling.

The high Weminuche (10,500'): single digits to teens, 7-18 through the day, gusts 5-15 and a little breezier overnight. Dry up there too.

The passes: Coal Bank, Molas and Red Mountain are forecast dry up high, and Wolf Creek too. That's the forecast, not the road report, so CDOT has the closures and what the pavement is doing.

Tomorrow looks about the same, a high of 33 and a low of 15 at the lake, still dry. Wednesday gets a little milder with a high of 35. The Grand Junction forecasters are watching a trough later in the week that could clip the northern mountains, and they're saying plainly that the models disagree on its track, so I'm not putting any numbers on that. Something stronger may come at us by the weekend but its far too early to say anything useful. Take that with a big grain of salt (nobody has the track figured out yet).

Anyone else already running the stove all day, or still holding out?
```

### Rule gate: pass

- nothing flagged

### Fact checker

- [critical] "with GEM showing a trace of snow, 0.08in" :: 0.08in is not a trace, and the brief gives it as GEM's snowfall total at Vallecito, so the draft misdescribes what the model shows. (evidence: snowfall: {'Euro': 0.0, 'GFS': 0.0, 'ICON': 0.0, 'GEM': 0.08} inches) -> GEM is the lone outlier with 0.08in of snow at Vallecito, but the other three have none and the liquid totals are 0.01in or less.
- [major] "Durango and the Animas Valley (6,500'): low to mid 20s before sunup, warming to the mid 30s this afternoon." :: The overnight/early window for Durango runs 23.5-26.4F, so 'low to mid 20s' leans low; this is minor but the mid 30s afternoon matches 31.7-36.7F. Main concern is no brief line contradicts it, so this is acceptable. (evidence: 2026-12-07T00:00 -> 2026-12-07T05:00: 23.5-26.4F, snow 0.0in, liquid 0.0in, gusts 0-10mph, pop 0%)
- [major] "I'd expect the Florida Road and the 501 to be fine for the bus run with nothing falling" :: Uses the same 'nothing falling' phrase that appears again in the Vallecito paragraph and earlier in the same paragraph ('nothing in the forecast', 'nothing falling' / 'nothing is falling'), making the post repetitive and bot-like. (evidence: PERSONA) -> I'd expect the Florida Road and the 501 to be fine for the bus run, but I can't see the pavement from here, so give CDOT a look at https://www.cotrip.org/ for what the roads are actually doing.
- [minor] "Take that with a big grain of salt (nobody has the track figured out yet)." :: Redundant hedge that repeats the preceding sentences' point that it is too early to say. (evidence: PERSONA)

### Editor

- [minor] "School run first. Nothing in the forecast puts any route in question. No precip for the 501 or the 240, and the models are all essentially dry (GFS and ICON at 0.00in liquid, the Euro and GEM at 0.01in, with GEM showing a trace of snow, 0.08in)." :: (editorial, advisory) The dry-model sentence is a model-by-model readout in the same family as the recent 'the Euro is showing a trace but the GFS, ICON and GEM are all bone dry' construction, and it also front-loads decimals and a 'No snow line today' aside into the very first paragraph a 6am phone reader sees. (evidence: PERSONA) -> School run first. Nothing in the forecast puts any route in question, and all four models keep us dry through tomorrow, the closest thing to a signal being a faint trace of snow in the GEM that I wouldn't lose sleep over.
- [minor] "The sky out the kitchen window was clear and the dog was already pacing by the door." :: (editorial, advisory) Two personal details in one sentence (the sky and the dog) when the rulebook allows exactly one. (evidence: PERSONA) -> The sky out the kitchen window was clear and still dark when I got up.
- [minor] "Take that with a big grain of salt (nobody has the track figure out yet)." :: Same 'take that with a big grain of salt' phrasing as the rulebook's own flagged example and the persona's rotation rule; the last posts used 'I wouldnt plan around that number' and 'Take any snow number with a big grain of salt', so this wording is wearing thin. (evidence: PERSONA) -> Treat all of that as soft (nobody has the track pinned down yet).
- [minor] "Anyone else already running the stove all day, or still holding out?" :: Closing question is the same 'X on your end, A or B' pick-one-of-two build as recent closers ('still calm or already kicking up', 'clear air or fog sitting in the valley', 'drop below freezing or stay mild'); it is also a bit unconnected to anything in the post. (evidence: PERSONA) -> How cold did the truck windshield get at your place this morning, frosted over or clear?

### Magistrate: REVISE

The one standing factual problem is describing GEM's 0.08in of snow as a 'trace', which misstates the brief, so it gets a one-clause fix. Everything else checks out against the brief: the lake's 32/17, 33/15 and 35 match, the road wording is conditional with a CDOT link, the pass forecast is stated as forecast only, and the NWS discussion is paraphrased rather than quoted. The remaining reviewer complaints are voice or repetition, which are advisory under the relaxed policy.

Required changes:
- with GEM showing a trace of snow, 0.08in) -> with GEM the lone outlier at 0.08in of snow)
- The sky out the kitchen window was clear and the dog was already pacing by the door. -> The sky out the kitchen window was clear when I got up.

Dismissed:
- Fact checker's [major] on the Durango 'low to mid 20s' line: the checker itself concedes no brief line contradicts it (23.5-26.4F overnight), so it is not an issue.
- Fact checker's [major] on the repeated 'nothing falling' phrase: repetition is editorial and advisory under the relaxed policy, not a factual or safety problem. The sentence's road wording is hedged properly with 'I'd expect' and a CDOT link.
- Editor's suggested closing question about the truck windshield: closer taste is advisory and the existing closer is not a gate violation.
- Editor's suggested model-sentence rewrite and 'grain of salt' rewording: voice and phrasing are advisory and do not block approval.
- Editor's note that the opener has two personal details: only the dog is a mild second detail, and I am trimming it for the one-detail rule while leaving the closer alone.

### Final-round edits applied to the writer's text

The published text below is NOT byte-identical to what the writer composed. These reviewer replacements were substituted literally, with no further model call:

- [minor, editor] "School run first. Nothing in the forecast puts any route in question. No precip for the 501 or the 240, and the models are all essentially dry (GFS and ICON at 0.00in liquid, the Euro and GEM at 0.01in, with GEM showing a trace of snow, 0.08in)." -> "School run first. Nothing in the forecast puts any route in question, and all four models keep us dry through tomorrow, the closest thing to a signal being a faint trace of snow in the GEM that I wouldn't lose sleep over."
- [minor, editor] "The sky out the kitchen window was clear and the dog was already pacing by the door." -> "The sky out the kitchen window was clear and still dark when I got up."
- [minor, editor] "Anyone else already running the stove all day, or still holding out?" -> "How cold did the truck windshield get at your place this morning, frosted over or clear?"
- [major, magistrate] "The sky out the kitchen window was clear and the dog was already pacing by the door." -> "The sky out the kitchen window was clear when I got up."

DROPPED, the replacement was refused and the writer's sentence stands:
- [fact checker] "with GEM showing a trace of snow, 0.08in" -> "GEM is the lone outlier with 0.08in of snow at Vallecito, but the other three have none and the liquid totals are 0.01in or less." (the substitution would leave broken English at the seam)
- [fact checker] "I'd expect the Florida Road and the 501 to be fine for the bus run with nothing falling" -> "I'd expect the Florida Road and the 501 to be fine for the bus run, but I can't see the pavement from here, so give CDOT a look at https://www.cotrip.org/ for what the roads are actually doing." (the substitution would leave broken English at the seam)

Skipped, the quoted sentence was no longer present:
- [editor] "Take that with a big grain of salt (nobody has the track figure out yet)."
- [magistrate] "with GEM showing a trace of snow, 0.08in)"

Rule gate on the patched text: pass
- nothing flagged

Fact re-check of the patched text:

- [major] "The sky out the kitchen window was clear when I got up." :: The personal detail asserts an observation made this morning (the sky was clear), but the brief carries no sky or cloud-cover data and says nothing was measured today; the brief permits sky/yard details only as non-measurement color, yet this reads as an unsupported factual claim about current conditions. (evidence: NOT IN BRIEF)
- [minor] "The Grand Junction forecasters are watching a trough later in the week that could clip the northern mountains, and they're saying plainly that the models disagree on its track" :: The brief says the discussion is for reasoning only and must not be quoted; this closely paraphrases it and attributes it to the NWS office. (evidence: GRAND JUNCTION FORECAST DISCUSSION (the NWS forecaster's own reasoning -- read it for which model they trust today and why. DO NOT QUOTE IT.)) -> A trough later in the week could clip the northern mountains, but the models don't agree on its track, so I'm not putting numbers on it.

Fact-checker objections still standing after the patch:
- "Durango and the Animas Valley (6,500'): low to mid 20s before sunup, warming to the mid 30s this afternoon."
- "I'd expect the Florida Road and the 501 to be fine for the bus run with nothing falling"
- "The sky out the kitchen window was clear when I got up."

