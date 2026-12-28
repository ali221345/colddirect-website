# Cold Direct GSC daily report

- Generated: 28 December 2026
- Property: `https://www.colddirect.co.uk/`
- Intended last 28 days: 30 November 2026 – 27 December 2026 (end date = yesterday)
- Intended previous 28 days: 2 November 2026 – 29 November 2026
- Search Console is usually 2–3 days behind. Complete days for a live pull would typically end around 25 December 2026.
- **Status: live 28-day Search Analytics were not pulled in this run. No click, impression, CTR or position figures are invented below.**

## Property confirmation

The URL-prefix property `https://www.colddirect.co.uk/` exists and is reachable by the project’s Search Console service account.

Evidence from this run (read-only; no indexing requested):

- GitHub Actions **GSC Weekly Sync** run [50815426971](https://github.com/ali221345/colddirect-website/actions/runs/50815426971) on 21 December 2026 completed successfully. It remains the latest weekly run as of 09:01 UTC on 28 December 2026.
- Today’s scheduled weekly (cron `0 6 * * 1`) has **not** appeared yet. On this public repository the Monday job historically starts in the afternoon UTC, not at 06:00.
- That job’s weekly SEO report listed **Property:** `https://www.colddirect.co.uk/`.
- Sitemap PUT for `https://www.colddirect.co.uk/sitemap.xml` returned HTTP 204.
- URL Inspection on core money pages returned PASS / Submitted and indexed (homepage, fridge, freezer, commercial fridge, commercial freezer, cold room, and the other core hubs).

This daily reporter could not call Search Analytics itself.

## Why live 28-day data is missing

This Cursor automation environment has:

- no Google Search Console MCP (site list, search analytics, URL inspect, sitemaps)
- no `GSC_CREDENTIALS_JSON` or `GOOGLE_APPLICATION_CREDENTIALS`
- no local service-account key file (those paths are gitignored and are not present on this VM)

The weekly workflow can still query Search Console because GitHub Actions supplies `secrets.GSC_CREDENTIALS_JSON`. That secret is not injected into this daily automation.

Until credentials or a Search Console MCP are available here, this job must stop rather than fabricate 28-day tables.

## Site totals vs previous period

| Metric | Last 28 days | Previous 28 days | Change |
|---|---:|---:|---|
| Clicks | no data | no data | — |
| Impressions | no data | no data | — |
| CTR | no data | no data | — |
| Average position | no data | no data | — |

Requested but not retrieved: totals (no dimensions); top 25 queries by clicks; top 25 pages by clicks; top 25 queries by impressions; country and device splits (row limit 20).

## Top queries and top pages

**Top 25 queries by clicks:** no data.

**Top 25 queries by impressions:** no data.

**Top 25 pages by clicks:** no data.

**Country / device:** no data.

**Watch queries** (`cold room repair london`, `commercial fridge repair london`, `fridge repair london`, `freezer repair london`, `commercial freezer repair london`): no 28-day rows.

**Watch pages** (homepage, cold-room repairs, `fridge-repair-london`, `freezer-repair-london`, `commercial-fridge-repair-london`, `commercial-freezer-repair-london`): no 28-day rows.

**High-impression, low-CTR queries** (impressions > 300, CTR < 2%): not evaluated.

## Last confirmed GSC access (7-day weekly snapshot — not this report’s windows)

Do **not** treat the figures below as last-28 vs previous-28 totals. They are the latest complete weekly Search Analytics the project actually pulled, from GSC Weekly Sync on 21 December 2026.

- Window: **13–19 December 2026** vs **6–12 December 2026**
- Sitewide: 5 clicks (unchanged), 6,981 impressions (−557 / −7%), CTR 0.07%, average position 49.9
- Nine core money pages together: 2 clicks
- Cellar hub `/cellar-cooler-repair-london/`: 2 clicks / 135 impressions / 1.48% CTR / pos 29.5
- Homepage: 1 click / 1,902 impressions / 0.05% CTR / pos 48.7; #1 query `commercial fridge repair london` (1 click / 18 impressions)
- Exact `commercial fridge repair london`: 1 click / 31 impressions / 3.23% CTR / pos 30.2
- Exact `cold room repair london`: 0 clicks / 5 impressions / pos 11.6 (strike-distance; landing page reported as homepage)
- Exact `fridge repair london` / `freezer repair london` / `commercial freezer repair london`: no clicks in that 7-day window (family impressions 74 / 42 / 54)

Christmas-week commercial demand is a likely seasonal factor. That is not a 28-day conclusion.

Source: [GSC Weekly Sync run 50815426971](https://github.com/ali221345/colddirect-website/actions/runs/50815426971).

## Movers and risks

- **Blocker:** this daily job cannot query Search Analytics, so 28-day movers, CTR risks and watch-query deltas are unknown.
- **Property is live:** weekly job on 21 December confirmed `https://www.colddirect.co.uk/` and indexed core money URLs.
- **Today’s weekly is still pending:** as of 09:01 UTC on Monday 28 December, GSC Weekly Sync has not started. When it does, it will be 7-day only and still not a substitute for the 28-day tables this job is meant to fill.
- **Risk (weekly, not 28-day):** sitewide clicks were only 5 in 13–19 December, versus hundreds in the last committed daily report (21 September 2026). Needs a fresh 28-day pull before treating that as a collapse versus a short Christmas window.
- **Risk (weekly, not 28-day):** average position ~50 and homepage CTR 0.05% in that week; money queries are not converting on their canonical URLs.
- **Risk (weekly, not 28-day):** `cold room repair london` still strike-distance (pos 11.6) with clicks landing on `/` rather than the cold-room hub.
- **Opportunity (weekly, not 28-day):** `cellar cooling london` pos 11.6 / 24 impressions on `/cellar-cooler-repair-london/`.
- **Do not use** the September daily tables (662 clicks / 66,661 impressions) as current performance.

## Recommended next actions for SEO work (no HTML edits in this run)

1. **Unblock this reporter:** inject the existing GitHub secret `GSC_CREDENTIALS_JSON` (or `GOOGLE_APPLICATION_CREDENTIALS`) into the Cursor Daily GSC report automation environment, or attach a Search Console MCP. Re-run this job; it should then fill the 28-day tables.
2. **Do not rewrite titles, H1s or money-page copy** until a live 28-day vs previous-28 comparison exists. Christmas-week 7-day clicks are too small to steer on-page changes.
3. **SEO Writer (after a real 28-day pull):** check whether `cold room repair london` and `commercial fridge repair london` still land on the homepage instead of `/cold-room-repair-london/` and `/commercial-fridge-repair-london/`.
4. **Indexer:** do not request indexing from this report. Core money URLs were already PASS on 21 December.
5. **Fallback:** read today’s GSC Weekly Sync Step Summary once GitHub starts the Monday job (historically afternoon UTC on this public repo). That remains 7-day data, not last-28 vs previous-28.

## Chat summary

**Totals:** no live 28-day Search Analytics in this run. Property `https://www.colddirect.co.uk/` confirmed. Last weekly snapshot (13–19 Dec): 5 clicks, 6,981 impressions, 0.07% CTR, pos 49.9.

**3 biggest wins:** (1) Property exists and weekly API access still worked on 21 December. (2) Core money URLs inspected as indexed on 21 December. (3) Cellar hub produced the only money-page clicks in that weekly window (2 clicks).

**3 biggest risks:** (1) This daily automation has no Search Console credentials, so 28-day movers are unknown. (2) Weekly clicks were 5, with homepage CTR 0.05% — unverified against a 28-day window. (3) Watch queries are not measurable here; last weekly data showed cold-room and fridge money queries largely clickless on their canonical pages.
