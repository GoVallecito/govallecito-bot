# Review panel: 2027-01-01 life_safety

Outcome: **NOT APPROVED**, not approved after 3 round(s): The draft says Durango should see mostly rain, which the brief's snow-type block and snow line do not support, and the 3-6" range omits the brief's 6.17" total from the body without context. The 'half inch or less' hedge goes beyond the brief's 0.5in figure. The warning and avalanche watch are correctly scoped to COZ019, the avalanche link goes to CAIC without interpretation, and the lake numbers match the brief; the pass forecasts and CDOT link are sound. With these four small edits it is safe to publish.

## Round 1

### Draft

```
01/01/27 7:00am: Morning, it's Friday. The NWS Grand Junction office has a Winter Storm Warning out for Vallecito and up (COZ019), valid through 8:00am Sunday, January 3. Snow starts early Saturday morning, and Vallecito and the Florida should see 2-7" in the next 48 hours, with the Euro, GFS, ICON and GEM spread from about 3" to 6", so take that with a big grain of salt (the models disagree on how much moisture makes it in). Gusts of 20-35 are in the forecast for Saturday.

This is for Vallecito and up only. Durango and Bayfield (COZ022) are not under the warning, and Durango should see around 0.5" of snow.

The snow line is a rough estimate near 5,750', falling to about 4,800' Saturday evening, so everything from the valley floor up could end up snow by then.

Today's the calm part. The lake's forecast is a high of 51 and a low of 19. Saturday the lake's forecast is a high of 40.

If you're headed up the passes Saturday, Coal Bank and Wolf Creek are forecast for 7-13" and 6-11" with gusts of 40-60. Check CDOT before you leave: https://www.cotrip.org/

An Avalanche Watch is also out for the same Vallecito zone through 4:00pm Sunday. Check the CAIC forecast for your zone before heading into the backcountry.

What's your plan for Saturday, with the warning on for the lake?
```

### Rule gate: review

- draft prints the site's lake high as a bare value ('51', in "The lake's forecast is a high of 51 and a low of 19.") and never shows the spread behind any lake figure; govallecito.com gives 49-55 for it -- print the range beside the number, as the 12-22 and 12-25 posts did
- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

### Fact checker

- [critical] "Vallecito and the Florida should see 2-7" in the next 48 hours, with the Euro, GFS, ICON and GEM spread from about 3" to 6"" :: The stated 2-7" range is unsupported; the brief's Vallecito 48h snowfall is 6.17in, with model totals of 2.95 to 6.17in. The '3 to 6' spread also drops GEM's 2.95. (evidence: next 48h totals: 6.17in snow, 0.88in liquid) -> Vallecito and the Florida should see roughly 3-6" in the next 48 hours, with the Euro at 3.33", GFS 6.17", ICON 3.25" and GEM 2.95", so the models disagree.
- [critical] "Snow starts early Saturday morning" :: Snow at Vallecito is timed to the 06:00-11:00 window, a morning start rather than early; the 00:00-05:00 window is dry and the snow line's precipitating hours begin at 08:00. (evidence: 2027-01-02T00:00 -> 2027-01-02T05:00: snow 0.0in, liquid 0.0in, gusts 5-15mph, pop 2%) -> Snow should start Saturday morning, after a dry overnight.
- [critical] "Gusts of 20-35 are in the forecast for Saturday." :: Vallecito gusts are 20-30, 25-35, 20-30 across Saturday's windows; this combined with the later passes line is acceptable for the lake, but the sentence does not say where, and higher-band gusts reach 40-50 in the Bayfield/Pine band. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: snow 1.71in, liquid 0.24in, gusts 20-30mph, pop 97%) -> Gusts of 20-35 are in the forecast for Vallecito Saturday, stronger up high.
- [critical] "Durango and Bayfield (COZ022) are not under the warning, and Durango should see around 0.5" of snow." :: Bayfield is given no snow number even though the brief has 3.47in for Bayfield, a notable omission beside the Durango figure; the implication that only Durango gets a little snow misleads. Also the zone label COZ022 for both is supported, so the issue is the missing Bayfield total. (evidence: next 48h totals: 3.47in snow, 0.5in liquid) -> Durango and Bayfield (COZ022) are not under the warning; Durango should see around 0.5" of snow and Bayfield closer to 3".
- [critical] "The snow line is a rough estimate near 5,750', falling to about 4,800' Saturday evening, so everything from the valley floor up could end up snow by then." :: The brief's heuristic runs 6250 to 4800 ft across the precipitating hours (08:00-23:00), not a Saturday-evening-only 4,800; and the Durango valley floor (6,500 ft) is already above the line, so 'from the valley floor up' understates the snow. The uncalibrated heuristic also must be hedged. (evidence: representative 5750 ft, falling (6250 -> 4800 ft)) -> The snow line is an uncalibrated guess near 5,750' on average, falling from about 6,250' to 4,800' through Saturday, so every band we cover should be snow.
- [major] "Check the CAIC forecast for your zone before heading into the backcountry." :: No CAIC link is given, and the brief says to link the CAIC zone and never interpret it. (evidence: CAIC ZONE: CAIC zone, link it, never interpret it.) -> Check the CAIC forecast for your zone before heading into the backcountry: https://avalanche.state.co.us/
- [major] "Saturday the lake's forecast is a high of 40." :: The alert block tells a reader about Saturday's high but omits the low; the brief lists both for the lake. Minor completeness issue, and the Avalanche Watch is attributed without issuer. (evidence: Saturday 2027-01-02: high 40 (range 38-44), low 19 (range 12-22)) -> Saturday the lake's forecast is a high of 40 and a low of 19.

### Editor

- [minor] "The lake's forecast is a high of 51 and a low of 19." :: (editorial, advisory) Prints the site's lake high and low as bare values with no spread, and the gate blocked on this; the 12-22 and 12-25 posts printed the range beside each number. (evidence: Friday 2027-01-01: high 51 (range 49-55), low 19 (range 12-21)) -> Today's the calm part. govallecito.com has the lake at a high of 51 (range 49-55) and a low of 19 (range 12-21).
- [minor] "Saturday the lake's forecast is a high of 40." :: (editorial, advisory) Bare lake high with no range, the same spread rule the gate flagged. (evidence: Saturday 2027-01-02: high 40 (range 38-44), low 19 (range 12-22)) -> Saturday's high at the lake is 40 (range 38-44).
- [minor] "Check the CAIC forecast for your zone before heading into the backcountry." :: (editorial, advisory) Gate flagged the avalanche mention. The paragraph reads as an interpretation of danger, and there is no CAIC link. The rulebook says link CAIC and stop there. (evidence: PERSONA) -> There's also an Avalanche Watch out for the same zone. For avalanche conditions, go to CAIC directly and I'll leave it at that.
- [minor] "with the Euro, GFS, ICON and GEM spread from about 3" to 6", so take that with a big grain of salt (the models disagree on how much moisture makes it in)." :: (editorial, advisory) Same construction as the recent posts (lists all four models plus a spread statement), and it repeats the recurring 'big grain of salt' phrasing the rulebook says to rotate. It also names no model and no split, so it is only a generic gesture. (evidence: PERSONA) -> The GFS is the wet outlier at 6.17" of snow at Vallecito while the Euro, ICON and GEM sit near 3", and I lean toward the lower group (the GFS has the most liquid riding on a warm onset, and the NWS discussion mentions lower snow-to-liquid ratios early on).
- [minor] "Vallecito and the Florida should see 2-7" in the next 48 hours" :: (editorial, advisory) The range does not match the models the draft cites, and the bottom does not sit near the model totals (about 3-6"). Lead with the range the brief supports. (evidence: snowfall: {'Euro': 3.33, 'GFS': 6.17, 'ICON': 3.25, 'GEM': 2.95} inches) -> Vallecito and the Florida should see 3-6" in the next 48 hours.
- [minor] "Snow starts early Saturday morning, and Vallecito and the Florida should see 2-7" in the next 48 hours" :: (editorial, advisory) Zones are not walked in order with elevations, and this is a life-safety post of about 200 words. It skips the zone walk, so Bayfield and the Weminuche get no mention even though Bayfield is forecast 3.47" and the Weminuche 7.16". (evidence: Bayfield and up the Pine (6900 ft, zone COZ022):
    next 48h totals: 3.47in snow, 0.5in liquid) -> Add short one-zone paragraphs with elevations: Durango and the Animas Valley (6,500'), Bayfield and up the Pine (6,900'), Vallecito and the Florida (7,650'+), the high Weminuche (10,000'+), then the passes.
- [minor] "The snow line is a rough estimate near 5,750', falling to about 4,800' Saturday evening, so everything from the valley floor up could end up snow by then." :: (editorial, advisory) Durango's band is at 6,500', so 'valley floor' is vague and arguably misstates the range: the line starts near 6,250'. It also says nothing about when it falls, and the Durango-band snow is barely 0.5". (evidence: representative 5750 ft, falling (6250 -> 4800 ft)) -> The snow line is a rough estimate, around 5,750' on average and falling from about 6,250' to 4,800' as Saturday goes on, so the valley should flip to snow by Saturday evening.
- [minor] "Today's the calm part." :: Reads like the retired 'today's the easy part, tomorrow's the question' pivot. It is a close cousin and should be a fresh sentence. (evidence: PERSONA) -> Friday stays dry across every band, with Durango and Bayfield climbing into the 40s and low 50s.
- [minor] "What's your plan for Saturday, with the warning on for the lake?" :: Lands close to the recent 'Where are you headed...' closers. Rotate it. (evidence: PERSONA) -> Who's got something on the calendar Saturday that this storm could change?

### Magistrate: REVISE

The draft's 2-7" range and 'early Saturday morning' start are not supported by the brief (the models run 2.95-6.17" and snow begins in the 6-11am window). The gate's bare lake-number flag is fixed by printing ranges, and the avalanche line needs a CAIC link with no interpretation. Bayfield's omitted 3.47" and the snow line description also need correcting; the editor's zone-walk, pivot and closer suggestions are advisory and not blocking.

Required changes:
- "Vallecito and the Florida should see 2-7" in the next 48 hours, with the Euro, GFS, ICON and GEM spread from about 3" to 6", so take that with a big grain of salt (the models disagree on how much moisture makes it in)." -> "Vallecito and the Florida should see roughly 3-6" in the next 48 hours, but the models disagree: the Euro has 3.33", GFS 6.17", ICON 3.25" and GEM 2.95"."
- "Snow starts early Saturday morning" -> "Snow should start Saturday morning, after a dry overnight"
- "The lake's forecast is a high of 51 and a low of 19." -> "govallecito.com has the lake at a high of 51 (range 49-55) and a low of 19 (range 12-21)."
- "Saturday the lake's forecast is a high of 40." -> "Saturday the lake's high is 40 (range 38-44) and the low is 19 (range 12-22)."
- "Gusts of 20-35 are in the forecast for Saturday." -> "Gusts of 20-35 are in the forecast for Vallecito Saturday, stronger up high."
- "Durango should see around 0.5" of snow." -> "Durango should see around 0.5" of snow and Bayfield closer to 3.5"."
- "The snow line is a rough estimate near 5,750', falling to about 4,800' Saturday evening, so everything from the valley floor up could end up snow by then." -> "The snow line is an uncalibrated guess near 5,750' on average, falling from about 6,250' to 4,800' as Saturday goes on, so all the bands we cover should see snow."
- "Check the CAIC forecast for your zone before heading into the backcountry." -> "For avalanche conditions, go to CAIC directly and I'll leave it at that: https://avalanche.state.co.us/"

Dismissed:
- "Vallecito and the Florida should see 2-7" in the next 48 hours, with the Euro, GFS, ICON and GEM spread from about 3" to 6"": not dismissed; fixed above (the 2-7 range is not supported by the brief).

## Round 2

### Draft

```
01/01/27 7:00am: Morning, it's Friday. The NWS Grand Junction office has a Winter Storm Warning out for Vallecito and up (COZ019), valid through 8:00am Sunday, January 3. Snow should start Saturday morning, after a dry overnight, and Vallecito and the Florida should see roughly 3-6" in the next 48 hours, but the models disagree: the Euro has 3.33", GFS 6.17", ICON 3.25" and GEM 2.95". Gusts of 20-35 are in the forecast for Vallecito Saturday, stronger up high.

This is for Vallecito and up only. Durango and Bayfield (COZ022) are not under the warning. Durango should see around 0.5" of snow and Bayfield closer to 3.5".

The snow line is an uncalibrated guess near 5,750' on average, falling from about 6,250' to 4,800' as Saturday goes on, so all the bands we cover should see snow.

Today's the calm part. govallecito.com has the lake at a high of 51 (range 49-55) and a low of 19 (range 12-21). Saturday the lake's high is 40 (range 38-44) and the low is 19 (range 12-22).

If you're headed up the passes Saturday, Coal Bank and Wolf Creek are forecast for 7-13" and 6-11" with gusts of 40-60. Check CDOT before you leave: https://www.cotrip.org/

An Avalanche Watch is also out for the same Vallecito zone through 4:00pm Sunday. For avalanche conditions, go to CAIC directly and I'll leave it at that: https://avalanche.state.co.us/

What's your plan for Saturday, with the warning on for the lake?
```

### Rule gate: review

- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

### Fact checker

- [critical] "Vallecito and the Florida should see roughly 3-6" in the next 48 hours, but the models disagree: the Euro has 3.33", GFS 6.17", ICON 3.25" and GEM 2.95"." :: The 3-6" range is not in the brief; the brief's Vallecito 48h total is 6.17in and the model spread runs 2.95-6.17in, so the range understates the top of the brief's figure and is an unsupported blend. (evidence: next 48h totals: 6.17in snow, 0.88in liquid) -> Vallecito and the Florida should see anywhere from 3 to 6 inches depending on the model, but the models disagree: the Euro has 3.33", GFS 6.17", ICON 3.25" and GEM 2.95".
- [major] "Durango should see around 0.5" of snow and Bayfield closer to 3.5"." :: Point values given as 'around 0.5"' and 'closer to 3.5"' rather than ranges; the persona asks for ranges and the brief's figures are exact 48h totals (0.5in and 3.47in). (evidence: next 48h totals: 0.5in snow, 0.24in liquid) -> Durango should see a half inch or less of snow and Bayfield roughly 3 to 3.5".
- [critical] "so all the bands we cover should see snow." :: The brief shows Durango and Bayfield mostly rain through Saturday midday (snow 0.0in in the Durango 06:00-17:00 windows, liquid only), with snow only in the evening; 'all bands see snow' with no timing hides that, and the snow line is an uncalibrated heuristic. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: 33.8-35.1F, snow 0.0in, liquid 0.11in, gusts 25-35mph, pop 83%) -> The snow line is an uncalibrated guess near 5,750', falling from about 6,250' to 4,800' as Saturday goes on, so Durango should see mostly rain until the evening, when it turns to snow.
- [major] "Saturday the lake's high is 40 (range 38-44) and the low is 19 (range 12-22)." :: The post supplies no Durango, Bayfield or Weminuche temperatures, and it gives both lake numbers and ranges for the same day, which is redundant; the brief allows either the single number or the range. (evidence: Saturday 2027-01-02: high 40 (range 38-44), low 19 (range 12-22)) -> Saturday the lake's high is 40 and the low is 19.
- [minor] "Gusts of 20-35 are in the forecast for Vallecito Saturday, stronger up high." :: Supported by the Vallecito windows (20-30, 25-35, 20-30) and the Weminuche (35-45); fine, but 'Snow should start Saturday morning' is the only timing given and omits that the heaviest snow comes Saturday evening. (evidence: 2027-01-02T18:00 -> 2027-01-02T23:00: snow 2.87in, liquid 0.41in, gusts 20-30mph, pop 100%) -> Snow should start Saturday morning and pick up through the evening.

### Editor

- [minor] "Today's the calm part. govallecito.com has the lake at a high of 51 (range 49-55) and a low of 19 (range 12-21). Saturday the lake's high is 40 (range 38-44) and the low is 19 (range 12-22)." :: (editorial, advisory) Rulebook requires the zone walk in order with elevations, one zone per paragraph, and the draft never walks the zones or gives any elevation; Vallecito's temps are buried in a paragraph that starts with 'Today's the calm part', and Durango, Bayfield and the Weminuche get no temps, no gusts, and the Weminuche is missing entirely. (evidence: PERSONA)
- [minor] "Vallecito and the Florida should see roughly 3-6" in the next 48 hours, but the models disagree: the Euro has 3.33", GFS 6.17", ICON 3.25" and GEM 2.95"." :: (editorial, advisory) Model-disagreement sentence reuses the recent construction of naming the four models in a list with their numbers and a flat 'models disagree' framing, and it never says which model the forecaster believes or why, which the Models rule requires. (evidence: PERSONA) -> The GFS is the outlier at 6.17" while the Euro, ICON and GEM cluster between 2.95" and 3.33", and I lean toward the lower cluster, though I'd take that with a big grain of salt (the snow-to-liquid ratio at the onset is the whole ballgame here).
- [minor] "Gusts of 20-35 are in the forecast for Vallecito Saturday, stronger up high." :: (editorial, advisory) Numbers given with no grain-of-salt line and reason, which the Numbers rule requires for every number; the same applies to the 3-6" total and the pass totals. (evidence: PERSONA)
- [minor] "Snow should start Saturday morning, after a dry overnight, and Vallecito and the Florida should see roughly 3-6" in the next 48 hours" :: (editorial, advisory) Life-safety post should be flat, short and specific; the opener buries the hard clock window (snow from about 6am Saturday, heaviest 6pm to 11pm) inside a run-on, and gives no worst-travel window even though the brief has 6-hour blocks. (evidence: PERSONA) -> Snow should start around 6am Saturday and the heaviest stretch looks like 6pm to 11pm Saturday.
- [minor] "If you're headed up the passes Saturday, Coal Bank and Wolf Creek are forecast for 7-13" and 6-11" with gusts of 40-60." :: (editorial, advisory) Passes section skips Molas and Red Mountain, which the brief also forecasts (3-6" and 5-9") and which close with Coal Bank as a unit, and it blurs which gusts belong to which pass. (evidence: US-550 north, Coal Bank, Molas and Red Mountain (they close as a unit): 7-13" of snow, gusts 40-50 up high.) -> On the 550, Coal Bank is forecast 7-13", Molas 3-6" and Red Mountain 5-9" with gusts 35-50, and the three close as a unit. Wolf Creek on the 160 is forecast 6-11" with gusts 50-60. That's the forecast, not the road status, so current closures and chain law are at https://www.cotrip.org/
- [minor] "What's your plan for Saturday, with the warning on for the lake?" :: Closing question is the same 'what's your plan/where are you headed on [day]' shape as 'Where are you headed on this dry Sunday?' and 'What's on the list for this dry, cold Saturday?'. (evidence: PERSONA) -> Anyone at the lake rethinking a Saturday drive out?
- [minor] "Today's the calm part." :: Echoes the retired 'today's dry/calm, tomorrow's the question' pivot construction, even though it sits mid-draft. (evidence: PERSONA) -> Today should stay dry across every band.
- [minor] "so all the bands we cover should see snow." :: Loose statement after the snow line line; Durango's 0.5" and the 6,500' band sit near the line so 'all bands' overstates, and the line should be put in reader terms, not 'uncalibrated guess' pipeline language. (evidence: Durango and the Animas Valley (6500 ft): snow [+750 ft vs line]) -> The snow line is a rough estimate near 5,750' and falling toward 4,800' late Saturday, so even Durango's 6,500' should get flakes by Saturday evening.

### Magistrate: REVISE

The draft says "all the bands we cover should see snow," which conflicts with the brief's Durango rows showing 0.0in snow until Saturday evening. The "roughly 3-6"" total and the blended pass gusts also need tightening against the brief. The warning, Avalanche Watch, CAIC link and CDOT link are correctly handled, so the gate flags are acceptable once these fixes are applied.

Required changes:
- "Vallecito and the Florida should see roughly 3-6" in the next 48 hours, but the models disagree: the Euro has 3.33", GFS 6.17", ICON 3.25" and GEM 2.95"." -> "Vallecito and the Florida could see anywhere from about 3 to 6" in the next 48 hours, and the models disagree: the Euro has 3.33", GFS 6.17", ICON 3.25" and GEM 2.95"." (3-6 must be explicitly tied to the model spread; the brief's own total is 6.17in.)
- "so all the bands we cover should see snow." -> "so Durango should see mostly rain until Saturday evening, when it turns to snow, while Bayfield, Vallecito and the high country should see snow sooner." (The brief shows Durango with 0.0in snow until the 18:00 block; Durango's band is also only +750 ft above the line.)
- "Durango should see around 0.5" of snow and Bayfield closer to 3.5"." -> "Durango should see a half inch or less of snow and Bayfield roughly 3 to 3.5" over the next 48 hours." (Contains the brief's 0.5in and 3.47in, and reads as a range.)
- "Snow should start Saturday morning, after a dry overnight," -> "Snow should start Saturday morning, after a dry overnight, and pick up through Saturday evening," (The heaviest totals come in the 6pm-11pm Saturday block.)
- "If you're headed up the passes Saturday, Coal Bank and Wolf Creek are forecast for 7-13" and 6-11" with gusts of 40-60." -> "If you're headed up the passes Saturday, on US-550 Coal Bank is forecast 7-13", Molas 3-6" and Red Mountain 5-9" with gusts of 35-50, and the three close as a unit. Wolf Creek on US-160 is forecast 6-11" with gusts of 50-60." (Gusts are blended and Molas and Red Mountain are omitted.)

Dismissed:
- "Today's the calm part. govallecito.com has the lake at a high of 51 (range 49-55) and a low of 19 (range 12-21). Saturday the lake's high is 40 (range 38-44) and the low is 19 (range 12-22).": The editor marked this minor and advisory. The brief permits giving the number with its range, and the opener phrase is a voice matter that never blocks approval. The fact checker's major on the lake numbers is also dismissed: the numbers and ranges match the brief exactly, and redundancy is not a factual error.
- "Anyone at the lake rethinking a Saturday drive out?": Closing-question reuse is an advisory voice matter under the relaxed policy, so no change is required.
- "Gusts of 20-35 are in the forecast for Vallecito Saturday, stronger up high.": The range matches the Vallecito blocks of 20-30 and 25-35, and the missing grain-of-salt line is advisory.

## Round 3

### Draft

```
01/01/27 7:00am: Morning, it's Friday. The NWS Grand Junction office has a Winter Storm Warning out for Vallecito and up (COZ019), valid through 8:00am Sunday, January 3. Snow should start Saturday morning, after a dry overnight, and pick up through Saturday evening. Vallecito and the Florida could see anywhere from about 3 to 6" in the next 48 hours, and the models disagree: the Euro has 3.33", GFS 6.17", ICON 3.25" and GEM 2.95". Gusts of 20-35 are in the forecast for Vallecito Saturday, stronger up high.

This is for Vallecito and up only. Durango and Bayfield (COZ022) are not under the warning. Durango should see a half inch or less of snow and Bayfield roughly 3 to 3.5" over the next 48 hours.

The snow line is a rough estimate near 5,750' on average, falling from about 6,250' to 4,800' as Saturday goes on, so Durango should see mostly rain until Saturday evening, when it turns to snow, while Bayfield, Vallecito and the high country should see snow sooner.

Today's the calm part. govallecito.com has the lake at a high of 51 (range 49-55) and a low of 19 (range 12-21). Saturday the lake's high is 40 (range 38-44) and the low is 19 (range 12-22).

If you're headed up the passes Saturday, on US-550 Coal Bank is forecast 7-13", Molas 3-6" and Red Mountain 5-9" with gusts of 35-50, and the three close as a unit. Wolf Creek on US-160 is forecast 6-11" with gusts of 50-60. Check CDOT before you leave: https://www.cotrip.org/

An Avalanche Watch is also out for the same Vallecito zone through 4:00pm Sunday. For avalanche conditions, go to CAIC directly and I'll leave it at that: https://avalanche.state.co.us/

What's your plan for Saturday, with the warning on for the lake?
```

### Rule gate: review

- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

### Fact checker

- [critical] "Vallecito and the Florida could see anywhere from about 3 to 6" in the next 48 hours, and the models disagree: the Euro has 3.33", GFS 6.17", ICON 3.25" and GEM 2.95"." :: The 3-6" range leaves out the brief's own point value of 6.17" and the GEM's 2.95"; the range does not contain the brief's 48h total. (evidence: next 48h totals: 6.17in snow, 0.88in liquid) -> Vallecito and the Florida could see roughly 3 to 6" in the next 48 hours, with the GFS on the high side at 6.17" and the Euro 3.33", ICON 3.25" and GEM 2.95" lower.
- [critical] "so Durango should see mostly rain until Saturday evening, when it turns to snow, while Bayfield, Vallecito and the high country should see snow sooner." :: The brief lists snow as the precip type for every band including Durango, with the snow line below all bands. It does not support mostly rain for Durango. Its only snow (0.5in) falls 18:00-23:00, but the 06:00-17:00 liquid carries no snow figure, and Bayfield's snow starts in the morning window, so 'sooner' is only partly supported. (evidence: Durango and the Animas Valley (6500 ft): snow [+750 ft vs line]) -> The snow line is a rough, uncalibrated estimate near 5,750' on average, falling from about 6,250' to 4,800' as Saturday goes on. Every band sits above it, so I'd expect snow at Bayfield and Vallecito from Saturday morning and Durango's snow to show up mostly Saturday evening.
- [major] "Durango should see a half inch or less of snow and Bayfield roughly 3 to 3.5" over the next 48 hours." :: A hard ceiling 'or less' is not what the brief gives; its total is a point value of 0.5in. Rounding is fine, but 'or less' is an uncited hedge on a figure the brief states exactly. (evidence: next 48h totals: 0.5in snow, 0.24in liquid) -> Durango should see about a half inch of snow and Bayfield roughly 3 to 3.5" over the next 48 hours.
- [minor] "Gusts of 20-35 are in the forecast for Vallecito Saturday, stronger up high." :: The brief's Vallecito band gusts are 20-30 (morning), 25-35 (afternoon) and 20-30 (evening); 20-35 spans them correctly, so this is acceptable. (evidence: 2027-01-02T12:00 -> 2027-01-02T17:00: snow 1.6in, liquid 0.23in, gusts 25-35mph, pop 93%)

### Editor

- [minor] "The NWS Grand Junction office has a Winter Storm Warning out for Vallecito and up (COZ019), valid through 8:00am Sunday, January 3. Snow should start Saturday morning, after a dry overnight, and pick up through Saturday evening." :: (editorial, advisory) Opener leads with the alert on a life-safety day but runs long and has no zone walk in the body; the post is a loose multi-paragraph narrative, not the zones in order with elevations, which the rulebook requires. (evidence: PERSONA)
- [minor] "Vallecito and the Florida could see anywhere from about 3 to 6" in the next 48 hours, and the models disagree: the Euro has 3.33", GFS 6.17", ICON 3.25" and GEM 2.95"." :: (editorial, advisory) This is the recurring model-disagreement construction (name the four models with their totals and note they disagree), matching the recent posts' 'the Euro, GFS, ICON and GEM all show...' and the 12/29 'nothing disagrees here' sentence. It also has no grain-of-salt line with a parenthetical reason. (evidence: PERSONA) -> Put the split in a new shape, e.g. 'The GFS is the wet outlier at 6.17" for the Florida while the Euro, ICON and GEM cluster around 3", and I'd lean toward the lower cluster, though take any single number with a grain of salt (the snow line and the onset timing are still loose).'
- [minor] "Durango should see mostly rain until Saturday evening, when it turns to snow, while Bayfield, Vallecito and the high country should see snow sooner." :: (editorial, advisory) Contradicts the brief's precip-type block, which lists snow for every band including Durango, and the snow line is 5,750' falling to 4,800', below Durango's 6,500', so 'mostly rain' for Durango is not supported. (evidence: Durango and the Animas Valley (6500 ft): snow [+750 ft vs line]) -> The snow line is a rough estimate near 5,750' on average, falling from about 6,250' to 4,800' through Saturday, so all four bands should see snow, with Durango on the marginal side until the evening.
- [minor] "Today's the calm part." :: (editorial, advisory) Pivot construction ('today's the calm part, tomorrow's the storm') is the retired today-vs-tomorrow pivot in different clothes, and it sits mid-post rather than near the end. (evidence: PERSONA) -> Lead the lake paragraph with the numbers instead: 'govallecito.com has the lake at a high of 51 (range 49-55) and a low of 19 (range 12-21) today.'
- [minor] "What's your plan for Saturday, with the warning on for the lake?" :: (editorial, advisory) Closing question is the same kind as recent closers ('Where are you headed on this dry Sunday?', 'What's on the list for this dry, cold Saturday?'), a 'what's your plan/where are you headed' for a named day. (evidence: PERSONA) -> What's the one thing you're getting done at the lake or the house before the snow starts Saturday morning?
- [minor] "If you're headed up the passes Saturday, on US-550 Coal Bank is forecast 7-13", Molas 3-6" and Red Mountain 5-9" with gusts of 35-50, and the three close as a unit." :: (editorial, advisory) Passes are the biggest forecast in the brief and belong near the top on a warning day, yet they sit near the bottom; the sentence also runs long and stacks numbers, against the flatter, more specific life-safety style. (evidence: A pass is getting enough that it belongs near the top.)
- [minor] "For avalanche conditions, go to CAIC directly and I'll leave it at that:" :: Slightly chatty aside on a life-safety post; a flat link to CAIC is enough. (evidence: PERSONA) -> Avalanche conditions are CAIC's to call: https://avalanche.state.co.us/

### Magistrate: REVISE

The draft says Durango should see mostly rain, which the brief's snow-type block and snow line do not support, and the 3-6" range omits the brief's 6.17" total from the body without context. The 'half inch or less' hedge goes beyond the brief's 0.5in figure. The warning and avalanche watch are correctly scoped to COZ019, the avalanche link goes to CAIC without interpretation, and the lake numbers match the brief; the pass forecasts and CDOT link are sound. With these four small edits it is safe to publish.

Required changes:
- "so Durango should see mostly rain until Saturday evening, when it turns to snow, while Bayfield, Vallecito and the high country should see snow sooner." -> "so every band sits above it, and I'd expect snow at Bayfield and Vallecito from Saturday morning, with Durango's snow showing up mostly Saturday evening."
- "Vallecito and the Florida could see anywhere from about 3 to 6" in the next 48 hours, and the models disagree: the Euro has 3.33", GFS 6.17", ICON 3.25" and GEM 2.95"." -> "Vallecito and the Florida could see roughly 3 to 6" in the next 48 hours, and the models disagree: the GFS is the wet outlier at 6.17", while the Euro has 3.33", ICON 3.25" and GEM 2.95". I'd take any single number with a grain of salt (the snow line and onset timing are still loose)."
- "Durango should see a half inch or less of snow and Bayfield roughly 3 to 3.5" over the next 48 hours." -> "Durango should see about a half inch of snow and Bayfield roughly 3 to 3.5" over the next 48 hours."
- "Today's the calm part. govallecito.com has the lake at a high of 51 (range 49-55) and a low of 19 (range 12-21)." -> "govallecito.com has the lake at a high of 51 (range 49-55) and a low of 19 (range 12-21) today."

Dismissed:
- "Put the split in a new shape, e.g. 'The GFS is the wet outlier at 6.17" for the Florida while the Euro, ICON and GEM cluster around 3", and I'd lean toward the lower cluster": the editor's suggested fix leans toward a model, which the brief does not support; I am using a safe version of the wet-outlier phrasing that leans on no model.
- "Passes are the biggest forecast in the brief and belong near the top on a warning day, yet they sit near the bottom": advisory placement and voice issue, and the editorial policy says it never blocks approval; the passes are already clearly covered with a CDOT link.

### Final-round edits applied to the writer's text

The published text below is NOT byte-identical to what the writer composed. These reviewer replacements were substituted literally, with no further model call:

- [major, magistrate] "so Durango should see mostly rain until Saturday evening, when it turns to snow, while Bayfield, Vallecito and the high country should see snow sooner." -> "so every band sits above it, and I'd expect snow at Bayfield and Vallecito from Saturday morning, with Durango's snow showing up mostly Saturday evening."
- [major, magistrate] "Vallecito and the Florida could see anywhere from about 3 to 6" in the next 48 hours, and the models disagree: the Euro has 3.33", GFS 6.17", ICON 3.25" and GEM 2.95"." -> "Vallecito and the Florida could see roughly 3 to 6" in the next 48 hours, and the models disagree: the GFS is the wet outlier at 6.17", while the Euro has 3.33", ICON 3.25" and GEM 2.95". I'd take any single number with a grain of salt (the snow line and onset timing are still loose)."
- [major, magistrate] "Durango should see a half inch or less of snow and Bayfield roughly 3 to 3.5" over the next 48 hours." -> "Durango should see about a half inch of snow and Bayfield roughly 3 to 3.5" over the next 48 hours."

Skipped, the quoted sentence was no longer present:
- [fact checker] "Vallecito and the Florida could see anywhere from about 3 to 6" in the next 48 hours, and the models disagree: the Euro has 3.33", GFS 6.17", ICON 3.25" and GEM 2.95"."
- [fact checker] "so Durango should see mostly rain until Saturday evening, when it turns to snow, while Bayfield, Vallecito and the high country should see snow sooner."

Rule gate on the patched text: review
- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

Required by the magistrate but NOT applied, and the sentence is still in the text:
- "Today's the calm part. govallecito.com has the lake at a high of 51 (range 49-55) and a low of 19 (range 12-21)." -> "govallecito.com has the lake at a high of 51 (range 49-55) and a low of 19 (range 12-21) today." (the replacement is not shaped like the sentence it replaces)

Fact re-check of the patched text:

- [critical] "Vallecito and the Florida could see roughly 3 to 6" in the next 48 hours, and the models disagree: the GFS is the wet outlier at 6.17", while the Euro has 3.33", ICON 3.25" and GEM 2.95"." :: The liquid-equivalent spread (Euro 0.47in to GEM 1.09in) is not given, but more importantly the band's own 48h snow total is 6.17in (the GFS figure); the 3-6" range leaves out the brief's 6.17in and the draft gives no band figure that matches it. (evidence: next 48h totals: 6.17in snow, 0.88in liquid) -> Vallecito and the Florida could see anywhere from about 3 to 6 inches over the next 48 hours, and the models disagree: the Euro has 3.33", ICON 3.25", GEM 2.95", and the GFS is the wet outlier at 6.17".
- [critical] "Gusts of 20-35 are in the forecast for Vallecito Saturday, stronger up high." :: Vallecito 7650 ft Saturday gusts in the brief are 20-30, 25-35 and 20-30; a flat 20-35 is supportable, but 'stronger up high' is unquantified. Minor wording risk only. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: snow 1.71in, liquid 0.24in, gusts 20-30mph, pop 97%)
- [critical] "Snow should start Saturday morning, after a dry overnight, and pick up through Saturday evening." :: For Durango, the brief's Saturday morning window (06:00-11:00) shows 0.0in snow (liquid only), so 'snow from Saturday morning' does not hold for every band; the draft only partly hedges it later. At Vallecito the onset is consistent with the brief. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: 33.8-35.1F, snow 0.0in, liquid 0.11in, gusts 25-35mph, pop 83%)
- [critical] "I'd expect snow at Bayfield and Vallecito from Saturday morning, with Durango's snow showing up mostly Saturday evening." :: Contradicts the brief's own precip-type line for Durango, which lists snow type by band but all bands are above the line; the timing itself matches the brief, but the sentence 'so every band sits above it' is wrong in direction: bands are 750 to 4750 ft ABOVE the line, meaning snow at all of them, which is fine, but the draft's phrasing implies the line is falling through them. Also the snow line is stated at 5,750' 'as Saturday goes on' but the brief says precipitating hours are 08:00 to 23:00  (evidence: Durango and the Animas Valley (6500 ft): snow [+750 ft vs line])
- [major] "Today's the calm part. govallecito.com has the lake at a high of 51 (range 49-55) and a low of 19 (range 12-21)." :: Draft leaves out Durango/Bayfield/Weminuche temperatures, but more importantly 'Today's the calm part' is fine; no factual error, though the Saturday gusts/wind calm is not stated as a risk. Flagging only that Friday wind gusts up to 20 at Durango are omitted; not a factual error. (evidence: Friday 2027-01-01: high 51 (range 49-55), low 19 (range 12-21))
- [major] "valid through 8:00am Sunday, January 3." :: The brief's alert line says 'until January 3 at 8:00AM MST' which matches, but the brief also lists expires 2027-01-01T18:45:00-07:00 for the same product, so the end time is internally conflicting; the draft states only one. (evidence: Winter Storm Warning issued January 1 at 6:31AM MST until January 3 at 8:00AM MST by NWS Grand Junction CO)
- [minor] "An Avalanche Watch is also out for the same Vallecito zone through 4:00pm Sunday." :: The brief says the Avalanche Watch was issued by NWS Denver CO, not the Grand Junction office; the draft does not name the office for it, so no error, but the brief's expiry 2027-01-02T16:00 is SATURDAY 4:00pm, not Sunday. (evidence: onset 2026-12-31T18:05:00-07:00  expires 2027-01-02T16:00:00-07:00) -> An Avalanche Watch is also out for the same Vallecito zone through 4:00pm Saturday.

Fact-checker objections still standing after the patch:
- "I'd expect snow at Bayfield and Vallecito from Saturday morning, with Durango's snow showing up mostly Saturday evening."

