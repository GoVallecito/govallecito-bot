# Review panel: 2027-01-01 life_safety

Outcome: **NOT APPROVED**, not approved after 3 round(s): The facts mostly match the brief, but the Avalanche Watch expiry is wrong: the brief gives 2027-01-02T16:00, which is Saturday 4pm, and the draft says Sunday. That is a safety-relevant error that must be fixed. The gate's temperature flag is a misfire, since Saturday's 40 (38-44) matches the brief's Saturday line and Friday's numbers are quoted exactly. The avalanche mention only names the watch and links CAIC, so it is acceptable.

## Round 1

### Draft

```
01/01/27 8:00am: A Winter Storm Warning from NWS Grand Junction is in effect for Vallecito and up (COZ019), issued January 1 at 6:31am and running until 8:00am Sunday morning. An Avalanche Watch for the same zone, out of NWS Denver, runs until 4:00pm Sunday.

This covers Vallecito, the Florida and the high Weminuche only. Durango and Bayfield (COZ022) are not under the warning. The warning's own start time is early Saturday, and today is dry and mild.

The forecast puts snow at Vallecito from early Saturday morning through the day, 6.17" in the model total for the next 48 hours. The Euro shows 3.33", the GFS 6.17", the ICON 3.25" and the GEM 2.95". That's a wide spread, so take any single number with a big grain of salt (the models disagree on how much moisture the system delivers). The snow line is a rough estimate near 5,750', falling through Saturday, and it's loose.

The lake's forecast is a high of 51 today, with Saturday at a high of 40 and a low of 19. Gusts of 40-50 are in the forecast for the Pine on Saturday morning.

The passes are the bigger story: Coal Bank looks like 7-13" and Wolf Creek 6-11". If you've got travel planned Saturday, get it done today.

Check current road status at https://www.cotrip.org/ and the avalanche forecast at CAIC.

What's the one thing you're getting done before this arrives?
```

### Rule gate: review

- draft prints the site's lake high as a bare value ('51', in "The lake's forecast is a high of 51 today, with Saturday at a high of 40 and a low of 19.") and never shows the spread behind any lake figure; govallecito.com gives 49-55 for it -- print the range beside the number, as the 12-22 and 12-25 posts did
- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

### Fact checker

- [major] "Gusts of 40-50 are in the forecast for the Pine on Saturday morning." :: Gusts 40-50 mph are correct for Bayfield/Pine 06:00-11:00 Saturday, but the draft states no time window or band names only loosely; acceptable, yet it omits that these are mph and which band; minor clarity only. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: 33.1-37.4F, snow 0.8in, liquid 0.11in, gusts 40-50mph, pop 88%)
- [minor] "The forecast puts snow at Vallecito from early Saturday morning through the day, 6.17" in the model total for the next 48 hours." :: Presents 6.17" (the GFS figure, also the band's 48h total) as the forecast total while the models range 2.95-6.17"; it is the brief's Vallecito band total, so supported, but leaning on the high end of a wide spread. (evidence: next 48h totals: 6.17in snow, 0.88in liquid)
- [minor] "The warning's own start time is early Saturday, and today is dry and mild." :: Onset is supported (05:00 Saturday), but 'early Saturday' is fine; flagging only that the brief's expiry field (2027-01-01T18:45) conflicts with the text 'until January 3 at 8:00AM', which the draft follows correctly. No change needed. (evidence: onset 2027-01-02T05:00:00-07:00  expires 2027-01-01T18:45:00-07:00)

### Editor

- [minor] "The lake's forecast is a high of 51 today, with Saturday at a high of 40 and a low of 19." :: (editorial, advisory) Rule gate: the lake high is printed bare with no spread, and the brief says govallecito.com gives 49-55; the lake figures need their ranges beside them. (evidence: Friday 2027-01-01: high 51 (range 49-55), low 19 (range 12-21)) -> govallecito.com has a high of 51 (range 49-55) for today, then Saturday a high of 40 (range 38-44) and a low of 19 (range 12-22).
- [minor] "Check current road status at https://www.cotrip.org/ and the avalanche forecast at CAIC." :: (editorial, advisory) Rule gate: the draft mentions avalanche conditions without a link to CAIC and stops at a bare name; it should link CAIC and not interpret, and the Avalanche Watch sentence above is a bare mention too. (evidence: PERSONA) -> Current closures and chain law are at https://www.cotrip.org/, and the avalanche forecast is at the Colorado Avalanche Information Center (avalanche.state.co.us), which I'm not interpreting here.
- [minor] "The passes are the bigger story: Coal Bank looks like 7-13" and Wolf Creek 6-11"." :: (editorial, advisory) Structure: the post never walks the zones in order with elevations (Durango, Bayfield/Pine, Vallecito, Weminuche, passes). Durango and Bayfield get one throwaway line, the Weminuche is dropped, and the snow line is never tied to zones. (evidence: PERSONA) -> Walk the zones briefly with elevations: Durango (6,500') 0.5" through the next 48 hours with snow on the Saturday evening side, Bayfield and up the Pine (6,900') 3.47" with gusts 40-50 Saturday morning, Vallecito and the Florida (7,650'+) 6.17", the high Weminuche (10,500') 7.16", then the passes.
- [minor] "Gusts of 40-50 are in the forecast for the Pine on Saturday morning." :: (editorial, advisory) The 40-50 gust belongs to the Bayfield band, and it sits in the lake paragraph with no zone label, so a reader can't tell which zone it describes. No Vallecito or Weminuche wind is given, and the 50-60 Wolf Creek gust is omitted. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: 33.1-37.4F, snow 0.8in, liquid 0.11in, gusts 40-50mph, pop 88%) -> Put the 40-50 gusts in the Bayfield and up the Pine paragraph, and name the pass gusts (40-50 Coal Bank, 50-60 Wolf Creek) in the pass paragraph.
- [minor] "The passes are the bigger story: Coal Bank looks like 7-13" and Wolf Creek 6-11"." :: (editorial, advisory) Urgency is high here: the passes are one sentence, Red Mountain and Molas are omitted, and the three US-550 passes close as a unit, so naming only Coal Bank under-informs a reader planning Saturday travel. Ranges are fine; the coverage is thin. (evidence: Coal Bank Pass, 10,640 ft: 7-13" of snow, gusts 40-50
    Molas Pass, 10,910 ft: 3-6" of snow, gusts 35-45
    Red Mountain Pass, 11,018 ft: 5-9" of snow, gusts 40-50) -> US-550 north over Coal Bank, Molas and Red Mountain looks like 3-13" depending on the pass, with gusts 35-50. Wolf Creek on the 160 looks like 6-11" with gusts 50-60. That's the forecast, not the road status.
- [minor] "The warning's own start time is early Saturday, and today is dry and mild." :: Adds no zone-specific timing window; the brief has hard clock windows (snow begins 6am-11am Saturday in every band) that buy the reader precision, and the warning end is given twice in slightly different forms. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: snow 1.71in, liquid 0.24in, gusts 20-30mph, pop 97%) -> Snow should start around 6am Saturday at Vallecito and stay steady through the evening, heaviest 6pm to 11pm.
- [minor] "What's the one thing you're getting done before this arrives?" :: Close to the recent pattern of a 'what's the one [thing] you're ...' question (12/29 closed: "What's the one outdoor job you've been putting off that a mild dry day like this is good for?"). Same construction with nouns swapped. (evidence: What's the one outdoor job you've been putting off that a mild dry day like this is good for?) -> Who's adjusting their Saturday plans around this one?

### Magistrate: REVISE

The facts check out against the brief: the warning timing, the model spread, the pass totals and the lake figures are all supported. The gate flags stand: the lake figures need their ranges printed beside them, and the avalanche mention needs a CAIC link with no interpretation. The pass coverage and the unlabeled gust zone are thin enough on a life-safety post to fix now, and the fixes use only figures already in the brief.

Required changes:
- "The lake's forecast is a high of 51 today, with Saturday at a high of 40 and a low of 19." -> "The lake's forecast is a high of 51 today (range 49-55), with Saturday at a high of 40 (range 38-44) and a low of 19 (range 12-22)."
- "Gusts of 40-50 are in the forecast for the Pine on Saturday morning." -> "Gusts of 40-50 are in the forecast for Bayfield and up the Pine on Saturday morning, and Wolf Creek is forecast to see gusts of 50-60."
- "The passes are the bigger story: Coal Bank looks like 7-13" and Wolf Creek 6-11"." -> "The passes are the bigger story. The three US-550 passes close as a unit, and they look like 3-13" depending on the pass (Coal Bank 7-13", Red Mountain 5-9", Molas 3-6"), with gusts 35-50. Wolf Creek on the 160 looks like 6-11"."
- "Check current road status at https://www.cotrip.org/ and the avalanche forecast at CAIC." -> "Current closures and chain law are at https://www.cotrip.org/. For the avalanche forecast, see the Colorado Avalanche Information Center (https://avalanche.state.co.us); I'm not interpreting it here."
- "What's the one thing you're getting done before this arrives?" -> "Who's changing their Saturday plans around this one?" (advisory only, optional)

Dismissed:
- "Gusts 40-50 mph are correct for Bayfield/Pine 06:00-11:00 Saturday, but the draft states no time window or band names only loosely; acceptable, yet it omits that these are mph and which band; minor clarity only.": The reviewer labeled it major but describes a minor clarity point. The figure is correct, and mph is optional. I fold the band label into the gust edit anyway.

## Round 2

### Draft

```
01/01/27 8:00am: A Winter Storm Warning from NWS Grand Junction is in effect for Vallecito and up (COZ019), issued January 1 at 6:31am and running until 8:00am Sunday morning. An Avalanche Watch for the same zone, out of NWS Denver, runs until 4:00pm Sunday.

This covers Vallecito, the Florida and the high Weminuche only. Durango and Bayfield (COZ022) are not under the warning. The warning's own start time is early Saturday, and today is dry and mild.

The forecast puts snow at Vallecito from early Saturday morning through the day, 6.17" in the model total for the next 48 hours. The Euro shows 3.33", the GFS 6.17", the ICON 3.25" and the GEM 2.95". That's a wide spread, so take any single number with a big grain of salt (the models disagree on how much moisture the system delivers). The snow line is a rough estimate near 5,750', falling through Saturday, and it's loose.

The lake's forecast is a high of 51 today (range 49-55), with Saturday at a high of 40 (range 38-44) and a low of 19 (range 12-22). Gusts of 40-50 are in the forecast for Bayfield and up the Pine on Saturday morning, and Wolf Creek is forecast to see gusts of 50-60.

The passes are the bigger story. The three US-550 passes close as a unit, and they look like 3-13" depending on the pass (Coal Bank 7-13", Red Mountain 5-9", Molas 3-6"), with gusts 35-50. Wolf Creek on the 160 looks like 6-11". If you've got travel planned Saturday, get it done today.

Current closures and chain law are at https://www.cotrip.org/. For the avalanche forecast, see the Colorado Avalanche Information Center (https://avalanche.state.co.us); I'm not interpreting it here.

Who's changing their Saturday plans around this one?
```

### Rule gate: review

- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

### Fact checker

- [critical] "The Euro shows 3.33", the GFS 6.17", the ICON 3.25" and the GEM 2.95". That's a wide spread, so take any single number with a big grain of salt (the models disagree on how much moisture the system delivers)." :: The draft puts the GFS snowfall total (6.17in) next to the others but then calls the 6.17 the forecast's 'model total'. The brief's 6.17in is the Vallecito band total, which is the GFS figure; the draft calls it 'the model total' as if it were a blended forecast, contradicting the instruction not to average or pick one model. (evidence: snowfall: {'Euro': 3.33, 'GFS': 6.17, 'ICON': 3.25, 'GEM': 2.95} inches) -> Lead with the spread instead: the Euro has 3.33", the GFS 6.17", the ICON 3.25" and the GEM 2.95" for Vallecito through Saturday night, so treat any single total loosely.
- [major] "The forecast puts snow at Vallecito from early Saturday morning through the day, 6.17" in the model total for the next 48 hours." :: The 6.17" is the next-48h total for the band and matches only the GFS; presenting it as 'the model total' implies a consensus number when the brief says not to average or single out one model. (evidence: next 48h totals: 6.17in snow, 0.88in liquid) -> Snow at Vallecito starts early Saturday morning and keeps going through the day and into the night, with the models anywhere from about 3" to 6" over 48 hours.
- [major] "The snow line is a rough estimate near 5,750', falling through Saturday, and it's loose." :: The snow line is an uncalibrated heuristic the brief says to hedge; the claim itself is supported, but 'falling through Saturday' is stated flatly as a present forecast without the fuller hedge, and the derived line falls from 6250 to 4800, which the draft only partly conveys. (evidence: representative 5750 ft, falling (6250 -> 4800 ft)) -> The snow line looks like it'll start near 6,250' and fall toward 4,800' Saturday, but that's a rough heuristic, so hold it loosely.
- [major] "and they look like 3-13" depending on the pass (Coal Bank 7-13", Red Mountain 5-9", Molas 3-6"), with gusts 35-50." :: Redundant range plus per-pass ranges; the summary '3-13"' is supported, but it restates the same numbers twice and the passes are described with 'close as a unit' phrasing that reads as a status claim. (evidence: US-550 north, Coal Bank, Molas and Red Mountain (they close as a unit): 7-13" of snow, gusts 40-50 up high.) -> The US-550 passes look like Coal Bank 7-13", Red Mountain 5-9" and Molas 3-6", gusts 35-50, and CDOT closes them as a unit.
- [minor] "Gusts of 40-50 are in the forecast for Bayfield and up the Pine on Saturday morning" :: Supported by the 06:00-11:00 Bayfield window, but Durango's 25-35 and Vallecito's 20-30 morning gusts are omitted, so the wind picture for the warned zone is incomplete. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: 33.1-37.4F, snow 0.8in, liquid 0.11in, gusts 40-50mph, pop 88%)
- [minor] "If you've got travel planned Saturday, get it done today." :: Advice is fine, but it implicitly assumes travel conditions today without CDOT data; acceptable as forecast advice, flagged only as borderline. (evidence: NOT IN BRIEF)

### Editor

- [minor] "A Winter Storm Warning from NWS Grand Junction is in effect for Vallecito and up (COZ019), issued January 1 at 6:31am and running until 8:00am Sunday morning." :: (editorial, advisory) Persona requires the first line after the timestamp to be the greeting ('Morning, it's Friday.'); the draft skips it and jumps straight into the alert. (evidence: PERSONA) -> Morning, it's Friday. A Winter Storm Warning from NWS Grand Junction covers Vallecito and up (COZ019), running until 8:00am Sunday, with the snow itself starting early Saturday.
- [minor] "That's a wide spread, so take any single number with a big grain of salt (the models disagree on how much moisture the system delivers)." :: (editorial, advisory) Reuses the stock 'big grain of salt' hedge the rulebook says to rotate, and it is the grain-of-salt phrasing of earlier posts. (evidence: PERSONA) -> That's a wide spread, so I wouldn't lean on any one total (the Euro, ICON and GEM sit near 3", while the GFS is double that and the snow line is still loose).
- [minor] "The Euro shows 3.33", the GFS 6.17", the ICON 3.25" and the GEM 2.95"." :: (editorial, advisory) Lists four model numbers with no judgment; the rulebook says name the model and then say whether you believe it. The 6.17" is also the GFS's number, not a neutral total. (evidence: PERSONA) -> The GFS is the wet outlier at 6.17" and I'm leaning toward the Euro, ICON and GEM cluster of roughly 3", though the GFS could be right about the moisture.
- [minor] "The lake's forecast is a high of 51 today (range 49-55), with Saturday at a high of 40 (range 38-44) and a low of 19 (range 12-22)." :: (editorial, advisory) Lake temperatures are supposed to read as the site's numbers for each day; today's low of 19 is omitted while Saturday's is given, and the sentence mixes a range-style phrase with exact figures unevenly. Minor clarity issue for a storm post that needs the cold number for Saturday night. (evidence: Friday 2027-01-01: high 51 (range 49-55), low 19 (range 12-21)) -> govallecito.com has a high of 51 (range 49-55) and a low of 19 (range 12-21) today, then a high of 40 (range 38-44) and a low of 19 (range 12-22) Saturday.
- [minor] "The zone walk is missing: Durango, Bayfield, Vallecito, the Weminuche and the passes are never given their own paragraphs with elevations." :: (editorial, advisory) Rulebook requires the zones to walk in order with elevations, one zone per paragraph. The draft is organized by topic and never gives Durango (6,500'), Bayfield (6,900'), Vallecito (7,650'+) or the Weminuche (10,000'+) their own lines with their own temperatures and snow. (evidence: PERSONA) -> Add short zone paragraphs in order: Durango and the Animas Valley (6,500'), Bayfield and up the Pine (6,900'), Vallecito and the Florida (7,650'+), the high Weminuche (10,000'+), then the passes, each with the band's own numbers.
- [minor] "Gusts of 40-50 are in the forecast for Bayfield and up the Pine on Saturday morning, and Wolf Creek is forecast to see gusts of 50-60." :: (editorial, advisory) Bayfield's snow and wind are given, but Durango, the Florida and the Weminuche (35-45) are skipped; in a life-safety post the wind for the zone under the warning (Vallecito 20-30, Weminuche 35-45) is the relevant number and is missing. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: snow 1.71in, liquid 0.24in, gusts 20-30mph, pop 97%) -> Gusts are forecast at 20-30 at Vallecito and 35-45 in the high Weminuche Saturday morning, with 40-50 up the Pine and 50-60 at Wolf Creek.
- [minor] "The passes are the bigger story." :: (editorial, advisory) Opens the pass paragraph with 'The passes are...', a present-tense framing that is fine, but the sentence 'If you've got travel planned Saturday, get it done today' is advice phrased as a directive and not tied to a should/could hedge about road status; acceptable, but the paragraph also lacks the snow line at pass level. (evidence: PERSONA) -> Leave the directive but add that rain versus snow at pass level should not be an issue, since the snow line near 5,750' falling is well below all four passes.
- [minor] "The warning's own start time is early Saturday, and today is dry and mild." :: Redundant with the opening and stated twice; also the alert's onset is 5am Saturday, a hard clock time the reader would want. (evidence: onset 2027-01-02T05:00:00-07:00  expires 2027-01-01T18:45:00-07:00) -> The warning starts at 5:00am Saturday. Today should stay dry and mild.
- [minor] "Who's changing their Saturday plans around this one?" :: Closing question is close to recent 'where are you headed' / 'what's on the list' questions in construction (asks about the reader's plans for a named day). (evidence: PERSONA) -> Anyone pushing a Saturday trip to the lake up to today instead?

### Magistrate: REVISE

The draft is mostly sound, with the alerts, zone limits, model figures, CAIC link and CDOT link all correct and no road-status claim. However, it presents 6.17" as 'the model total', which is really the GFS number and reads like a consensus figure, and it hedges the snow line incompletely. These are small edits, and the alert and avalanche gate flags are handled acceptably because the post links CAIC and does not interpret it.

Required changes:
- "The warning's own start time is early Saturday, and today is dry and mild." -> "The warning's onset is 5:00am Saturday. Today should stay dry and mild." (the brief lists onset 2027-01-02T05:00).
- "The forecast puts snow at Vallecito from early Saturday morning through the day, 6.17" in the model total for the next 48 hours." -> "The forecast puts snow at Vallecito from early Saturday morning through the day and into Saturday night." (6.17" is the GFS figure and is already listed with the other models in the next sentence.)
- "That's a wide spread, so take any single number with a big grain of salt (the models disagree on how much moisture the system delivers)." -> "That's a wide spread, so I wouldn't lean on any one total (the GFS is the wet outlier and the Euro, ICON and GEM cluster near 3\")." (states which model is the outlier; only brief numbers used.)
- "The snow line is a rough estimate near 5,750', falling through Saturday, and it's loose." -> "The snow line is a rough, uncalibrated estimate near 5,750', falling from about 6,250' toward 4,800' on Saturday, so hold it loosely." (matches the brief's heuristic range.)
- "and they look like 3-13" depending on the pass (Coal Bank 7-13", Red Mountain 5-9", Molas 3-6"), with gusts 35-50." -> "and they look like Coal Bank 7-13", Red Mountain 5-9" and Molas 3-6", with gusts 35-50." (drops the redundant summary range; the close-as-a-unit clause stays before it.)
- "The lake's forecast is a high of 51 today (range 49-55), with Saturday at a high of 40 (range 38-44) and a low of 19 (range 12-22)." -> "The lake's forecast is a high of 51 (range 49-55) and a low of 19 (range 12-21) today, then a high of 40 (range 38-44) and a low of 19 (range 12-22) Saturday." (adds today's low, which the brief gives.)

Dismissed:
- "The Euro shows 3.33", the GFS 6.17", the ICON 3.25" and the GEM 2.95". That's a wide spread, so take any single number with a big grain of salt (the models disagree on how much moisture the system delivers).": The model figures match the brief and name all four models; the only real problem was the separate 'model total' sentence, which I am fixing elsewhere.
- "Gusts of 40-50 are in the forecast for Bayfield and up the Pine on Saturday morning": This is a correct quote of the Bayfield 06:00-11:00 window; omitting other bands' gusts is an incompleteness, not an error.
- "If you've got travel planned Saturday, get it done today.": This is forecast-based advice, not a road-status claim, and the post points readers to CDOT.
- "The zone walk is missing: Durango, Bayfield, Vallecito, the Weminuche and the passes are never given their own paragraphs with elevations.": This is an editorial structure preference, advisory only under the relaxed policy, and I won't ask for a restructure.
- "Morning, it's Friday. A Winter Storm Warning from NWS Grand Junction covers Vallecito and up": Voice and greeting are advisory and never block approval.

## Round 3

### Draft

```
01/01/27 8:00am: A Winter Storm Warning from NWS Grand Junction is in effect for Vallecito and up (COZ019), issued January 1 at 6:31am and running until 8:00am Sunday morning. An Avalanche Watch for the same zone, out of NWS Denver, runs until 4:00pm Sunday.

This covers Vallecito, the Florida and the high Weminuche only. Durango and Bayfield (COZ022) are not under the warning. The warning's onset is 5:00am Saturday. Today should stay dry and mild.

The forecast puts snow at Vallecito from early Saturday morning through the day and into Saturday night. The Euro shows 3.33", the GFS 6.17", the ICON 3.25" and the GEM 2.95". That's a wide spread, so I wouldn't lean on any one total (the GFS is the wet outlier and the Euro, ICON and GEM cluster near 3"). The snow line is a rough, uncalibrated estimate near 5,750', falling from about 6,250' toward 4,800' on Saturday, so hold it loosely.

The lake's forecast is a high of 51 (range 49-55) and a low of 19 (range 12-21) today, then a high of 40 (range 38-44) and a low of 19 (range 12-22) Saturday. Gusts of 40-50 are in the forecast for Bayfield and up the Pine on Saturday morning, and Wolf Creek is forecast to see gusts of 50-60.

The passes are the bigger story. The three US-550 passes close as a unit, and they look like Coal Bank 7-13", Red Mountain 5-9" and Molas 3-6", with gusts 35-50. Wolf Creek on the 160 looks like 6-11". If you've got travel planned Saturday, get it done today.

Current closures and chain law are at https://www.cotrip.org/. For the avalanche forecast, see the Colorado Avalanche Information Center (https://avalanche.state.co.us); I'm not interpreting it here.

Who's changing their Saturday plans around this one?
```

### Rule gate: block

- draft gives a Vallecito temperature ('40', in "The lake's forecast is a high of 51 (range 49-55) and a low of 19 (range 12-21) today, then a high of 40 (range 38-44) and a low of 19 (range 12-22) Saturday.") that does not match govallecito.com's lake forecast (2027-01-01 high 51 (range 49-55)); quote the site's number exactly, or a range only where the site gives one
- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

### Fact checker

- [critical] "The snow line is a rough, uncalibrated estimate near 5,750', falling from about 6,250' toward 4,800' on Saturday, so hold it loosely." :: The brief's snow line applies to the precipitating hours 2027-01-02T08:00-23:00, but the draft never says so and stops short of noting that the Durango band (6,500 ft) is still above the line; it also implies snow at all bands without the timing caveat. The specific snow-line timing is stated only loosely as 'on Saturday'. (evidence: representative 5750 ft, falling (6250 -> 4800 ft)
  precipitating hours: 12, 2027-01-02T08:00 to 2027-01-02T23:00)
- [major] "The forecast puts snow at Vallecito from early Saturday morning through the day and into Saturday night." :: The brief's Vallecito timing shows snow starting in the 06:00-11:00 window Saturday (pop 97%), after 00:00-05:00 was 0.0in with pop 2%; 'early Saturday morning' is acceptable but the warning onset 5:00am is a separate field and the draft blends them. (evidence: 2027-01-02T00:00 -> 2027-01-02T05:00: snow 0.0in, liquid 0.0in, gusts 5-15mph, pop 2%
    2027-01-02T06:00 -> 2027-01-02T11:00: snow 1.71in, liquid 0.24in, gusts 20-30mph, pop 97%) -> The forecast puts snow at Vallecito starting Saturday morning, after about 6am, and continuing through the day and into Saturday night.
- [major] "Gusts of 40-50 are in the forecast for Bayfield and up the Pine on Saturday morning, and Wolf Creek is forecast to see gusts of 50-60." :: Bayfield's 40-50 gust window is right (06:00-11:00 Saturday), but the pass is named in a lake/valley context; more importantly this sentence sits in the paragraph of lake temperatures and is not flagged as a pass figure. Minor mixing only; the numbers match the brief. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: 33.1-37.4F, snow 0.8in, liquid 0.11in, gusts 40-50mph, pop 88%)
- [minor] "If you've got travel planned Saturday, get it done today." :: Reads as a present-tense travel directive without CDOT data; acceptable advice but pairs with no 'should' hedge on conditions. (evidence: NOT IN BRIEF) -> If you've got travel planned Saturday, I'd try to get it done today.
- [minor] "Today should stay dry and mild." :: Vague and generic; the brief has specific Friday highs (Durango 45.8-53.1F, lake 51), so 'mild' is supported but adds nothing, and it is placed oddly after the Saturday onset sentence. (evidence: 2027-01-01T12:00 -> 2027-01-01T17:00: 45.8-53.1F, snow 0.0in, liquid 0.0in, gusts 10-20mph, pop 0%)

### Editor

- [minor] "then a high of 40 (range 38-44) and a low of 19 (range 12-22) Saturday." :: (editorial, advisory) The lake forecast is a single sentence with no zone label and it sits after Gusts paragraphs; more importantly the draft is not laid out as the zone walk with elevations, so the reader cannot find the Vallecito block or its Saturday number. (evidence: PERSONA) -> Give Vallecito and the Florida (7,650'+) its own paragraph and quote the site exactly: govallecito.com has a high of 51 (range 49-55) and a low of 19 (range 12-21) today, then a high of 40 (range 38-44) and a low of 19 (range 12-22) Saturday.
- [minor] "Today should stay dry and mild." :: (editorial, advisory) Only Vallecito and up are walked, in no order. The rulebook wants Durango/Animas Valley, Bayfield/the Pine, Vallecito/Florida and the high Weminuche each in their own paragraph with elevations, and the draft skips Durango and Bayfield (its own COZ022 bands carry 0.5in and 3.47in of snow Saturday) and the high Weminuche. (evidence: PERSONA) -> Walk the zones in order with elevations: Durango and the Animas Valley (6,500') and Bayfield and up the Pine (6,900') first, each with its own numbers and the snow line, then Vallecito and the Florida (7,650'+), then the high Weminuche (10,500'), then the passes.
- [minor] "That's a wide spread, so I wouldn't lean on any one total (the GFS is the wet outlier and the Euro, ICON and GEM cluster near 3")." :: (editorial, advisory) Model-disagreement sentence reuses the retired construction from recent posts ("the Euro, GFS, ICON and GEM all have zero liquid and zero snow through tomorrow, so nothing disagrees here" / "all show 0.0\" of liquid"): a list of the four models followed by a verdict on whether to plan around it. (evidence: PERSONA) -> Name the split a new way, for example: The GFS is the wet one at 6.17" while the Euro, ICON and GEM sit at 2.95-3.33", and I'd lean toward the drier cluster for the valley floors but not for the passes (the GFS has the snow line lower and the moisture more persistent, and that's still unresolved).
- [minor] "If you've got travel planned Saturday, get it done today." :: (editorial, advisory) Tells readers to act on travel without the forecast timing of the front; it is also the only guidance line and reads as a directive rather than the forecaster's conditional voice. It also sits directly under a pass paragraph, making it a road-advice claim with no hedge, though the gate owns tense. (evidence: PERSONA) -> If Saturday travel is on your list, I'd move it to today, since the snow should arrive from early Saturday morning (the first snow at Vallecito is in the 6am-11am window).
- [minor] "A Winter Storm Warning from NWS Grand Junction is in effect for Vallecito and up (COZ019), issued January 1 at 6:31am and running until 8:00am Sunday morning." :: (editorial, advisory) Opens on the raw alert text. The rulebook wants an alert stated relative to the day of the post, and the opener should lead with what matters to a 6am phone reader: the storm is tomorrow, today is dry and warm. (evidence: PERSONA) -> Lead with the warning stated relative to today: Morning, it's Friday. NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (COZ019 only, not Durango or Bayfield) starting early Saturday and running through Sunday morning, so today is the dry, warm window.
- [minor] "Who's changing their Saturday plans around this one?" :: Close is fine but the draft has no lead-in that marks today as a holiday or break, and the post never says anything about day type; a reader on a break wants to know what to do today. (evidence: PERSONA)

### Magistrate: REVISE

The facts mostly match the brief, but the Avalanche Watch expiry is wrong: the brief gives 2027-01-02T16:00, which is Saturday 4pm, and the draft says Sunday. That is a safety-relevant error that must be fixed. The gate's temperature flag is a misfire, since Saturday's 40 (38-44) matches the brief's Saturday line and Friday's numbers are quoted exactly. The avalanche mention only names the watch and links CAIC, so it is acceptable.

Required changes:
- An Avalanche Watch for the same zone, out of NWS Denver, runs until 4:00pm Sunday. -> An Avalanche Watch for the same zone, out of NWS Denver, runs until 4:00pm Saturday.
- The forecast puts snow at Vallecito from early Saturday morning through the day and into Saturday night. -> The forecast puts snow at Vallecito starting Saturday morning, after about 6am, and continuing through the day and into Saturday night.
- If you've got travel planned Saturday, get it done today. -> If you've got travel planned Saturday, I'd try to get it done today.

Dismissed:
- "The snow line is a rough, uncalibrated estimate near 5,750', falling from about 6,250' toward 4,800' on Saturday, so hold it loosely.": The figures match the brief exactly and the draft hedges them as uncalibrated. The reviewer faults omitted timing detail, not a wrong fact, so nothing here is critical.

### Final-round edits applied to the writer's text

The published text below is NOT byte-identical to what the writer composed. These reviewer replacements were substituted literally, with no further model call:

- [major, magistrate] "An Avalanche Watch for the same zone, out of NWS Denver, runs until 4:00pm Sunday." -> "An Avalanche Watch for the same zone, out of NWS Denver, runs until 4:00pm Saturday."
- [major, magistrate] "The forecast puts snow at Vallecito from early Saturday morning through the day and into Saturday night." -> "The forecast puts snow at Vallecito starting Saturday morning, after about 6am, and continuing through the day and into Saturday night."
- [major, magistrate] "If you've got travel planned Saturday, get it done today." -> "If you've got travel planned Saturday, I'd try to get it done today."

Rule gate on the patched text: block
- draft gives a Vallecito temperature ('40', in "The lake's forecast is a high of 51 (range 49-55) and a low of 19 (range 12-21) today, then a high of 40 (range 38-44) and a low of 19 (range 12-22) Saturday.") that does not match govallecito.com's lake forecast (2027-01-01 high 51 (range 49-55)); quote the site's number exactly, or a range only where the site gives one
- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

Fact re-check of the patched text:

- [critical] "The forecast puts snow at Vallecito starting Saturday morning, after about 6am, and continuing through the day and into Saturday night." :: The brief's Vallecito snow window starts 06:00 Saturday, and the Winter Storm Warning onset is 05:00. The 'after about 6am' claim is roughly supported, but 'into Saturday night' is not a brief fact; the last block ends 23:00 Saturday and nothing is given beyond it. (evidence: 2027-01-02T18:00 -> 2027-01-02T23:00: snow 2.87in, liquid 0.41in, gusts 20-30mph, pop 100%) -> The forecast puts snow at Vallecito starting Saturday morning around 6am and continuing through the day and into the evening.
- [critical] "An Avalanche Watch for the same zone, out of NWS Denver, runs until 4:00pm Saturday." :: The brief's Avalanche Watch expiration is 2027-01-02T16:00, which is 4:00pm Saturday, so this is supported. However, the draft states the Winter Storm Warning runs until 8:00am Sunday, which matches the issuance text, but the listed 'expires 2027-01-01T18:45' conflicts; the draft silently picks one. Low confidence flag on the warning end time. (evidence: Winter Storm Warning issued January 1 at 6:31AM MST until January 3 at 8:00AM MST by NWS Grand Junction CO) -> A Winter Storm Warning from NWS Grand Junction is in effect for Vallecito and up (COZ019), issued January 1 at 6:31am and running until 8:00am Sunday.
- [major] "Gusts of 40-50 are in the forecast for Bayfield and up the Pine on Saturday morning, and Wolf Creek is forecast to see gusts of 50-60." :: Supported by the brief, but the draft omits gusts for Vallecito itself. Not an error, only a gap. Not flagged. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: 33.1-37.4F, snow 0.8in, liquid 0.11in, gusts 40-50mph, pop 88%)
- [major] "Today should stay dry and mild." :: Supported by the brief (Friday 0% pop, high 51 at the lake), but the draft never gives Durango or Bayfield's own numbers. Not an error. Not flagged. (evidence: 2027-01-01T12:00 -> 2027-01-01T17:00: 45.8-53.1F, snow 0.0in, liquid 0.0in, gusts 10-20mph, pop 0%)
- [major] "The snow line is a rough, uncalibrated estimate near 5,750', falling from about 6,250' toward 4,800' on Saturday, so hold it loosely." :: Supported by the brief. Not flagged. (evidence: representative 5750 ft, falling (6250 -> 4800 ft))
- [minor] "If you've got travel planned Saturday, I'd try to get it done today." :: Fine under the persona (future/conditional, points to CDOT). Not flagged. (evidence: NOT IN BRIEF)

Fact-checker objections still standing after the patch:
- "Gusts of 40-50 are in the forecast for Bayfield and up the Pine on Saturday morning, and Wolf Creek is forecast to see gusts of 50-60."
- "The forecast puts snow at Vallecito starting Saturday morning, after about 6am, and continuing through the day and into Saturday night."
- "An Avalanche Watch for the same zone, out of NWS Denver, runs until 4:00pm Saturday."

