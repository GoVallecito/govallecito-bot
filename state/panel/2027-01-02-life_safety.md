# Review panel: 2027-01-02 life_safety

Outcome: **APPROVED**, approved by the magistrate in round 3

Title: Winter Storm Warning for Vallecito

## Round 1

### Draft

```
01/02/27 8:52am: Morning, it's Saturday. NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019) until 8am Sunday. Durango and Bayfield are not in that zone.

At the lake and up the Florida, snow should start early this morning and peak through the afternoon, with 2.7" possible over the next 48 hours and gusts 35-45 this morning. The Euro and GFS are near 2.7-2.8", the ICON is higher and the GEM is well above both, so take that with a big grain of salt (the four models disagree by more than 0.8" of liquid). The lake's forecast is a high of 44 and a low of 18 today.

Two Avalanche Watches are also out for COZ019, both running until 4pm today. Check the CAIC zone forecast before you go anywhere near steep terrain, and don't interpret it from here.

The US-550 passes should see 7-12" at Coal Bank with gusts 55-65, and Wolf Creek 4-9", so blowing snow is the bigger problem up high. Durango is a rain and snow mix that could go either way, with little accumulation.

If you don't need to be up high today, stay low. For closures and chain law, use CDOT: https://www.cotrip.org/

Where were you planning to be this afternoon?
```

### Rule gate: review

- draft prints the site's lake low as a bare value ('18', in "The lake's forecast is a high of 44 and a low of 18 today.") and never shows the spread behind any lake figure; govallecito.com gives 11-21 for it -- print the range beside the number, as the 12-22 and 12-25 posts did
- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret

### Fact checker

- [major] "NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019) until 8am Sunday." :: The draft omits the warning's actual window: the alert line shows expiry in mid-afternoon Saturday, while the issuance text says 8:00AM MST January 3 (Sunday). The two brief lines disagree, and the draft states only the later one, so readers may assume the warning runs all day and night. (evidence: onset 2027-01-02T05:00:00-07:00  expires 2027-01-02T14:15:00-07:00)
- [minor] "The Euro and GFS are near 2.7-2.8", the ICON is higher and the GEM is well above both" :: Model snowfall figures match (Euro 2.81, GFS 2.7, ICON 3.53, GEM 4.91), but the draft never gives the ICON or GEM numbers even though the brief says to name the disagreement. This is polish only. (evidence: snowfall: {'Euro': 2.81, 'GFS': 2.7, 'ICON': 3.53, 'GEM': 4.91} inches) -> The Euro and GFS are near 2.7-2.8", the ICON has 3.5" and the GEM 4.9", so the models disagree a lot.
- [major] "Durango is a rain and snow mix that could go either way, with little accumulation." :: Understates Durango's evening snow: the brief shows 0.99in of snow in the 18:00-23:00 window and 1.1in over 48h, and the rain/snow line is uncertain, so 'little accumulation' with no timing is thin and gives no evening window. (evidence: 2027-01-02T18:00 -> 2027-01-02T23:00: 27.4-30.7F, snow 0.99in, liquid 0.14in, gusts 25-35mph, pop 64%) -> Durango is a rain and snow mix that could go either way, turning to snow toward evening, with about an inch over the next 48 hours.

### Editor

- [minor] "The lake's forecast is a high of 44 and a low of 18 today." :: (editorial, advisory) Prints the site's low as a bare value with no spread; the rule gate flagged this and the brief carries the range 11-21. (evidence: Saturday 2027-01-02: high 44, low 18 (range 11-21)) -> The lake's forecast from govallecito.com is a high of 44 and a low of 18 (range 11-21) today.
- [minor] "Check the CAIC zone forecast before you go anywhere near steep terrain, and don't interpret it from here." :: (editorial, advisory) Reads as avalanche-terrain guidance and there is no link; the rule is to link CAIC and stop, no interpreting or advising. (evidence: PERSONA) -> For avalanche conditions, see the CAIC zone page for our area: https://avalanche.state.co.us/
- [minor] "so take that with a big grain of salt (the four models disagree by more than 0.8" of liquid)." :: (editorial, advisory) Same grain-of-salt phrasing as recent posts ("take that with a big grain of salt" is the named retired template); the hedging needs rotating. (evidence: PERSONA) -> I wouldn't bank on any one of them (the four models sit 0.88" of liquid apart).
- [minor] "The Euro and GFS are near 2.7-2.8", the ICON is higher and the GEM is well above both" :: (editorial, advisory) Names the model split the same way as the prior post (two models clustered, ICON/GEM higher, GEM well above), so the construction repeats; it also never gives the ICON or GEM figures, so the reader can't see the spread. (evidence: Model totals for the next 48 hours at Vallecito run from 3.4" on the GFS to 4.9" on the GEM, and the GEM also has well over twice the liquid the GFS does.) -> The GFS has 2.7" and the Euro 2.8" for the lake, while the ICON has 3.5" and the GEM 4.9".
- [minor] "Durango is a rain and snow mix that could go either way, with little accumulation." :: Durango is the first zone in the walk but sits at the bottom with no elevation; Bayfield and the Weminuche are skipped, and no snow line in feet is given though precipitation is possible. (evidence: Durango and the Animas Valley (6500 ft): rain/snow line -- could go either way [+100 ft vs line]) -> Durango (6,500') sits right at the rough snow line near 6,400' and falling, so it could go either way, with around 1" over the next 48 hours, mostly this evening. Bayfield (6,900') should get snow, 0.7" or so.
- [minor] "Where were you planning to be this afternoon?" :: Closer is a near-rewrite of the earlier post's 'What's your plan for the day, stay low or stay in?' (evidence: 2027-01-02 closed: What's your plan for the day, stay low or stay in?) -> Anyone rethinking a trip up the Florida Road today?

### Magistrate: REVISE

The two alert times in the brief disagree, so the draft cannot state 8am Sunday as settled fact, and the gate flagged the bare lake low and the avalanche wording. The Durango line also understates the evening snow the brief shows. The other reviewer items are advisory, though the ICON and GEM figures are cheap to add and I asked for them.

Required changes:
- NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019) until 8am Sunday. -> NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019). The NWS text says it runs until 8am Sunday, though the alert feed lists an expiry of 2:15pm today, so check the NWS page for the current end time.
- The lake's forecast is a high of 44 and a low of 18 today. -> The lake's forecast is a high of 44 and a low of 18 today (range 11-21).
- Check the CAIC zone forecast before you go anywhere near steep terrain, and don't interpret it from here. -> For avalanche conditions, see the CAIC zone forecast: https://avalanche.state.co.us/
- Durango is a rain and snow mix that could go either way, with little accumulation. -> Durango (6,500') sits right at the rough snow line near 6,400' and falling, so it could go either way, with most of the snow coming this evening and about an inch over the next 48 hours. Bayfield (6,900') should get snow, 0.7" or so over the same stretch.
- the ICON is higher and the GEM is well above both, so take that with a big grain of salt (the four models disagree by more than 0.8" of liquid) -> the ICON has 3.5" and the GEM 4.9", and the four models sit 0.88" of liquid apart, so I wouldn't bank on any one number.

## Round 2

### Draft

```
01/02/27 8:52am: Morning, it's Saturday. NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019). The NWS text says it runs until 8am Sunday, though the alert feed lists an expiry of 2:15pm today, so check the NWS page for the current end time. Durango and Bayfield are not in that zone.

At the lake and up the Florida, snow should start early this morning and peak through the afternoon, with 2.7" possible over the next 48 hours and gusts 35-45 this morning. The Euro and GFS are near 2.7-2.8", the ICON has 3.5" and the GEM 4.9", and the four models sit 0.88" of liquid apart, so I wouldn't bank on any one number. The lake's forecast is a high of 44 and a low of 18 today (range 11-21).

Two Avalanche Watches are also out for COZ019, both running until 4pm today. For avalanche conditions, see the CAIC zone forecast: https://avalanche.state.co.us/

The US-550 passes should see 7-12" at Coal Bank with gusts 55-65, and Wolf Creek 4-9", so blowing snow is the bigger problem up high. Durango (6,500') sits right at the rough snow line near 6,400' and falling, so it could go either way, with most of the snow coming this evening and about an inch over the next 48 hours. Bayfield (6,900') should get snow, 0.7" or so over the same stretch.

If you don't need to be up high today, stay low. For closures and chain law, use CDOT: https://www.cotrip.org/

Where were you planning to be this afternoon?
```

### Rule gate: review

- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret
- appears to state snow amounts beyond day 3

### Fact checker

- [major] "Two Avalanche Watches are also out for COZ019, both running until 4pm today." :: The brief issues the Avalanche Watches through NWS Denver CO, and the draft omits the issuing office and the exact issue times, so it reads as if Grand Junction issued all of them. It is also vague on which alert is which. (evidence: Avalanche Watch issued January 1 at 2:35PM MST by NWS Denver CO)
- [minor] "The US-550 passes should see 7-12" at Coal Bank with gusts 55-65, and Wolf Creek 4-9", so blowing snow is the bigger problem up high." :: Wolf Creek is on US-160, not one of the US-550 passes, so the sentence lumps it under US-550. 'Blowing snow is the bigger problem' is also an unsupported comparison. (evidence: US-160 east, Wolf Creek Pass, 10,857 ft: 4-9" of snow, gusts 45-55.) -> Coal Bank on US-550 should see 7-12" with gusts 55-65, and Wolf Creek on US-160 4-9" with gusts 45-55, so expect blowing snow up high.

### Editor

- [minor] "Where were you planning to be this afternoon?" :: (editorial, advisory) Closing question is a recycled plan-for-the-day question with a swapped clause, and the same-day published post closed on the same idea. (evidence: RECENT PUBLISHED POST: What's your plan for the day, stay low or stay in?) -> Is the weekend trip worth moving to Sunday, or are you headed out anyway?
- [minor] "If you don't need to be up high today, stay low." :: (editorial, advisory) The pivot/advice line reuses the closing question's 'stay low' construction from the earlier post, which the rulebook calls used up. (evidence: RECENT PUBLISHED POST: What's your plan for the day, stay low or stay in?) -> If the errand can wait until Sunday, the high country is the place to wait on.
- [minor] "The Euro and GFS are near 2.7-2.8", the ICON has 3.5" and the GEM 4.9", and the four models sit 0.88" of liquid apart, so I wouldn't bank on any one number." :: (editorial, advisory) Model-disagreement sentence reuses the construction of the earlier post (models listed low to high, then 'I wouldn't pin/bank on any one of them'). The 'wouldn't bank on any one' tail is the same as 'I wouldn't pin the lake's total on any one of them'. (evidence: RECENT PUBLISHED POST: Model totals for the next 48 hours at Vallecito run from 3.4" on the GFS to 4.9" on the GEM, and the GEM also has well over twice the liquid the GFS does. I wouldn't pin the lake's total on any one of them) -> The Euro and GFS are the drier pair at 2.7-2.8", while the ICON is at 3.5" and the GEM is nearly double at 4.9". If the GEM is right, the lake ends up with a lot more than the other three show.
- [minor] "Durango and Bayfield are not in that zone." :: (editorial, advisory) Reuses the construction of the earlier post's 'Durango and Bayfield (COZ022) are not under the warning' sentence. (evidence: RECENT PUBLISHED POST: Durango and Bayfield (COZ022) are not under the warning.) -> The warning stops short of town and Bayfield, which sit in COZ022.
- [minor] "Two Avalanche Watches are also out for COZ019, both running until 4pm today. For avalanche conditions, see the CAIC zone forecast: https://avalanche.state.co.us/" :: (editorial, advisory) Avalanche sentence reuses the earlier post's 'For avalanche conditions, see the CAIC zone page ... ' construction and the 'Two Avalanche Watches ... until 4pm today' structure. (evidence: RECENT PUBLISHED POST: Two Avalanche Watches for the same zone, issued by NWS Denver, run until 4pm today.) -> NWS Denver has two Avalanche Watches out for COZ019 that expire at 4pm today. The CAIC zone forecast is the place to read the danger: https://avalanche.state.co.us/
- [minor] "Durango (6,500') sits right at the rough snow line near 6,400' and falling, so it could go either way, with most of the snow coming this evening and about an inch over the next 48 hours." :: (editorial, advisory) Reuses the construction of the earlier post's 'Durango's snow comes mostly this evening' and 'rough estimate ... and falling' sentences; also a long run-on with the snow line buried instead of leading the paragraph. (evidence: RECENT PUBLISHED POST: Durango's snow comes mostly this evening and Bayfield's from midday into the evening.) -> Durango (6,500') is sitting on the rough snow line, near 6,400' and falling, so rain or snow are both possible early. Plan on the snow arriving this evening, around an inch over the next 48 hours.
- [minor] "The US-550 passes should see 7-12" at Coal Bank with gusts 55-65, and Wolf Creek 4-9", so blowing snow is the bigger problem up high." :: Pass paragraph omits Molas and Red Mountain, which close with Coal Bank as a unit, and lacks the 'forecast, not the road status' line before the CDOT link; the CDOT link is split into a later paragraph after unrelated advice. (evidence: Coal Bank Pass, 10,640 ft: 7-12" of snow, gusts 55-65
    Molas Pass, 10,910 ft: 3-7" of snow, gusts 50-60
    Red Mountain Pass, 11,018 ft: 4-7" of snow, gusts 55-65) -> On US-550, Coal Bank, Molas and Red Mountain are forecast for 3-12" with gusts 50-65, and Wolf Creek on US-160 for 4-9" with gusts 45-55, so blowing snow is the bigger problem up high. That's the forecast, not the road status. Closures and chain law are at https://www.cotrip.org/
- [minor] "Bayfield (6,900') should get snow, 0.7" or so over the same stretch." :: Zone walk skips the high Weminuche and gives no snow total there despite a Warning covering it; a reader in the high country gets nothing. (evidence: The high Weminuche (10500 ft, zone COZ019):
    next 48h totals: 3.99in snow, 0.57in liquid) -> Bayfield (6,900') should get snow, around 0.7" over the same stretch. The high Weminuche (10,000'+) is the big total at roughly 4" with gusts 40-50 this morning.

### Magistrate: REVISE

The facts are supported by the brief (model totals, lake high/low, snow line, pass forecasts, alert expiry hedge). Two edits are needed: attribute the Avalanche Watches to NWS Denver as the brief does, and fix the Wolf Creek/US-550 lumping while stating that it is forecast, not road status. The gate flags are acceptable: the Winter Storm Warning is correctly reported, avalanche is only linked to CAIC, and the post gives no snow amounts beyond day 3 (its 48-hour totals end on 01/03 and the Monday system is not quoted).

Required changes:
- "Two Avalanche Watches are also out for COZ019, both running until 4pm today." -> "NWS Denver has two Avalanche Watches out for COZ019, both running until 4pm today."
- "The US-550 passes should see 7-12" at Coal Bank with gusts 55-65, and Wolf Creek 4-9", so blowing snow is the bigger problem up high." -> "Coal Bank on US-550 should see 7-12" with gusts 55-65, and Wolf Creek on US-160 4-9" with gusts 45-55, so expect blowing snow up high. That's the forecast, not the road status."

Dismissed:
- "Bayfield (6,900') should get snow, 0.7" or so over the same stretch.": The editor's demand to add a high Weminuche total is a completeness preference, not a fact error; the draft's zone walk is not wrong without it, and Weminuche snow is supported by the brief but not required.
- "Where were you planning to be this afternoon?": Closing-question reuse is advisory under the relaxed editorial policy and never blocks approval.
- "Durango (6,500') sits right at the rough snow line near 6,400' and falling, so it could go either way, with most of the snow coming this evening and about an inch over the next 48 hours.": Construction overlap with a prior post is advisory only; the facts (0.99in of the 1.1in falls 18:00-23:00, snow line 6400 falling) match the brief.

## Round 3

### Draft

```
01/02/27 8:52am: Morning, it's Saturday. NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019). The NWS text says it runs until 8am Sunday, though the alert feed lists an expiry of 2:15pm today, so check the NWS page for the current end time. Durango and Bayfield are not in that zone.

At the lake and up the Florida, snow should start early this morning and peak through the afternoon, with 2.7" possible over the next 48 hours and gusts 35-45 this morning. The Euro and GFS are near 2.7-2.8", the ICON has 3.5" and the GEM 4.9", and the four models sit 0.88" of liquid apart, so I wouldn't bank on any one number. The lake's forecast is a high of 44 and a low of 18 today (range 11-21).

NWS Denver has two Avalanche Watches out for COZ019, both running until 4pm today. For avalanche conditions, see the CAIC zone forecast: https://avalanche.state.co.us/

Coal Bank on US-550 should see 7-12" with gusts 55-65, and Wolf Creek on US-160 4-9" with gusts 45-55, so expect blowing snow up high. That's the forecast, not the road status. Durango (6,500') sits right at the rough snow line near 6,400' and falling, so it could go either way, with most of the snow coming this evening and about an inch over the next 48 hours. Bayfield (6,900') should get snow, 0.7" or so over the same stretch.

If you don't need to be up high today, stay low. For closures and chain law, use CDOT: https://www.cotrip.org/

Where were you planning to be this afternoon?
```

### Rule gate: review

- active life-safety alert(s): ['Winter Storm Warning']
- mentions avalanche conditions -- link CAIC, never interpret
- appears to state snow amounts beyond day 3

### Fact checker

- [major] "Where were you planning to be this afternoon?" :: The closing question is nearly the same construction as the banned closer 'What's your plan for the day, stay low or stay in?' (a plan-for-the-day question), violating the new-closer-every-day rule. (evidence: 2027-01-02 closed: What's your plan for the day, stay low or stay in?) -> Who's got a reason to head up toward the Florida or the passes today?
- [minor] "Morning, it's Saturday. NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019)." :: The opener reuses the same construction as the forbidden 2027-01-02 opener, including the leading 'Morning, it's Saturday. NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019)'. (evidence: 2027-01-02 opened: Morning, it's Saturday. NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019), in effect ) -> Saturday brings a Winter Storm Warning for Vallecito and the Florida (zone COZ019), with the snow starting early this morning.

### Editor

- [minor] "Where were you planning to be this afternoon?" :: (editorial, advisory) The closing question reuses the build of the same-day earlier post's closer (a 'what's your plan / where are you' check-in about the day's activity), just reworded. (evidence: PERSONA) -> Who's got a reason to be up the Florida today, and what's the plan if it gets nasty?
- [minor] "If you don't need to be up high today, stay low." :: (editorial, advisory) Reuses the construction of the earlier published post's closing question ('stay low or stay in'), which is a retired pivot/closer pairing, and reads as a directive. (evidence: PERSONA) -> Fold the timing into the forecast instead, for example: the heaviest snow at the lake comes from mid-morning through the afternoon, so that's the stretch to avoid the drive if you can.
- [minor] "The Euro and GFS are near 2.7-2.8", the ICON has 3.5" and the GEM 4.9", and the four models sit 0.88" of liquid apart, so I wouldn't bank on any one number." :: (editorial, advisory) Model-disagreement sentence has the same construction as the earlier post's 'run from 3.4" on the GFS to 4.9" on the GEM... I wouldn't pin the lake's total on any one of them'. Each sentence names the models' totals, then closes 'I wouldn't bank/pin ... on any one'. (evidence: PERSONA) -> The GEM is the wet outlier at 4.9" against 2.7" from the GFS, with the Euro and ICON between them, so the lake's total has real room to move either way.
- [minor] "Durango and Bayfield are not in that zone." :: (editorial, advisory) Near-duplicate of the earlier post's 'Durango and Bayfield (COZ022) are not under the warning.' Same construction, words swapped. (evidence: PERSONA) -> Durango and Bayfield sit in the other zone, COZ022, with no warning out for it.
- [minor] "NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019)." :: (editorial, advisory) Opener reuses the construction of the earlier published post's opener ('NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019), in effect...'), which is now used up. (evidence: PERSONA) -> Open with what changed or the zone: 'Morning, it's Saturday. Vallecito and the Florida are in for the heavy end of this storm, and the Winter Storm Warning for COZ019 is from NWS Grand Junction.'
- [minor] "and gusts 35-45 this morning" :: The 35-45 figure is only the 6am-11am window, so it undersells the afternoon gusts (25-35) and the overall picture; this is the only gust given for the lake. (evidence: Vallecito and the Florida (7650 ft, zone COZ019): 2027-01-02T06:00 -> 2027-01-02T11:00: snow 1.3in, liquid 0.18in, gusts 35-45mph, pop 92%)
- [minor] "Durango (6,500') sits right at the rough snow line near 6,400' and falling, so it could go either way, with most of the snow coming this evening and about an inch over the next 48 hours." :: Long run-on sentence, 'about an inch' is a soft point value, and the Durango and Bayfield paragraphs are mashed together with the pass paragraph, breaking the one-zone-per-paragraph, zones-in-order walk (passes sit before Durango/Bayfield). (evidence: PERSONA) -> Split it by zone and reorder: Durango (6,500'), then Bayfield (6,900'), then the lake, then the passes, with Durango at 1" or so over the next 48 hours.

### Magistrate: APPROVE

Every fact checks against the brief: the stamp date is 01/02/27 and Saturday is correct. Lake high 44 and low 18 with range 11-21 are quoted as given. The 2.7in total, the model spread (Euro 2.81, GFS 2.7, ICON 3.53, GEM 4.91, 0.88in liquid), the pass amounts and gusts, and the Durango/Bayfield snow-line language all match. The post never states a road condition, sends readers to CDOT, links CAIC without interpreting, and flags the warning-expiry discrepancy honestly. The gate flags are acceptable: the warning is correctly scoped, the avalanche line only links CAIC, and the 'beyond day 3' flag is a false positive since all amounts are within 48 hours.Advisory phrasing and reuse notes do not block.

Dismissed:
- "Where were you planning to be this afternoon?": The editorial policy is relaxed, so opener, closer and phrasing reuse are advisory and never block approval. The closer is not a banned sentence verbatim, and no fact or safety issue is involved.
- "Morning, it's Saturday. NWS Grand Junction has a Winter Storm Warning out for Vallecito and up (zone COZ019).": Opener reuse is advisory under the relaxed policy. The sentence is factually supported by the brief (warning for COZ019, Vallecito and up), so it does not block.

