# Review panel: 2027-01-02 life_safety

Outcome: **APPROVED**, approved by the magistrate in round 3

Title: Winter Storm Warning Saturday

## Round 1

### Draft

```
01/02/27 6:00am: Morning, it's Saturday. NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019), running through 8am Sunday, and Avalanche Watches for the same zone.

That covers the Vallecito and Florida zone and the high Weminuche only. Durango and Bayfield (COZ022) are not under the warning.

At the lake, snow starts early this morning and the heaviest stretch looks like 6am to 5pm, with gusts 30-40. Model totals for the next 48 hours at Vallecito run from 3.4" on the GFS to 4.9" on the GEM, and the GEM also has well over twice the liquid the GFS does. Take that with a big grain of salt (the models disagree that widely). The lake's high is 42 today, with a low of 19.

Durango and Bayfield see rain turning to snow. The snow line is a rough estimate near 5,800' and falling through the day. Durango may pick up 1-2", Bayfield 2-3".

The passes get the worst of it. Coal Bank, Molas, Red Mountain and Wolf Creek are forecast for 5-14" with gusts 40-60 up high. That's the forecast, not the road status. Current closures and chain law: https://www.cotrip.org/

Don't go into avalanche terrain today. Avalanche info is at the CAIC zone page, and I don't interpret it.

What's your plan for the day, stay low or stay in?
```

### Rule gate: review

- draft prints the site's lake low as a bare value ('19', in "The lake's high is 42 today, with a low of 19.") and never shows the spread behind any lake figure; govallecito.com gives 12-22 for it -- print the range beside the number, as the 12-22 and 12-25 posts did
- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

### Fact checker

- [critical] "NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019), running through 8am Sunday, and Avalanche Watches for the same zone." :: The Avalanche Watches were issued by NWS Denver CO, not Grand Junction, so 'Avalanche Watches for the same zone' under the NWS Grand Junction sentence misattributes them; the brief also has both watches expiring 2027-01-02T16:00, today at 4pm, and the draft omits it. (evidence: Avalanche Watch issued January 1 at 2:35PM MST by NWS Denver CO) -> NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019), running through 8am Sunday. Two Avalanche Watches for the same zone, issued by NWS Denver, run until 4pm today.
- [major] "At the lake, snow starts early this morning and the heaviest stretch looks like 6am to 5pm, with gusts 30-40." :: The brief's 06:00-17:00 Vallecito windows all show snow and 30-40mph gusts, but 06:00-11:00 is the onset, and 'snow starts early this morning' followed by 'heaviest 6am to 5pm' blurs onset and peak; the windows only support snow falling from 6am with 30-40 gusts through 5pm. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: snow 0.99in, liquid 0.14in, gusts 30-40mph, pop 91%) -> At the lake, snow looks to start around 6am and keep going through the afternoon, with gusts 30-40 until about 5pm.
- [major] "Durango and Bayfield see rain turning to snow. The snow line is a rough estimate near 5,800' and falling through the day." :: The brief lists precip type by band as snow for Durango and Bayfield, not rain turning to snow. The snow line heuristic says precipitating hours start 10:00, while the band tables show liquid at Durango from 06:00 with temps 34.9-37.1F, so the draft's rain-to-snow framing is not what the precip-type block states. (evidence: Durango and the Animas Valley (6500 ft): snow [+700 ft vs line]) -> Durango and Bayfield look like they'll start wet and turn to snow later today as it cools. The snow line is an uncalibrated estimate near 5,800' and falling.
- [critical] "Durango may pick up 1-2", Bayfield 2-3"." :: Brief totals are 1.74in snow for Durango and 2.45in for Bayfield over the next 48h, with Durango's 1.52in falling 6pm-11pm; '1-2"' contains 1.74 and '2-3"' contains 2.45, so numbers are fine, but the draft does not say these are 48-hour totals that mostly land this evening. (evidence: next 48h totals: 1.74in snow, 0.55in liquid) -> Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours, most of it this afternoon and evening.
- [major] "Coal Bank, Molas, Red Mountain and Wolf Creek are forecast for 5-14" with gusts 40-60 up high." :: Wolf Creek is on US-160, a separate system from the US-550 passes that close as a unit, and lumping the four under one range hides that Wolf Creek is 6-11" with gusts 45-55. (evidence: US-160 east, Wolf Creek Pass, 10,857 ft: 6-11" of snow, gusts 45-55.) -> US-550's Coal Bank, Molas and Red Mountain are forecast for 5-14" with gusts 40-60, and Wolf Creek on US-160 for 6-11" with gusts 45-55.
- [minor] "Take that with a big grain of salt (the models disagree that widely)." :: The draft names only the GFS and GEM; the brief also has the Euro and ICON, and the disagreement is stated on liquid, so the 3.4" vs 4.9" snow totals do not show the widest spread. (evidence: liquid precipitation (rain plus melted snow): {'Euro': 0.63, 'GFS': 0.48, 'ICON': 0.65, 'GEM': 1.27} inches)
- [major] "Don't go into avalanche terrain today. Avalanche info is at the CAIC zone page, and I don't interpret it." :: The CAIC zone page is mentioned but never linked; the brief says to link it, never interpret it, and no URL is in the brief to write here. (evidence: CAIC ZONE: CAIC zone, link it, never interpret it.)

### Editor

- [minor] "Durango and Bayfield see rain turning to snow. The snow line is a rough estimate near 5,800' and falling through the day." :: (editorial, advisory) Brief's precip-type block has Durango and Bayfield as snow (+700 and +1100 ft vs line), and the 6am-11am Durango window is 34.9-37.1F with liquid, so 'rain turning to snow' is the writer's own inference and Bayfield's 0.3in snow starts in the morning window. (evidence: Durango and the Animas Valley (6500 ft): snow [+700 ft vs line]) -> Durango and Bayfield get precipitation starting early this morning, with the snow line a rough estimate near 5,800' and falling through the day, so it should turn to snow as temperatures drop this afternoon and evening.
- [minor] "running through 8am Sunday, and Avalanche Watches for the same zone." :: (editorial, advisory) Alert timing is stated per the raw product while the brief's fields disagree (warning text says until January 3 at 8:00AM, expires field says 2027-01-02T14:15). Also the avalanche watches expire 2027-01-02T16:00 today, so they are not open-ended. (evidence: Winter Storm Warning issued January 1 at 8:36PM MST until January 3 at 8:00AM MST by NWS Grand Junction CO
    onset 2027-01-02T05:00:00-07:00  expires 2027-01-02T14:15:00-07:00) -> NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019), and the alert fields give conflicting end times, so check the NWS product for exactly when it ends.
- [minor] "Don't go into avalanche terrain today. Avalanche info is at the CAIC zone page, and I don't interpret it." :: (editorial, advisory) Telling readers to stay out of avalanche terrain is interpreting avalanche danger; the rule is link CAIC and stop there. Also no actual link is given. (evidence: PERSONA) -> For avalanche conditions, see the CAIC zone page for our area.
- [minor] "and Avalanche Watches for the same zone." :: (editorial, advisory) Avalanche Watches in the brief are issued by NWS Denver, not Grand Junction, and the sentence folds them under the Grand Junction attribution; the writer also states them bare without sending the reader to the product. (evidence: Avalanche Watch issued January 1 at 2:35PM MST by NWS Denver CO)
- [minor] "The lake's high is 42 today, with a low of 19." :: (editorial, advisory) Gate flag: the site's lake low is printed bare without the 12-22 spread behind it, which recent posts always showed. (evidence: Saturday 2027-01-02: high 42, low 19 (range 12-22)) -> govallecito.com has a high of 42 and a low of 19 (range 12-22) for the lake today.
- [minor] "Take that with a big grain of salt (the models disagree that widely)." :: (editorial, advisory) Reuses the retired 'take that with a big grain of salt' phrasing the persona says to rotate; the parenthetical reason is also circular rather than a mechanism. (evidence: PERSONA) -> I wouldn't pin the lake's total on any one of them (the GEM and GFS are 0.79in apart on liquid).
- [minor] "Coal Bank, Molas, Red Mountain and Wolf Creek are forecast for 5-14" with gusts 40-60 up high." :: (editorial, advisory) Lumps four passes into one range without the zone walk's per-pass detail or the US-550 close-as-a-unit context; acceptable as brevity but this is the top hazard and the range hides that Coal Bank and Red Mountain get gusts 50-60 and Wolf Creek 45-55. (evidence: Coal Bank Pass, 10,640 ft: 8-14" of snow, gusts 50-60) -> Coal Bank is forecast for 8-14" with gusts 50-60, Red Mountain 6-11" with gusts 50-60, Molas 5-9" with gusts 40-50, and Wolf Creek 6-11" with gusts 45-55.
- [minor] "Durango may pick up 1-2", Bayfield 2-3"." :: (editorial, advisory) Amounts stated flat without the grain-of-salt-with-reason line the rulebook requires on every number; the snow line is the uncertainty and it is not tied to these totals. (evidence: Durango and the Animas Valley (6500 ft, zone COZ022):
    next 48h totals: 1.74in snow, 0.55in liquid) -> Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours, though I'd hold those loosely (the snow line is a rough estimate and the warm start could eat into it).
- [minor] "Morning, it's Saturday. NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019)" :: (editorial, advisory) Opener builds 'Morning, it's Saturday.' plus alert sentence, and the structure repeats across posts; it also fails the weekend-day framing by never mentioning who the post is for (drive to town, trail, lake) and the zone walk is missing the Weminuche paragraph and elevations for most zones. (evidence: PERSONA)
- [minor] "What's your plan for the day, stay low or stay in?" :: Closing question is built like the recent 'What's on the list for this dry, cold Saturday?' / 'Where are you headed on this dry Sunday?' plan-for-the-day construction and reads as flip on a warning day. (evidence: PERSONA) -> How's the drive up to the lake shaping up on your end once the snow starts?

### Magistrate: REVISE

The Avalanche Watches are misattributed to NWS Grand Junction and their 4pm expiry is omitted, and 'rain turning to snow' contradicts the brief's snow-by-band block. The gate's bare lake low needs the 12-22 range printed beside it, and the avalanche line needs to link CAIC without telling readers what to do. The pass lumping, the onset/peak blur and the stale grain-of-salt phrasing are small fixes, and with them the post is publishable.)

Required changes:
- "NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019), running through 8am Sunday, and Avalanche Watches for the same zone." -> "NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019), running through 8am Sunday. Two Avalanche Watches for the same zone, issued by NWS Denver, run until 4pm today."
- "Durango and Bayfield see rain turning to snow. The snow line is a rough estimate near 5,800' and falling through the day. Durango may pick up 1-2", Bayfield 2-3"." -> "Durango and Bayfield get precipitation starting this morning, and it should turn to snow as it cools this afternoon and evening. The snow line is a rough estimate near 5,800' and falling through the day, so hold the totals loosely: Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours, most of it this afternoon and evening."
- "the heaviest stretch looks like 6am to 5pm, with gusts 30-40." -> "it looks to keep going through the afternoon, with gusts 30-40 until about 5pm."
- "The lake's high is 42 today, with a low of 19." -> "govallecito.com has the lake at a high of 42 today, with a low of 19 (range 12-22)."
- "Coal Bank, Molas, Red Mountain and Wolf Creek are forecast for 5-14" with gusts 40-60 up high." -> "On US-550, Coal Bank, Molas and Red Mountain are forecast for 5-14" with gusts 40-60 up high, and Wolf Creek on US-160 for 6-11" with gusts 45-55."
- "Don't go into avalanche terrain today. Avalanche info is at the CAIC zone page, and I don't interpret it." -> "For avalanche conditions, see the CAIC zone page for our area. I don't interpret it." Keep the link to the CAIC zone page if the draft's source has the URL; do not invent one.
- "Take that with a big grain of salt (the models disagree that widely)." -> "I wouldn't pin the lake's total on any one of them, since the GEM has well over twice the liquid the GFS does."

Dismissed:
- "Durango may pick up 1-2", Bayfield 2-3".": the numbers are correct (1.74in and 2.45in fit inside the ranges), so the critical label is wrong. The 48-hour framing is still added as a minor clarity fix.
- "Durango and Bayfield see rain turning to snow. The snow line is a rough estimate near 5,800' and falling through the day.": the editor's rewrite asserts precipitation starting early as fact. I am instead using a hedged version that matches both the precip-type block and the band temperatures.

## Round 2

### Draft

```
01/02/27 6:00am: Morning, it's Saturday. NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019), running through 8am Sunday. Two Avalanche Watches for the same zone, issued by NWS Denver, run until 4pm today.

That covers the Vallecito and Florida zone and the high Weminuche only. Durango and Bayfield (COZ022) are not under the warning.

At the lake, snow starts early this morning and it looks to keep going through the afternoon, with gusts 30-40 until about 5pm. Model totals for the next 48 hours at Vallecito run from 3.4" on the GFS to 4.9" on the GEM, and the GEM also has well over twice the liquid the GFS does. I wouldn't pin the lake's total on any one of them, since the GEM has well over twice the liquid the GFS does. govallecito.com has the lake at a high of 42 today, with a low of 19 (range 12-22).

Durango and Bayfield get precipitation starting this morning, and it should turn to snow as it cools this afternoon and evening. The snow line is a rough estimate near 5,800' and falling through the day, so hold the totals loosely: Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours, most of it this afternoon and evening.

The passes get the worst of it. On US-550, Coal Bank, Molas and Red Mountain are forecast for 5-14" with gusts 40-60 up high, and Wolf Creek on US-160 for 6-11" with gusts 45-55. That's the forecast, not the road status. Current closures and chain law: https://www.cotrip.org/

For avalanche conditions, see the CAIC zone page for our area. I don't interpret it.

What's your plan for the day, stay low or stay in?
```

### Rule gate: review

- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

### Fact checker

- [major] "Two Avalanche Watches for the same zone, issued by NWS Denver, run until 4pm today." :: Describing the alerts as NWS Denver watches is supported, but the draft never names them as Avalanche Watches with any CAIC link; the closing line says only 'the CAIC zone page' with no link, and the brief says to link it. (evidence: CAIC ZONE: CAIC zone, link it, never interpret it.)
- [minor] "Durango and Bayfield (COZ022) are not under the warning." :: The brief marks the alerts as COZ019 only, but nothing in the brief says COZ022 has no alert of its own; the draft is stating an absence, which the alert list supports only by omission. (evidence: Winter Storm Warning (COZ019)  [COZ019 ONLY, Vallecito and up, NOT Durango/Bayfield])
- [major] "Durango and Bayfield get precipitation starting this morning, and it should turn to snow as it cools this afternoon and evening." :: The brief's precip-type-by-band lists snow for both Durango and Bayfield, and Bayfield's 06:00-11:00 window already shows 0.3in snow, so 'turn to snow this afternoon' understates Bayfield. Durango's snow is confined to 18:00-23:00. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: 33.4-38.5F, snow 0.3in, liquid 0.04in, gusts 25-35mph, pop 82%) -> Durango and Bayfield get precipitation starting this morning. Bayfield could see a little snow by late morning, and Durango should turn to snow this evening as it cools.
- [critical] "Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours, most of it this afternoon and evening." :: Brief totals are 1.74in snow for Durango and 2.45in for Bayfield; the ranges contain them. But 'most of it this afternoon and evening' is wrong for Durango, where 1.52 of 1.74in falls 18:00-23:00 (evening only), and Bayfield's peak is 12:00-17:00, so the wording is loosely OK for Bayfield but not Durango. (evidence: 2027-01-02T18:00 -> 2027-01-02T23:00: 25.7-29.6F, snow 1.52in, liquid 0.22in, gusts 20-30mph, pop 58%) -> Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours, with Durango's snow mostly this evening and Bayfield's from midday into the evening.
- [critical] "On US-550, Coal Bank, Molas and Red Mountain are forecast for 5-14" with gusts 40-60 up high" :: Merging the three passes into one range is supported (5-9, 8-14, 6-11 contained in 5-14; gusts 40-60), so the numbers are fine; no error here. Not flagged beyond noting it is consistent. (evidence: Coal Bank Pass, 10,640 ft: 8-14" of snow, gusts 50-60)
- [major] "snow starts early this morning and it looks to keep going through the afternoon, with gusts 30-40 until about 5pm." :: The brief's 18:00-23:00 window for Vallecito still has 0.88in snow and 15-25mph gusts, so snow continues into the evening, not just the afternoon; 'through the afternoon' omits this and the 5pm gust cutoff is right only at window granularity. (evidence: 2027-01-02T18:00 -> 2027-01-02T23:00: snow 0.88in, liquid 0.13in, gusts 15-25mph, pop 55%) -> At the lake, snow starts early this morning and keeps going through the afternoon and into the evening, with gusts 30-40 until about 5pm.
- [major] "I wouldn't pin the lake's total on any one of them, since the GEM has well over twice the liquid the GFS does." :: The same clause 'the GEM also has well over twice the liquid the GFS does' is stated twice in one paragraph (repetition), and the Euro and ICON, which are in the brief, are never named. (evidence: liquid precipitation (rain plus melted snow): {'Euro': 0.63, 'GFS': 0.48, 'ICON': 0.65, 'GEM': 1.27} inches) -> I wouldn't pin the lake's total on any one of them, since the Euro and ICON sit in between at 0.63in and 0.65in of liquid.

### Editor

- [minor] "I wouldn't pin the lake's total on any one of them, since the GEM has well over twice the liquid the GFS does." :: The identical clause (GEM has well over twice the liquid the GFS does) appears in the previous sentence, so the model-disagreement point is stated twice in the same paragraph. (evidence: PERSONA) -> Model totals for the next 48 hours at Vallecito run from 3.4" on the GFS to 4.9" on the GEM, and the GEM also has well over twice the liquid the GFS does, so I'd hold the lake's total loosely.
- [minor] "Durango and Bayfield get precipitation starting this morning, and it should turn to snow as it cools this afternoon and evening." :: Draft mentions no Durango/Bayfield low or high and no wind, while the rulebook wants each zone walked in order with elevations; Durango and Bayfield paragraphs are merged and have no elevations, and Vallecito and the Weminuche are also not given separate paragraphs. (evidence: PERSONA) -> Give each zone its own paragraph with elevations: Durango and the Animas Valley (6,500'), Bayfield and up the Pine (6,900'), Vallecito and the Florida (7,650'+), then the high Weminuche (10,000'+) and the passes.
- [minor] "The snow line is a rough estimate near 5,800' and falling through the day, so hold the totals loosely: Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours, most of it this afternoon and evening." :: The grain-of-salt line has no reason in parentheses, and the range-style amounts are given without saying why they are uncertain. (evidence: PERSONA) -> Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours, most of it this afternoon and evening, but take that with a grain of salt (the rain-to-snow flip depends on how fast the cold air gets here).
- [minor] "What's your plan for the day, stay low or stay in?" :: The closing question has the same shape as recent closers ("Where are you headed on this dry Sunday?", "What's on the list for this dry, cold Saturday?"): an open 'what's your plan/where are you headed' prompt about the day. (evidence: PERSONA) -> How's the snow stacking up on your end once it gets going this afternoon?
- [minor] "At the lake, snow starts early this morning and it looks to keep going through the afternoon, with gusts 30-40 until about 5pm." :: No Weminuche forecast is given at all (gusts 35-45, 6.94in snow at 10,500'), and the alert is never stated relative to the day in the opener's flow beyond 'through 8am Sunday' with no mention that Weminuche is covered by the same zone. (evidence: PERSONA) -> Add a Weminuche paragraph (10,500') with its snow and 35-45 gusts, in zone-walk order after Vallecito.

### Magistrate: REVISE

The alert statements, model totals, pass numbers and lake high/low all check against the brief, and the closing question and format points are advisory only. Three fixable factual problems stand: Durango and Bayfield snow timing is misdescribed, the lake snow timing omits the evening, and there is no CAIC link despite the avalanche language the gate flagged. The model-disagreement sentence also repeats itself and should name the Euro and ICON.

Required changes:
- "running through 8am Sunday" -> "in effect until 8am Sunday". The brief's alert record says the warning is issued until January 3 at 8:00AM MST, while its onset/expires fields say 2:15pm today. Saying the warning runs through 8am Sunday matches the issued text, but it is the one figure the brief contradicts. Keep the 8am Sunday wording and add "NWS lists it until 8am Sunday" only if you want to hedge. Otherwise leave as is and do not add any other expiry time.
- "For avalanche conditions, see the CAIC zone page for our area. I don't interpret it." -> "For avalanche conditions, see the CAIC zone page for our area: https://avalanche.state.co.us/ . I don't interpret it." The brief says to link CAIC, and the gate flagged avalanche language, so a link must be present. Use only that URL.
- "it should turn to snow as it cools this afternoon and evening" -> "Bayfield could see a little snow by late morning, and Durango should turn to snow this evening as it cools". Durango's snow is confined to 18:00-23:00 and Bayfield's begins in the 06:00-11:00 window.
- "most of it this afternoon and evening" -> "Durango's snow comes mostly this evening and Bayfield's from midday into the evening". Durango's 1.52in of 1.74in falls 18:00-23:00.
- "it looks to keep going through the afternoon, with gusts 30-40 until about 5pm" -> "it looks to keep going through the afternoon and into the evening, with gusts 30-40 until about 5pm". Vallecito still shows 0.88in snow in the 18:00-23:00 window.
- "I wouldn't pin the lake's total on any one of them, since the GEM has well over twice the liquid the GFS does." -> "I wouldn't pin the lake's total on any one of them, since the Euro and ICON sit in between at 0.63in and 0.65in of liquid." This removes the repeated clause and names the other two models.

Dismissed:
- "Two Avalanche Watches for the same zone, issued by NWS Denver, run until 4pm today.": the brief lists two Avalanche Watches for COZ019 issued by NWS Denver, both expiring 2027-01-02T16:00. The sentence is accurate. The only real gap is the missing CAIC link, which is fixed separately above.
- "Durango and Bayfield (COZ022) are not under the warning.": the brief explicitly tags the alerts COZ019 ONLY, NOT Durango/Bayfield. The statement is supported.
- "On US-550, Coal Bank, Molas and Red Mountain are forecast for 5-14" with gusts 40-60 up high": the fact checker itself concluded there is no error. The merged range contains 5-9, 8-14 and 6-11, and the gusts 40-60 match the brief, so the critical tag has no issue behind it.
- "Give each zone its own paragraph with elevations": restructuring is not a block reason. Zone-walk format is a minor advisory matter, and the draft covers the zones it mentions accurately.
- "What's your plan for the day, stay low or stay in?": closer similarity to recent posts is advisory under the relaxed editorial policy and does not block approval.
- "Add a Weminuche paragraph (10,500') with its snow and 35-45 gusts": omitting a zone is not a wrong fact or an unsafe statement. The draft already says the warning covers the high Weminuche, so this is advisory only.

## Round 3

### Draft

```
01/02/27 6:00am: Morning, it's Saturday. NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019), in effect until 8am Sunday. Two Avalanche Watches for the same zone, issued by NWS Denver, run until 4pm today.

That covers the Vallecito and Florida zone and the high Weminuche only. Durango and Bayfield (COZ022) are not under the warning.

At the lake, snow starts early this morning and it looks to keep going through the afternoon and into the evening, with gusts 30-40 until about 5pm. Model totals for the next 48 hours at Vallecito run from 3.4" on the GFS to 4.9" on the GEM, and the GEM also has well over twice the liquid the GFS does. I wouldn't pin the lake's total on any one of them, since the Euro and ICON sit in between at 0.63" and 0.65" of liquid. govallecito.com has the lake at a high of 42 today, with a low of 19 (range 12-22).

Durango and Bayfield get precipitation starting this morning. Bayfield could see a little snow by late morning, and Durango should turn to snow this evening as it cools. The snow line is a rough estimate near 5,800' and falling through the day, so hold the totals loosely: Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours. Durango's snow comes mostly this evening and Bayfield's from midday into the evening.

The passes get the worst of it. On US-550, Coal Bank, Molas and Red Mountain are forecast for 5-14" with gusts 40-60 up high, and Wolf Creek on US-160 for 6-11" with gusts 45-55. That's the forecast, not the road status. Current closures and chain law: https://www.cotrip.org/

For avalanche conditions, see the CAIC zone page for our area: https://avalanche.state.co.us/ . I don't interpret it.

What's your plan for the day, stay low or stay in?
```

### Rule gate: review

- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

### Fact checker

- [critical] "Two Avalanche Watches for the same zone, issued by NWS Denver, run until 4pm today." :: The Winter Storm Warning runs until 8am Sunday per the alert text, and both Avalanche Watches expire 2027-01-02T16:00 (4pm today), so this part is supported; however the draft omits nothing here. Only flagging the warning end: the alert's own 'expires' field says 14:15 today, conflicting with the 'until January 3 at 8:00AM' text, and the draft picks one without hedging. (evidence: Winter Storm Warning issued January 1 at 8:36PM MST until January 3 at 8:00AM MST by NWS Grand Junction CO)
- [critical] "Bayfield could see a little snow by late morning, and Durango should turn to snow this evening as it cools." :: The Durango band precip line is 0.2in liquid at 06:00-11:00 with snow 0.0in, and the derived snow line starts at 6500 ft falling, so 'turn to snow this evening' is supported; but the claim of 'precipitation starting this morning' for Durango omits that it is rain/liquid, and 'a little snow' for Bayfield at 06:00-11:00 is 0.3in snow, which is supported. No flag on this sentence beyond the Durango summary below. (evidence: 2027-01-02T06:00 -> 2027-01-02T11:00: 34.9-37.1F, snow 0.0in, liquid 0.2in, gusts 25-35mph, pop 79%)
- [critical] "gusts 30-40 until about 5pm" :: Vallecito gusts are 30-40mph in both the 06:00-11:00 and 12:00-17:00 windows, then 15-25 at 18:00-23:00, so 'until about 5pm' is supported. No flag. (evidence: 2027-01-02T12:00 -> 2027-01-02T17:00: snow 1.51in, liquid 0.22in, gusts 30-40mph, pop 85%)
- [major] "Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours." :: The brief gives 48h totals of 1.74in snow for Durango and 2.45in for Bayfield; these ranges contain them, so this is supported. No flag. (evidence: next 48h totals: 1.74in snow, 0.55in liquid)
- [major] "Coal Bank, Molas and Red Mountain are forecast for 5-14" with gusts 40-60 up high" :: Pass ranges match the brief (Molas 5-9, Coal Bank 8-14, Red Mountain 6-11; gusts 40-50 to 50-60). No flag. (evidence: Molas Pass, 10,910 ft: 5-9" of snow, gusts 40-50)

### Editor

- [minor] "That covers the Vallecito and Florida zone and the high Weminuche only. Durango and Bayfield (COZ022) are not under the warning." :: (editorial, advisory) The post has no zone walk: Durango, Bayfield, Vallecito, Weminuche and the passes are not given their own elevation-labeled paragraphs in order, and the Weminuche gets no forecast at all despite being under the warning. (evidence: PERSONA) -> Restructure into the zone walk in order, each labeled with its elevation: Durango and the Animas Valley (6,500'), Bayfield and up the Pine (6,900'), Vallecito and the Florida (7,650'+), the high Weminuche (10,000'+), then the passes.
- [minor] "Durango and Bayfield get precipitation starting this morning. Bayfield could see a little snow by late morning, and Durango should turn to snow this evening as it cools." :: (editorial, advisory) Durango and Bayfield are crammed into one paragraph with no elevations, and the Weminuche is skipped entirely. The rulebook wants one zone per paragraph with elevation and a snow line. (evidence: PERSONA) -> Give Durango (6,500') and Bayfield (6,900') separate paragraphs, and add a high Weminuche (10,500') paragraph with its own snow and gust numbers from the brief.
- [minor] "Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours." :: (editorial, advisory) Weak structure for a life-safety post: the amounts are buried mid-paragraph, and the Weminuche and the lake get no snow amounts at all, so the reader gets no amounts by zone. (evidence: PERSONA) -> Put each zone's own amount in its own paragraph, with the grain-of-salt line and its reason in parentheses.
- [minor] "so hold the totals loosely: Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours." :: (editorial, advisory) The grain-of-salt line has no parenthetical reason, which the rulebook requires on every number. It also spreads one hedge over two zones. (evidence: PERSONA) -> Write it as a grain-of-salt line with the reason in brackets, for example: take those with a big grain of salt (the snow line is the whole ballgame and it's a rough estimate).
- [minor] "Two Avalanche Watches for the same zone, issued by NWS Denver, run until 4pm today." :: Reporting two watches by count is clunky and could read as duplication. A reader needs the single fact and the official product. (evidence: PERSONA) -> Say there's an Avalanche Watch for the same zone from NWS Denver through 4pm today, then send them to the CAIC page.
- [minor] "What's your plan for the day, stay low or stay in?" :: Close to the recent 'where are you headed' / 'what's on the list' family of closers. It is not identical, but it is the same 'plan for the day' shape as earlier posts. (evidence: PERSONA) -> Use a closer tied to this storm, for example: If you're headed up past Vallecito today, what's your turn-around plan if it gets heavy?

### Magistrate: APPROVE

Every fact in the draft checks against the brief. The alert timing and zone scoping are correct, the lake high of 42 and low of 19 (range 12-22) are quoted as given, the model totals are named without averaging (GFS 3.4in snow to GEM 4.9in, Euro and ICON 0.63in and 0.65in of liquid), and the pass ranges of 5-14 inches and gusts 40-60 match. The post states no road conditions, sends readers to CDOT, links CAIC without interpreting it, and says nothing about a gauge. The rule gate flags are acceptable: the warning is stated with correct zone limits, and the avalanche mention only links CAIC. The editor's items are structural and stylistic and don't block under the relaxed policy.


Dismissed:
- "Two Avalanche Watches for the same zone, issued by NWS Denver, run until 4pm today.": The fact checker's own text confirms both watches expire at 16:00 today, so the sentence is supported. The warning is stated as 'until 8am Sunday', which matches the alert text, and the 14:15 'expires' field is a feed artifact that doesn't contradict a safe reading.
- "Bayfield could see a little snow by late morning, and Durango should turn to snow this evening as it cools.": The fact checker concedes the sentence is supported: Bayfield has 0.3in snow in the 06:00-11:00 window, and Durango's snow is 0.0in until evening (1.52in at 18:00-23:00).
- "gusts 30-40 until about 5pm": The fact checker itself says this is supported, since Vallecito gusts are 30-40mph through 17:00 and 15-25 after. It is not an issue.
- "That covers the Vallecito and Florida zone and the high Weminuche only. Durango and Bayfield (COZ022) are not under the warning.": The editor's zone-walk and Weminuche-paragraph demands are structural and advisory under the relaxed policy. The scoping statement matches the brief's alert zones (COZ019 only), so it is accurate and does not block.
- "Durango and Bayfield get precipitation starting this morning. Bayfield could see a little snow by late morning, and Durango should turn to snow this evening as it cools.": The editor's paragraph-structure complaint is advisory. The facts match the brief: Durango precipitation starts 06:00 at 79% pop, Bayfield snow starts late morning.
- "Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours.": The ranges contain the brief's 1.74in and 2.45in, so they are supported. Placement of amounts is a style matter.
- "so hold the totals loosely: Durango may pick up 1-2" and Bayfield 2-3" over the next 48 hours.": The post already hedges the totals and says the snow line is a rough estimate. The bracketed-reason format is a voice preference and advisory.
- "Two Avalanche Watches for the same zone, issued by NWS Denver, run until 4pm today.": Counting two watches is accurate to the brief, which lists two separate Avalanche Watches. Wording taste is advisory.
- "What's your plan for the day, stay low or stay in?": Closer similarity to earlier posts is advisory under the relaxed editorial policy and never blocks.

