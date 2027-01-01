# Review panel: 2027-01-01 life_safety

Outcome: **NOT APPROVED**, not approved after 3 round(s): The draft is sound on the lake temperatures, the model liquid numbers, the avalanche watch expiry, the pass totals and the CDOT and CAIC handoffs, and it states no road condition. The one real problem is the Winter Storm Warning end time. The brief contradicts itself (January 3 8:00AM versus an expiry of 2027-01-01T11:45), so the post should not assert "until 8:00am Sunday". The editor's restructuring and voice suggestions are advisory and do not block approval.

The gate flags for the life-safety alert and the avalanche mention are acceptable. The warning is correctly scoped to COZ019, and avalanche danger is not interpreted and links to CAIC.

## Round 1

### Draft

```
01/01/27 5:52am: Morning, it's Friday. The NWS office in Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019), running until Sunday 8:00am, with the snow itself expected Saturday morning through the evening. Durango and Bayfield (COZ022) are not under the warning.

Vallecito and the Florida should see a few inches by tomorrow night, and the Euro, GFS, ICON and GEM disagree on the liquid total, so take the amount with a big grain of salt (the models spread over 0.68" of liquid). Bayfield looks like 1-3" and Durango under an inch. The snow line is a rough estimate, around 5,650', falling through Saturday. Wolf Creek should get 6-11" with gusts 50-60, and Coal Bank 8-14" with gusts 45-55, so if you have to cross a pass this weekend, go today.

An Avalanche Watch is also out for the same zone through Saturday 4:00pm. I don't interpret avalanche danger, so read the CAIC forecast before going anywhere near steep terrain.

Today is the easy part. The lake should reach a high of 50 with a low of 20, dry all day. Saturday's high is 41.

Pass status is CDOT's, not mine: https://www.cotrip.org/

What's left on your list to finish before Saturday morning?
```

### Rule gate: review

- draft prints the site's lake high as a bare value ('50', in 'The lake should reach a high of 50 with a low of 20, dry all day.') and never shows the spread behind any lake figure; govallecito.com gives 49-55 for it -- print the range beside the number, as the 12-22 and 12-25 posts did
- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

### Fact checker

- [critical] "running until Sunday 8:00am" :: The brief's warning text says it runs until January 3 at 8:00AM, but January 3, 2027 is a Sunday only if Jan 1 is a Friday, so the weekday is right; the conflict is the brief's own expires field of 2027-01-01T11:45, which makes the end time internally inconsistent and unsafe to state flatly. (evidence: Winter Storm Warning issued December 31 at 10:56PM MST until January 3 at 8:00AM MST by NWS Grand Junction CO) -> The NWS office in Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019), with the product text running until early Sunday morning, so check the NWS page for the exact end time.
- [major] "Durango under an inch." :: Durango is shown as snow for the 48-hour total (0.79in), which is under an inch, but it is stated as a bare point claim with no mention that Durango's snow is marginal and the brief's snow line is uncalibrated; acceptable number, but 'Bayfield looks like 1-3"' contains the brief's 2.4in, so the only real gap is missing hedging on the band. (evidence: next 48h totals: 0.79in snow, 0.4in liquid)
- [critical] "so if you have to cross a pass this weekend, go today." :: Telling people the pass is safe to cross today implies current road conditions; the brief has no CDOT data and says to never state what a road is, and the advice leans on a present-condition claim. (evidence: LIVE ROAD STATUS: YOU HAVE NONE.) -> If you have to cross a pass this weekend, today looks like the better window on the forecast alone, but check CDOT for the actual status.
- [major] "The lake should reach a high of 50 with a low of 20, dry all day." :: The brief gives a high of 50 with a range of 49-55 and a low of 20, so the numbers are fine; the only issue is the 'Saturday's high is 41' line, which omits nothing wrong. No error here beyond a minor hedge on 'dry all day', which the Vallecito band supports (0.0in through 1/1 23:00, pop 0-1%). (evidence: Friday 2027-01-01: high 50 (range 49-55), low 20)
- [minor] "Vallecito and the Florida should see a few inches by tomorrow night" :: The brief gives a 48h total of 3.0in snow, which 'a few inches' contains, but the draft never says the snow is mostly Saturday morning (2.2in in the 06:00-11:00 window). (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: snow 2.2in, liquid 0.32in, gusts 15-25mph, pop 96%) -> Vallecito and the Florida should see about 3 inches by tomorrow night, most of it Saturday morning.

### Editor

- [minor] "The lake should reach a high of 50 with a low of 20, dry all day. Saturday's high is 41." :: (editorial, advisory) Bare lake values with no spread; the site's ranges must be printed beside the numbers (high 50 is 49-55, Saturday's high 41 is 39-45, low 20 is not the range shown for Friday). (evidence: Friday 2027-01-01: high 50 (range 49-55), low 20) -> Today is the easy part. govallecito.com has the lake at a high of 50 (range 49-55) and a low of 20, dry all day. Saturday's high is 41 (range 39-45).
- [minor] "Today is the easy part." :: (editorial, advisory) Reuses the retired 'today is easy, tomorrow's the question' pivot construction; the pivot must be new. (evidence: PERSONA) -> Friday itself stays dry at the lake and in town, and the change arrives overnight into Saturday.
- [minor] "An Avalanche Watch is also out for the same zone through Saturday 4:00pm. I don't interpret avalanche danger, so read the CAIC forecast before going anywhere near steep terrain." :: (editorial, advisory) Avalanche rule: link CAIC and stop. No link is given, and 'read the CAIC forecast before going anywhere near steep terrain' edges toward interpreting. The watch end time is also stated as Saturday 4:00pm while the brief's Avalanche Watch expiry is 2027-01-02T16:00, and the draft never attributes it to a named office or links the product. (evidence: Avalanche Watch issued December 31 at 6:05PM MST by NWS Denver CO) -> There's also an Avalanche Watch out for Vallecito and up from the NWS Denver office. For avalanche conditions, go to the CAIC forecast and nothing here: https://avalanche.state.co.us/
- [minor] "running until Sunday 8:00am, with the snow itself expected Saturday morning through the evening" :: (editorial, advisory) Alert window written as the raw product reads without resolving it relative to the post date; the brief's alert fields disagree on timing (product text says until January 3 8:00AM, expires field says 2027-01-01T11:45), so the end time should be pointed at the NWS product rather than picked. (evidence: Winter Storm Warning issued December 31 at 10:56PM MST until January 3 at 8:00AM MST by NWS Grand Junction CO) -> The NWS Grand Junction office has a Winter Storm Warning out for Vallecito and up (zone COZ019), with the snow itself expected Saturday morning through the evening. Check the NWS product for the exact end time.
- [minor] "Vallecito and the Florida should see a few inches by tomorrow night, and the Euro, GFS, ICON and GEM disagree on the liquid total, so take the amount with a big grain of salt (the models spread over 0.68" of liquid)." :: (editorial, advisory) The model-disagreement sentence is a bare template and names no model's number; it should say who is high and who is low (Euro 0.41in, GEM 1.09in). Also 'a few inches' gives no range for the 3.0in total the brief holds, and 'take ... with a big grain of salt' is the phrasing recent posts used. (evidence: liquid precipitation (rain plus melted snow): {'Euro': 0.41, 'GFS': 0.44, 'ICON': 0.56, 'GEM': 1.09} inches) -> Vallecito and the Florida (7,650') is the band to watch, with 2-4" in the forecast through tomorrow night. The Euro is at 0.41" of liquid and the GEM is at 1.09", so the GEM is the outlier on the wet side and I'd lean toward the lower three.
- [minor] "Vallecito and the Florida should see a few inches by tomorrow night, and the Euro, GFS, ICON and GEM disagree on the liquid total, so take the amount with a big grain of salt (the models spread over 0.68" of liquid). Bayfield looks like 1-3" and Durango under an inch." :: (editorial, advisory) The zone walk is not done: no Durango, Bayfield, Vallecito and high Weminuche paragraphs in order with elevations, one zone per paragraph. Weminuche is omitted and Bayfield and Durango are squeezed into one sentence with no elevations, and the snow line is given as a single rough figure with no per-band context. (evidence: Durango and the Animas Valley (6500 ft): snow [+850 ft vs line]) -> Walk the zones in order with elevations: Durango and the Animas Valley (6,500'), Bayfield and up the Pine (6,900'), Vallecito and the Florida (7,650'+), the high Weminuche (10,000'+), then the passes.
- [minor] "so if you have to cross a pass this weekend, go today." :: Directive travel advice beyond the forecast, and 'this weekend' runs past the 48-hour window; Sunday is outside the data. (evidence: PERSONA) -> If you have to cross a pass, the forecast says today is the quieter window.
- [minor] "Wolf Creek should get 6-11" with gusts 50-60, and Coal Bank 8-14" with gusts 45-55" :: Pass amounts and gusts are given without saying they are forecast totals or when they fall; timing (Saturday morning through the evening) is missing from this sentence. (evidence: US-160 east, Wolf Creek Pass, 10,857 ft: 6-11" of snow, gusts 50-60.) -> Wolf Creek is forecast at 6-11" with gusts 50-60 and Coal Bank at 8-14" with gusts 45-55, mostly Saturday.

### Magistrate: REVISE

The draft's facts are largely supported, but it needs the lake ranges the gate requires, a fix to the pass sentence that implies current road conditions, and a softer alert end time given the brief's contradictory expires field. The avalanche line needs the CAIC link and attribution, and the model-disagreement sentence should name each model's figure. The editor's zone-walk, Weminuche, opener and 'a few inches' complaints are advisory under the relaxed policy and not blocking.")

Required changes:
- "running until Sunday 8:00am, with the snow itself expected Saturday morning through the evening" -> "with the product text running until early Sunday morning, so check the NWS page for the exact end time, and the snow itself expected Saturday morning through the evening". The brief's expires field (2027-01-01T11:45) contradicts the text's Jan 3 8:00AM end, so don't state the end flatly.
- "so if you have to cross a pass this weekend, go today." -> "if you have to cross a pass, today looks like the better window on the forecast alone, but check CDOT for the actual status." Drops the implied road-condition claim and the Sunday timing, which is outside the 48h data.
- "The lake should reach a high of 50 with a low of 20, dry all day. Saturday's high is 41." -> "The lake should reach a high of 50 (range 49-55) with a low of 20, dry all day. Saturday's high is 41 (range 39-45)." The automated gate requires the range printed beside the lake number.
- "An Avalanche Watch is also out for the same zone through Saturday 4:00pm. I don't interpret avalanche danger, so read the CAIC forecast before going anywhere near steep terrain." -> "An Avalanche Watch from the NWS Denver office is also out for Vallecito and up (COZ019), through Saturday 4:00pm. I don't interpret avalanche danger; the CAIC forecast is the place for that: https://avalanche.state.co.us/"
- "and the Euro, GFS, ICON and GEM disagree on the liquid total, so take the amount with a big grain of salt (the models spread over 0.68\" of liquid)" -> "and the models disagree on the liquid total: the Euro has 0.41\", GFS 0.44\", ICON 0.56\" and GEM 1.09\", a spread of 0.68\", so treat the amount as uncertain". Names each model's figure per the brief's instruction.

Dismissed:
- "Durango under an inch.": Durango's 48h snow total is 0.79in, which 'under an inch' correctly contains, and the snow line is already hedged as a rough estimate in the draft. The missing-hedge complaint does not block.
- "The lake should reach a high of 50 with a low of 20, dry all day.": The fact checker itself concedes the numbers match the brief (high 50, low 20) and the dry claim is supported by the Vallecito band (0.0in, pop 0-1% through Friday). No error; the only real fix is the range the gate requires, which is in the required changes.

## Round 2

### Draft

```
01/01/27 5:52am: Morning, it's Friday. The NWS office in Grand Junction has a Winter Storm Warning out for Vallecito and up (COZ019), with the product text running until early Sunday morning, so check the NWS page for the exact end time, and the snow itself expected Saturday morning through the evening. Durango and Bayfield (COZ022) are not under the warning.

Vallecito and the Florida should see a few inches by tomorrow night, and the models disagree on the liquid total: the Euro has 0.41", GFS 0.44", ICON 0.56" and GEM 1.09", a spread of 0.68", so treat the amount as uncertain. Bayfield looks like 1-3" and Durango under an inch. The snow line is a rough estimate, around 5,650', falling through Saturday. Wolf Creek should get 6-11" with gusts 50-60, and Coal Bank 8-14" with gusts 45-55. If you have to cross a pass, today looks like the better window on the forecast alone, but check CDOT for the actual status.

An Avalanche Watch from the NWS Denver office is also out for Vallecito and up (COZ019), through Saturday 4:00pm. I don't interpret avalanche danger; the CAIC forecast is the place for that: https://avalanche.state.co.us/

Today is the easy part. The lake should reach a high of 50 (range 49-55) with a low of 20, dry all day. Saturday's high is 41 (range 39-45).

Pass status is CDOT's, not mine: https://www.cotrip.org/

What's left on your list to finish before Saturday morning?
```

### Rule gate: review

- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

### Fact checker

- [critical] "with the product text running until early Sunday morning, so check the NWS page for the exact end time" :: The brief's warning text says until January 3 at 8:00AM MST (Sunday), but the draft hedges and pushes the reader off to the NWS page, and the brief's own expires field (2027-01-01T11:45) conflicts; the draft does not state the supported Sunday 8:00am end time. (evidence: Winter Storm Warning issued December 31 at 10:56PM MST until January 3 at 8:00AM MST by NWS Grand Junction CO) -> The Winter Storm Warning for Vallecito and up (COZ019) runs until 8:00am Sunday, with the snow itself expected Saturday morning through the evening.
- [major] "Vallecito and the Florida should see a few inches by tomorrow night" :: The brief gives 3.0in snow for the next 48h at Vallecito, which is stated vaguely here. This is supported, but it is not a hard miss. It is also silent on the morning window, where 2.2in falls between 06:00 and 11:00 Saturday. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: snow 2.2in, liquid 0.32in, gusts 15-25mph, pop 96%) -> Vallecito and the Florida should see around 3 inches by tomorrow night, most of it Saturday morning.
- [major] "Bayfield looks like 1-3" and Durango under an inch." :: Bayfield's 48h total is 2.4in, which fits 1-3", but the draft never names the Saturday morning window for either town, and Durango's 0.79in total is given only as 'under an inch' without the timing that matters. (evidence: next 48h totals: 2.4in snow, 0.35in liquid) -> Bayfield looks like 1-3" and Durango under an inch, most of it Saturday morning.
- [minor] "today looks like the better window on the forecast alone" :: Acceptable as forecast-only, but it steers pass travel toward today, and the brief has no CDOT data; the following hedge to CDOT covers it. (evidence: LIVE ROAD STATUS: YOU HAVE NONE.)

### Editor

- [minor] "The NWS office in Grand Junction has a Winter Storm Warning out for Vallecito and up (COZ019), with the product text running until early Sunday morning, so check the NWS page for the exact end time, and the snow itself expected Saturday morning through the evening." :: (editorial, advisory) One sentence carrying the alert, an end-time hedge and the snow window; too long and tangled for a 6am phone read, and the Saturday-morning-to-evening window is stated flat. (evidence: PERSONA) -> The NWS office in Grand Junction has a Winter Storm Warning out for Vallecito and up (COZ019). Durango and Bayfield (COZ022) are not under it. The alert fields disagree on the end time, so check the NWS product for when it expires. The snow itself looks like Saturday morning into the evening.
- [minor] "Today is the easy part. The lake should reach a high of 50 (range 49-55) with a low of 20, dry all day." :: (editorial, advisory) Reuses the retired 'today is easy, tomorrow is the question' pivot construction, and the dry-today/storm-tomorrow contrast is the same shape as the recent pivot. (evidence: PERSONA) -> Friday itself stays dry at the lake, with a high of 50 (range 49-55) and a low of 20. Saturday's high is 41 (range 39-45).
- [minor] "Vallecito and the Florida should see a few inches by tomorrow night, and the models disagree on the liquid total: the Euro has 0.41", GFS 0.44", ICON 0.56" and GEM 1.09", a spread of 0.68", so treat the amount as uncertain." :: (editorial, advisory) Model-disagreement sentence is the recurring template (four models listed with their totals, then 'treat as uncertain'), and 'so treat the amount as uncertain' is a generic hedge with no reason in parentheses. 'A few inches' is also vague where the brief carries 2.87-3.25in across models. (evidence: PERSONA) -> Vallecito and the Florida are looking at roughly 3" by tomorrow night, and all four models agree on that snowfall (2.87-3.25"). The split is in the liquid: GEM is nearly double the others at 1.09" against 0.41-0.56", which would mean a wetter, heavier snow if it verifies. Take the amount with a big grain of salt (the snow line is a rough estimate and the liquid spread is wide).
- [minor] "If you have to cross a pass, today looks like the better window on the forecast alone, but check CDOT for the actual status." :: (editorial, advisory) Advice on a zone the post reader needs at the top: the storm is the lead and the pass paragraph is buried in a sentence about Wolf Creek and Coal Bank; Molas and Red Mountain are omitted, and the passes are not walked in the required zone order after the lake. Also the 'today' window is asserted from forecast only. (evidence: PERSONA) -> For the passes, Coal Bank looks like 8-14" with gusts 45-55, Molas 4-8" with gusts 35-45, Red Mountain 3-7" with gusts 35-45, and Wolf Creek 6-11" with gusts 50-60. Today should be the quieter window to cross one. Status is CDOT's: https://www.cotrip.org/
- [minor] "Vallecito and the Florida should see a few inches by tomorrow night, and the models disagree on the liquid total" :: (editorial, advisory) Draft skips the required elevation-ordered zone walk with elevations. Durango, Bayfield, Vallecito and the Weminuche are never given as zones with elevations, and the Weminuche is omitted entirely on a warning day. (evidence: PERSONA) -> Walk the zones in order with elevations: Durango and the Animas Valley (6,500') under an inch, Bayfield and up the Pine (6,900') roughly 2", Vallecito and the Florida (7,650'+) roughly 3", the high Weminuche (10,500') roughly 5", each with the snow line note.
- [minor] "Bayfield looks like 1-3" and Durango under an inch." :: Bayfield's brief total is 2.4in and the range is fine, but no hedge or reason is attached to these numbers, and the snow line is mentioned only loosely. (evidence: Bayfield and up the Pine (6900 ft, zone COZ022):
    next 48h totals: 2.4in snow, 0.35in liquid)
- [minor] "An Avalanche Watch from the NWS Denver office is also out for Vallecito and up (COZ019), through Saturday 4:00pm." :: Brief's avalanche expiry is 2027-01-02T16:00, which is Saturday 4pm, so that is fine, but the sentence reads as a heavy add-on after the pass paragraph and breaks the urgency-through-precision flow; better placed right after the warning. (evidence: Avalanche Watch issued December 31 at 6:05PM MST by NWS Denver CO
    onset 2026-12-31T18:05:00-07:00  expires 2027-01-02T16:00:00-07:00)
- [minor] "What's left on your list to finish before Saturday morning?" :: Closing question is a near relative of the recent 'what's the one outdoor job / what's on the list' questions. (evidence: PERSONA) -> Who's got the firewood and the tank topped off before the SW flow arrives Saturday morning?

### Magistrate: REVISE

The Winter Storm Warning's end time is a supported fact (Sunday 8:00am per the warning text), and the draft wrongly hedges it. Snow amounts and timing were vague, and the snow line needed a clearer statement that snow falls in every band. The rest of the draft is factually supported: lake temps match, the avalanche watch is linked to CAIC without interpretation, and the road language is compliant. The gate flags on the alert and avalanche mention are acceptable once the end time is fixed, since avalanche danger is left to CAIC.

Required changes:
- "with the product text running until early Sunday morning, so check the NWS page for the exact end time, and the snow itself expected Saturday morning through the evening" -> "with the alert running until 8:00am Sunday, and the snow itself expected Saturday morning through the evening". The brief's warning text says until January 3 at 8:00AM MST; its separate 'expires' field is a data glitch, so state the text's end time plainly.
- "Vallecito and the Florida should see a few inches by tomorrow night" -> "Vallecito and the Florida should see around 3 inches by tomorrow night, most of it Saturday morning". The brief has 3.0in over 48h with 2.2in falling 6am-11am Saturday.
- "Bayfield looks like 1-3" and Durango under an inch." -> "Bayfield looks like 1-3" and Durango under an inch, most of it Saturday morning." The brief's Saturday 6am-11am window holds most of both towns' snow.
- "The snow line is a rough estimate, around 5,650', falling through Saturday." -> "The snow line is a rough estimate, around 5,650', falling through Saturday, so expect snow in every band, valley floor included, during the storm." The brief shows snow in all four bands, and this replaces the bare figure so it reads as a hedged estimate.

Dismissed:
- "Bayfield looks like 1-3" and Durango under an inch.": the no-hedge complaint in the editor's minor issue is not blocking. The 1-3" range contains the brief's 2.4in, and the snow line is already hedged in the next sentence.
- "Today is the easy part. The lake should reach a high of 50 (range 49-55) with a low of 20, dry all day.": opener and pivot reuse is advisory under the relaxed editorial policy. The numbers match the brief exactly.
- "If you have to cross a pass, today looks like the better window on the forecast alone, but check CDOT for the actual status.": this is forecast-only phrasing, hedged and sent to CDOT, so it does not breach the road rule. Omitting Molas and Red Mountain and the zone walk is a style matter and advisory.

## Round 3

### Draft

```
01/01/27 5:52am: Morning, it's Friday. The NWS office in Grand Junction has a Winter Storm Warning out for Vallecito and up (COZ019), with the alert running until 8:00am Sunday, and the snow itself expected Saturday morning through the evening. Durango and Bayfield (COZ022) are not under the warning.

Vallecito and the Florida should see around 3 inches by tomorrow night, most of it Saturday morning, and the models disagree on the liquid total: the Euro has 0.41", GFS 0.44", ICON 0.56" and GEM 1.09", a spread of 0.68", so treat the amount as uncertain. Bayfield looks like 1-3" and Durango under an inch, most of it Saturday morning. The snow line is a rough estimate, around 5,650', falling through Saturday, so expect snow in every band, valley floor included, during the storm. Wolf Creek should get 6-11" with gusts 50-60, and Coal Bank 8-14" with gusts 45-55. If you have to cross a pass, today looks like the better window on the forecast alone, but check CDOT for the actual status.

An Avalanche Watch from the NWS Denver office is also out for Vallecito and up (COZ019), through Saturday 4:00pm. I don't interpret avalanche danger; the CAIC forecast is the place for that: https://avalanche.state.co.us/

Today is the easy part. The lake should reach a high of 50 (range 49-55) with a low of 20, dry all day. Saturday's high is 41 (range 39-45).

Pass status is CDOT's, not mine: https://www.cotrip.org/

What's left on your list to finish before Saturday morning?
```

### Rule gate: review

- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

### Fact checker

- [critical] "with the alert running until 8:00am Sunday" :: The brief's alert text says until January 3 at 8:00AM MST, but the structured expiry is 2027-01-01T11:45, which is contradictory; the draft also never gives the onset (Saturday 5am), so the reader gets only a partial and possibly wrong window. (evidence: Winter Storm Warning issued December 31 at 10:56PM MST until January 3 at 8:00AM MST by NWS Grand Junction CO)
- [major] "Vallecito and the Florida should see around 3 inches by tomorrow night, most of it Saturday morning" :: Brief supports 3.0in over 48h, and 2.2in of it falls 06:00-11:00 Saturday, so this is mostly fine; but the phrase does not state the precipitation is entirely on Saturday, which is minor. The bigger gap is that the passes' totals dwarf it. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: snow 2.2in, liquid 0.32in, gusts 15-25mph, pop 96%)
- [minor] "Bayfield looks like 1-3" and Durango under an inch, most of it Saturday morning." :: Bayfield's 2.4in falls mostly 06:00-11:00 Saturday (2.01in), fine; Durango's 0.79in is 0.5in in the morning and 0.29in in the evening. 'Most of it Saturday morning' holds, so this is acceptable. No real error. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: 31.6-35.3F, snow 0.5in, liquid 0.27in, gusts 20-30mph, pop 80%)
- [critical] "so expect snow in every band, valley floor included, during the storm." :: The brief's snow line is 5,650 ft falling to 3,600 ft and it calls the figure an uncalibrated heuristic; Durango's own temps sit 31-37F, so 'snow in every band' is supported by the brief's PRECIP TYPE, but the draft states it as flat fact without hedging the uncalibrated line beyond 'rough estimate'. This is acceptable; no contradiction found. (evidence: Durango and the Animas Valley (6500 ft): snow [+850 ft vs line])
- [major] "If you have to cross a pass, today looks like the better window on the forecast alone, but check CDOT for the actual status." :: Brief has no road data; the advice is forecast-based and hedged, but pass timing today is not given a window and no pass forecast for today is in the pass block (only storm totals). (evidence: THE PASSES, FORECAST ONLY, under the road rule above.)
- [critical] "An Avalanche Watch from the NWS Denver office is also out for Vallecito and up (COZ019), through Saturday 4:00pm." :: Brief gives the watch expiry as 2027-01-02T16:00, which is Saturday 4:00pm, so this is correct. No issue. (evidence: onset 2026-12-31T18:05:00-07:00  expires 2027-01-02T16:00:00-07:00)
- [major] "The lake should reach a high of 50 (range 49-55) with a low of 20, dry all day." :: Quote matches the govallecito figures; however the draft omits that a Vallecito low of 20 is for Friday and nothing is wrong. No issue found. (evidence: Friday 2027-01-01: high 50 (range 49-55), low 20)

### Editor

- [minor] "The NWS office in Grand Junction has a Winter Storm Warning out for Vallecito and up (COZ019), with the alert running until 8:00am Sunday, and the snow itself expected Saturday morning through the evening." :: (editorial, advisory) Life-safety post buries the lede in a long first sentence, and the alert end is stated as a bare clock time against the brief's own conflicting fields, when the rulebook says to point at the NWS product for the end time. (evidence: Winter Storm Warning issued December 31 at 10:56PM MST until January 3 at 8:00AM MST by NWS Grand Junction CO
    onset 2027-01-02T05:00:00-07:00  expires 2027-01-01T11:45:00-07:00) -> Winter Storm Warning for Vallecito and up (COZ019) from the NWS Grand Junction office, with snow expected Saturday morning through Saturday evening. Durango and Bayfield (COZ022) are not under it. The NWS product has the end time.
- [minor] "Vallecito and the Florida should see around 3 inches by tomorrow night, most of it Saturday morning, and the models disagree on the liquid total: the Euro has 0.41", GFS 0.44", ICON 0.56" and GEM 1.09", a spread of 0.68", so treat the amount as uncertain." :: (editorial, advisory) Rulebook wants ranges, not a point value for amounts, and every number needs a grain-of-salt line with the reason in parentheses. This has neither a range nor the parenthetical. Also the prior post's 'Euro, GFS, ICON and GEM all show...' construction is being reused as a four-model listing sentence. (evidence: PERSONA) -> Vallecito and the Florida should pick up 2-4" of snow through tomorrow, most of it Saturday morning. The GEM is the wet outlier at 1.09" of liquid while the Euro, GFS and ICON sit at 0.41-0.56", so take the top end with a big grain of salt (one model is nearly double the others on liquid).
- [minor] "Bayfield looks like 1-3" and Durango under an inch, most of it Saturday morning." :: (editorial, advisory) Bayfield and Durango are crammed into one sentence inside the Vallecito paragraph, violating one zone per paragraph and the zone walk with elevations. Durango and the Animas Valley, Bayfield and up the Pine, and the Weminuche are never given their own elevation-labeled paragraph. (evidence: PERSONA) -> Give each zone its own short paragraph in order: Durango and the Animas Valley (6,500'), Bayfield and up the Pine (6,900'), Vallecito and the Florida (7,650'+), the high Weminuche (10,000'+), then the passes, each with its own snow line and amounts from the brief.
- [minor] "The snow line is a rough estimate, around 5,650', falling through Saturday, so expect snow in every band, valley floor included, during the storm." :: (editorial, advisory) The snow line is quoted as a single point value with no grain-of-salt parenthetical. 'Valley floor included' is also loose: the brief shows Durango (6,500') as snow but the snow line is falling from 6,000 to 3,600, so the claim is fine for the bands but the line itself needs the reason for the hedge. (evidence: representative 5650 ft, falling (6000 -> 3600 ft)) -> The snow line is a rough estimate, somewhere near 5,500-6,000' and falling through Saturday, so I'd expect snow in every band during the storm. Take that with a grain of salt (the line is the whole ballgame and it's still a loose estimate).
- [minor] "Today is the easy part. The lake should reach a high of 50 (range 49-55) with a low of 20, dry all day." :: (editorial, advisory) Echoes the retired pivot construction ('Today's dry and straightforward. Tomorrow's the question') that the rulebook names as used up. Also places the lake's own numbers as an afterthought at the bottom of a life-safety post. (evidence: PERSONA) -> Today is dry across every band, with govallecito.com showing a high of 50 (range 49-55) at the lake and a low of 20. Saturday's high is 41 (range 39-45) as the storm arrives.
- [minor] "If you have to cross a pass, today looks like the better window on the forecast alone, but check CDOT for the actual status." :: (editorial, advisory) Draws a comparative across days and gives travel advice ('better window') the brief does not support as a stated comparison, and the phrasing 'today looks like' edges toward stating present conditions. The passes have no zone paragraph or elevations, and the pass snow amounts are not given for Molas or Red Mountain. (evidence: US-550 north, Coal Bank, Molas and Red Mountain (they close as a unit): 8-14" of snow, gusts 45-55 up high.) -> For the passes, Coal Bank (10,640') is forecast at 8-14" with gusts 45-55, Molas (10,910') 4-8" with gusts 35-45, Red Mountain (11,018') 3-7" with gusts 35-45, and Wolf Creek (10,857') 6-11" with gusts 50-60. The snow is forecast for Saturday, so today should be the quieter window, but status is CDOT's: https://www.cotrip.org/
- [minor] "Pass status is CDOT's, not mine: https://www.cotrip.org/" :: Duplicates the CDOT pointer already given in the pass paragraph and breaks the rule that the CDOT line follows the pass paragraph directly; here it is stranded after the lake temps. (evidence: PERSONA) -> Drop this line and keep a single CDOT pointer directly under the pass paragraph.
- [minor] "What's left on your list to finish before Saturday morning?" :: Close cousin of the recent closers ('What's the one outdoor job you've been putting off...', 'What's on the list for this dry, cold Saturday?'), the same to-do-list question in new clothes. (evidence: What's the one outdoor job you've been putting off that a mild dry day like this is good for?) -> Anyone planning to move a trip up to beat the storm, or staying put through Saturday?

### Magistrate: REVISE

The draft is sound on the lake temperatures, the model liquid numbers, the avalanche watch expiry, the pass totals and the CDOT and CAIC handoffs, and it states no road condition. The one real problem is the Winter Storm Warning end time. The brief contradicts itself (January 3 8:00AM versus an expiry of 2027-01-01T11:45), so the post should not assert "until 8:00am Sunday". The editor's restructuring and voice suggestions are advisory and do not block approval.

The gate flags for the life-safety alert and the avalanche mention are acceptable. The warning is correctly scoped to COZ019, and avalanche danger is not interpreted and links to CAIC.

Required changes:
- "with the alert running until 8:00am Sunday, and the snow itself expected Saturday morning through the evening" -> "with the snow itself expected Saturday morning through the evening (the NWS product has the exact start and end times)". The brief's alert text and structured expiry contradict each other, so the end time must not be stated as fact.
- "Bayfield looks like 1-3" and Durango under an inch, most of it Saturday morning." -> "Bayfield and up the Pine looks like 1-3" and Durango and the Animas Valley under an inch, most of it Saturday morning." This keeps the bands clearly named, with no new numbers.
- "Vallecito and the Florida should see around 3 inches by tomorrow night" -> "Vallecito and the Florida should see around 3 inches through Saturday". The brief's 48h window runs through Saturday night, and "by tomorrow night" is ambiguous.

Dismissed:
- "with the alert running until 8:00am Sunday": The fact checker called this critical because the structured expiry conflicts. The quoted text does match the brief's alert line, but the brief contradicts itself, so the safe move is the fix above, which drops the asserted end time. This is not a reason to reject.
- "so expect snow in every band, valley floor included, during the storm.": The fact checker's own note says there is no contradiction. The brief's PRECIP TYPE lists snow in every band, and the line is already hedged as a rough estimate.
- "An Avalanche Watch from the NWS Denver office is also out for Vallecito and up (COZ019), through Saturday 4:00pm.": The fact checker's own note says this is correct. The expiry 2027-01-02T16:00 is Saturday 4:00pm.
- "If you have to cross a pass, today looks like the better window on the forecast alone, but check CDOT for the actual status.": This is forecast-based and hedged, and it sends readers to CDOT. The brief shows no snow until Saturday morning, so it is supported and states no road condition.

### Final-round edits applied to the writer's text

The published text below is NOT byte-identical to what the writer composed. These reviewer replacements were substituted literally, with no further model call:

- [major, magistrate] "Bayfield looks like 1-3" and Durango under an inch, most of it Saturday morning." -> ""Bayfield and up the Pine looks like 1-3" and Durango and the Animas Valley under an inch, most of it Saturday morning." This keeps the bands clearly named, with no new numbers."

Rule gate on the patched text: review
- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

Required by the magistrate but NOT applied, and the sentence is still in the text:
- "with the alert running until 8:00am Sunday, and the snow itself expected Saturday morning through the evening" -> ""with the snow itself expected Saturday morning through the evening (the NWS product has the exact start and end times)". The brief's alert text and structured expiry contradict each other, so the end time must not be stated as fact." (the replacement is not shaped like the sentence it replaces)
- "Vallecito and the Florida should see around 3 inches by tomorrow night" -> ""Vallecito and the Florida should see around 3 inches through Saturday". The brief's 48h window runs through Saturday night, and "by tomorrow night" is ambiguous." (the replacement is not shaped like the sentence it replaces)

Fact re-check of the patched text:

- [critical] "with the alert running until 8:00am Sunday" :: The brief's alert line says until January 3 at 8:00AM MST, but the structured expiry field reads 2027-01-01T11:45, so the brief is internally inconsistent; the draft asserts one end time without hedging. (evidence: Winter Storm Warning issued December 31 at 10:56PM MST until January 3 at 8:00AM MST by NWS Grand Junction CO) -> The Winter Storm Warning for Vallecito and up (COZ019) is listed as running until 8:00am Sunday, so check the NWS for the latest end time.
- [major] "Bayfield and up the Pine looks like 1-3" and Durango and the Animas Valley under an inch, most of it Saturday morning." This keeps the bands clearly named, with no new numbers." :: Leaked drafting/meta commentary and stray quote marks are left in the post, and the Bayfield range of 1-3" is a loose rounding of 2.4in. (evidence: next 48h totals: 2.4in snow, 0.35in liquid) -> Bayfield and up the Pine looks like 2-3" and Durango and the Animas Valley under an inch, most of it Saturday morning.
- [critical] "so expect snow in every band, valley floor included, during the storm." :: The snow line is an uncalibrated heuristic and must be hedged; the draft also says 'falling through Saturday' and promises snow to the valley floor flatly, while Durango's forecast is marginal (31-37F, liquid mostly in the morning). (evidence: SNOW LINE (derived, UNCALIBRATED HEURISTIC, hedge it):) -> That snow line is an uncalibrated estimate, so hedge it: snow looks likely in every band, Durango and the Animas Valley included, with the valley floor the marginal spot.
- [critical] "If you have to cross a pass, today looks like the better window on the forecast alone, but check CDOT for the actual status." :: Gives travel-window advice about passes; the brief carries no road data and today's pass forecast is not in the brief, though the timing (dry today, snow Saturday) is supported. Acceptable only if framed purely as forecast; as written it edges toward a road recommendation. (evidence: 2027-01-01T06:00 -> 2027-01-01T11:00: snow 0.0in, liquid 0.0in, gusts 0-10mph, pop 0%) -> The forecast is dry today and the snow arrives Saturday morning, so if you have to cross a pass, today is the quieter weather window. Status is CDOT's: https://www.cotrip.org/
- [major] "Vallecito and the Florida should see around 3 inches by tomorrow night, most of it Saturday morning" :: The brief's 48h total is 3.0in, and 2.2in falls 06:00-11:00 Saturday, so this is supported; but 'by tomorrow night' is fine. No issue with the number. The real problem is that the lake snow total and model liquid spread are stated without the models' snowfall range (2.87-3.25in). (evidence: snowfall: {'Euro': 2.87, 'GFS': 3.0, 'ICON': 3.25, 'GEM': 2.95} inches)
- [major] "Today is the easy part. The lake should reach a high of 50 (range 49-55) with a low of 20, dry all day." :: Supported by the lake block, but the post never gives Durango or Bayfield temperatures or the Saturday low; minor omission. More importantly 'dry all day' is slightly overstated (pop 1-2% in the evening). (evidence: 2027-01-01T18:00 -> 2027-01-01T23:00: snow 0.0in, liquid 0.0in, gusts 5-15mph, pop 1%) -> The lake should reach a high of 50 (range 49-55) with a low of 20, and it looks dry through the day.

Fact-checker objections still standing after the patch:
- "Vallecito and the Florida should see around 3 inches by tomorrow night, most of it Saturday morning"
- "The lake should reach a high of 50 (range 49-55) with a low of 20, dry all day."
- "Bayfield and up the Pine looks like 1-3" and Durango and the Animas Valley under an inch, most of it Saturday morning." This keeps the bands clearly named, with no new numbers."

