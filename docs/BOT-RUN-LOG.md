# Daily run review log

The memory of the daily run-review agent. It reads this file first every day,
appends one dated entry, and keeps the "Known causes" and "Open" sections current.
Newest entry on top. Keep each entry under about 15 lines; this file is public.

## How to measure a day (Denver date D)

- **Afternoon card posted?** `state/post_history.json`: a `slot: afternoon`,
  `post_type: daily` entry whose `posted_at` converts to D in America/Denver.
  An open `[miss] no afternoon conditions post for D` issue means no.
- **Morning forecast published?** `site/weather/feed.json` has `forDate == D`,
  `postType == school_call`. `state/post_ledger.json[D].school_call.note` is
  `pass`, `review` or `block`. Why it held: `state/panel/D-school_call.md`.
- **Forecast on Facebook?** `post_ledger.json[D]` has an `fb:school_call` flag.
  The forecast run log says `not in WX_FB_AUTO_SLOTS` when auto-posting is off.
- **Did the schedule fire?** `gh api repos/GoVallecito/govallecito-bot/actions/workflows/<wf>/runs`
  with `created=D`; compare `event` (schedule vs workflow_dispatch) and times.

## Known causes (ranked by how often they hit)

1. **GitHub drops scheduled runs.** `daily-post.yml` asks for 24 runs a day and got
   1-6 in December; on 10 of 22 days none landed in the 14:00-17:59 window.
   Fix: Cloudflare trigger dispatches it at local 14-17 (PR #230, live after
   `wrangler deploy`).
2. **Review panel never converges.** 12 of 21 mornings held Dec 3-23. Final-round
   auto-patch spliced advisory rewrites, landed the ruling last, ignored
   dismissals (PR #231). Writer repeats: stretching past the 48-hour window,
   comparing bands, range wording, low-temp timing, alert end times, invented
   frost/truck/window details.
3. **Forecast never reaches Facebook.** `WX_FB_AUTO_SLOTS` is empty, and
   `facebook-post.yml` (manual) has never been run, so approved forecasts go to
   the website only. Owner setting.

## Open (needs the owner)

- Deploy the trigger worker after PR #230 merges: `cd trigger && wrangler deploy`.
- Set repo variable `WX_FB_AUTO_SLOTS` to `school_call` if approved forecasts
  should post to the Page automatically.
- 48 stale drafts sit in `site/weather/_pending/` (dates already passed; they can
  never publish). The [held] issue #223 says to delete them.

## Entries

### 2026-12-23 (baseline, by hand)
- Dec 1-22 afternoon cards: 12 of 22 posted. Missed Dec 1, 2, 3, 6, 10, 12, 13, 14, 15, 21.
- Dec 3-23 morning forecasts: 9 of 21 published (site only, none to Facebook).
- Every workflow run was green; none of this shows up as a failure.
- Opened PR #230 (afternoon dispatch) and PR #231 (panel convergence, writer rules).
