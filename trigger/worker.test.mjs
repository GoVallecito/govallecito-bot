import W, { decide, hasPostFor, denverParts, jobFor, HEALTH_CRON, HEALTH_WORKFLOW,
  cardDue, hasCardFor, CARD_WORKFLOW, CARD_INPUTS } from "./morning-trigger.js";
import { readFileSync } from "node:fs";
let fail = 0;
const t = (l, g, w) => { const ok = g === w; if (!ok) fail++; console.log(`${ok ? "ok  " : "FAIL"} ${l}: got ${JSON.stringify(g)}${ok ? "" : ` want ${JSON.stringify(w)}`}`); };
const at = s => new Date(s);

console.log("-- scheduling, MDT --");
t("11Z -> local 05 attempt", decide(at("2026-09-30T11:00:00Z")).action, "attempt");
t("12Z -> local 06 attempt", decide(at("2026-09-30T12:00:00Z")).action, "attempt");
t("13Z -> local 07 attempt", decide(at("2026-09-30T13:00:00Z")).action, "attempt");
t("14Z -> local 08 attempt", decide(at("2026-09-30T14:00:00Z")).action, "attempt");
t("15Z -> local 09 watchdog", decide(at("2026-09-30T15:00:00Z")).action, "watchdog");
t("16Z -> local 10 skip", decide(at("2026-09-30T16:00:00Z")).action, "skip");
t("10Z -> local 04 skip", decide(at("2026-09-30T10:00:00Z")).action, "skip");

console.log("-- scheduling, MST --");
t("11Z -> local 04 skip", decide(at("2026-11-10T11:00:00Z")).action, "skip");
t("12Z -> local 05 attempt", decide(at("2026-11-10T12:00:00Z")).action, "attempt");
t("15Z -> local 08 attempt", decide(at("2026-11-10T15:00:00Z")).action, "attempt");
t("16Z -> local 09 watchdog", decide(at("2026-11-10T16:00:00Z")).action, "watchdog");

console.log("-- DST transition days --");
t("2026-11-01 12Z is local 05", denverParts(at("2026-11-01T12:00:00Z")).hour, 5);
t("2027-03-14 11Z is local 05", denverParts(at("2027-03-14T11:00:00Z")).hour, 5);

console.log("-- invariants --");
for (const [label, day] of [["MDT", "2026-09-30"], ["MST", "2026-11-10"]]) {
  const hrs = [11, 12, 13, 14, 15, 16];
  const acts = hrs.map(h => decide(at(`${day}T${String(h).padStart(2, "0")}:00:00Z`)));
  t(`${label} attempts/day`, acts.filter(a => a.action === "attempt").length, 4);
  t(`${label} watchdogs/day`, acts.filter(a => a.action === "watchdog").length, 1);
  t(`${label} never attempts at/after local noon`,
    acts.some(a => a.action === "attempt" && a.hour >= 12), false);
  t(`${label} never attempts before local 05`,
    acts.some(a => a.action === "attempt" && a.hour < 5), false);
}

console.log("-- feed check, against the real live feed --");
const feed = JSON.parse(readFileSync(process.argv[2], "utf8"));
t("finds the real 09-27 post", hasPostFor(feed, "2026-09-27"), true);
t("no post for the silent 09-28", hasPostFor(feed, "2026-09-28"), false);
t("no post for the silent 09-29", hasPostFor(feed, "2026-09-29"), false);
t("empty object is safe", hasPostFor({}, "2026-09-29"), false);
t("null is safe", hasPostFor(null, "2026-09-29"), false);
t("an evening post does not satisfy the morning",
  hasPostFor({ posts: [{ forDate: "2026-09-30", postType: "evening" }] }, "2026-09-30"), false);

console.log("-- hourly health dispatch --");
t("the health cron routes to the health job", jobFor("7 * * * *"), "health");
t("the morning cron still routes to the morning job", jobFor("0 11-16 * * *"), "morning");
t("an unknown or missing cron falls back to the morning job", jobFor(undefined), "morning");
t("HEALTH_CRON matches wrangler.toml", readFileSync(new URL("./wrangler.toml", import.meta.url), "utf8").includes(`"${HEALTH_CRON}"`), true);
{
  const calls = [];
  const realFetch = globalThis.fetch;
  globalThis.fetch = async (url, opts) => { calls.push({ url, body: opts && opts.body }); return { status: 204, text: async () => "" }; };
  try { await W.scheduled({ cron: HEALTH_CRON, scheduledTime: Date.parse("2026-10-14T12:07:00Z") }, { GITHUB_TOKEN: "x", HEALTHCHECK_URL: "https://hc.example/abc" }); }
  finally { globalThis.fetch = realFetch; }
  t("health firing makes exactly one request", calls.length, 1);
  t("...to the system-health dispatch endpoint", calls[0] && calls[0].url.endsWith(`/actions/workflows/${HEALTH_WORKFLOW}/dispatches`), true);
  t("...with no inputs", calls[0] && JSON.parse(calls[0].body).inputs && Object.keys(JSON.parse(calls[0].body).inputs).length, 0);
  t("...and never pings the morning healthcheck", calls.some(c => String(c.url).startsWith("https://hc.example")), false);
}

console.log("-- module shape --");
t("exports scheduled()", typeof W.scheduled, "function");
t("exports fetch()", typeof W.fetch, "function");

console.log("-- afternoon conditions card (daily-post.yml) --");
t("MST 21Z is local 14, card due", cardDue(at("2026-12-23T21:07:00Z")).due, true);
t("MST 00Z is local 17, card due", cardDue(at("2026-12-24T00:07:00Z")).due, true);
t("MST 01Z is local 18, window closed", cardDue(at("2026-12-24T01:07:00Z")).due, false);
t("MST 20Z is local 13, too early", cardDue(at("2026-12-23T20:07:00Z")).due, false);
t("MDT 20Z is local 14, card due", cardDue(at("2026-07-15T20:07:00Z")).due, true);
t("MDT 23Z is local 17, card due", cardDue(at("2026-07-15T23:07:00Z")).due, true);
for (const [label, day] of [["MDT", "2026-07-15"], ["MST", "2026-12-23"]]) {
  let n = 0;
  for (let h = 0; h < 48; h++) if (cardDue(new Date(Date.parse(`${day}T00:07:00Z`) + h * 3600e3)).due) n++;
  t(`${label}: four card attempts per local day`, n / 2, 4);
}
t("dry_run is inherited, never forced live", CARD_INPUTS.dry_run, "inherit");
t("force_slot is empty (window + ledger apply)", CARD_INPUTS.force_slot, "");
t("daily-post.yml accepts the inherit option",
  readFileSync(new URL("../.github/workflows/daily-post.yml", import.meta.url), "utf8").includes('- "inherit"'), true);
{
  const h = { posts: [
    { slot: "afternoon", post_type: "daily", posted_at: "2026-12-23T00:01:25+00:00" },   // local Dec 22 17:01
    { slot: "afternoon", post_type: "emergency", posted_at: "2026-12-23T22:00:00+00:00" },
  ] };
  t("a card posted 5pm Dec 22 local counts for Dec 22", hasCardFor(h, "2026-12-22"), true);
  t("...and not for Dec 23 (UTC date is not the local date)", hasCardFor(h, "2026-12-23"), false);
  t("an emergency post is not the daily card", hasCardFor({ posts: [h.posts[1]] }, "2026-12-23"), false);
  t("empty and null history are safe", hasCardFor({}, "2026-12-23") || hasCardFor(null, "2026-12-23"), false);
}
async function fire(whenIso, historyBody, dispatchStatus = 204) {
  const calls = [];
  const realFetch = globalThis.fetch;
  globalThis.fetch = async (url, opts) => {
    calls.push({ url: String(url), body: opts && opts.body });
    if (String(url).includes("post_history.json")) {
      if (historyBody === null) return { ok: false, status: 500, json: async () => ({}) };
      return { ok: true, status: 200, json: async () => historyBody };
    }
    if (String(url).includes(`/workflows/${CARD_WORKFLOW}/`)) return { status: dispatchStatus, text: async () => "nope" };
    return { status: 204, text: async () => "" };
  };
  let threw = false;
  try { await W.scheduled({ cron: HEALTH_CRON, scheduledTime: Date.parse(whenIso) }, { GITHUB_TOKEN: "x" }); }
  catch { threw = true; }
  finally { globalThis.fetch = realFetch; }
  return { calls, threw };
}
{
  const r = await fire("2026-12-23T21:07:00Z", { posts: [] });
  const card = r.calls.filter(c => c.url.includes(`/workflows/${CARD_WORKFLOW}/dispatches`));
  t("in the window with no card yet: one card dispatch", card.length, 1);
  t("...with the inherit inputs", card[0] && JSON.parse(card[0].body).inputs.dry_run, "inherit");
  t("...and the health dispatch still happens", r.calls.some(c => c.url.endsWith(`/workflows/${HEALTH_WORKFLOW}/dispatches`)), true);
}
{
  const r = await fire("2026-12-23T22:07:00Z", { posts: [{ slot: "afternoon", posted_at: "2026-12-23T21:44:00Z" }] });
  t("card already up today: no card dispatch", r.calls.some(c => c.url.includes(CARD_WORKFLOW)), false);
}
{
  const r = await fire("2026-12-23T21:07:00Z", null);
  t("history unreadable: dispatch anyway", r.calls.some(c => c.url.includes(`/workflows/${CARD_WORKFLOW}/dispatches`)), true);
}
{
  const r = await fire("2026-12-23T21:07:00Z", { posts: [] }, 404);
  t("a failed card dispatch does not stop the health dispatch", r.calls.some(c => c.url.endsWith(`/workflows/${HEALTH_WORKFLOW}/dispatches`)), true);
  t("...and does not throw", r.threw, false);
}
{
  const r = await fire("2026-12-23T16:07:00Z", { posts: [] });
  t("outside the window: no history read, no card dispatch", r.calls.some(c => c.url.includes("post_history") || c.url.includes(CARD_WORKFLOW)), false);
}

console.log(fail ? `\n${fail} FAILED` : "\nALL PASS");
process.exit(fail ? 1 : 0);
