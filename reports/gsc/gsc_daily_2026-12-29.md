# Cold Direct GSC daily report

- Generated: 29 December 2026 (09:00 UTC cron)
- Property: `https://www.colddirect.co.uk/` — **confirmed** (live Search Analytics + URL Inspection via GitHub Actions **GSC Weekly Sync** run [52322873752](https://github.com/ali221345/colddirect-website/actions/runs/52322873752), job 161821792360, 28 December 2026 15:10–15:14 UTC, conclusion **success**)
- Intended last 28 days: 1 December 2026 – 28 December 2026 (end date = yesterday)
- Intended previous 28 days: 3 November 2026 – 30 November 2026
- Search Console is usually **2–3 days behind**. Even with credentials, 27–28 December would likely still be incomplete.

## 28-day Search Console pull — unavailable

This Cursor automation VM has **no Search Console MCP** and **no `GSC_CREDENTIALS_JSON`** (env length 0; no `gsc-oauth.json` / `GOOGLE_APPLICATION_CREDENTIALS`). The 28-day query (totals, top 25 queries by clicks, top 25 pages by clicks, top 25 queries by impressions, country and device splits) **was not run**.

**No 28-day clicks, impressions, CTR, or average-position figures are reported below.** September 2026 numbers in the previous `GSC-DAILY-REPORT.md` and git `gsc_report.csv` (window 25 September – 22 October 2026) are stale and must not be treated as current.

The only **live** Search Analytics available today is the weekly job’s complete 7-day windows (not 28 days; no country/device dimensions). That is quoted in the next section, with source.

To restore the full daily 28-day tables, bind the existing GitHub secret `GSC_CREDENTIALS_JSON` into this automation’s environment (or add a Search Console MCP). Do not invent numbers in the meantime.

## Site totals vs previous period (7-day live substitute — not 28 days)

Source: `tools/gsc_weekly_report.py` on 28 December 2026, property `https://www.colddirect.co.uk/`, data lag respected (window ends on the newest complete day).

| Metric | This week (20–26 Dec 2026) | Previous week (13–19 Dec 2026) | Change |
|---|---:|---:|---:|
| Clicks | 9 | 5 | +4 (+80%) |
| Impressions | 6,646 | 6,981 | −335 (−5%) |
| CTR | 0.14% | 0.07% | +0.06 pp |
| Average position | 55.0 | 49.9 | +5.1 (worse) |

28-day totals: **not available**.

## Country and device

**Not available.** The weekly Search Analytics pull does not request `country` or `device` dimensions. A 28-day split (row limit 20) needs credentials on this job.

## Top 25 queries by clicks (this week 20–26 Dec — live)

Weekly job sorts by clicks, then impressions. This is **not** a 28-day table.

| # | Query | Clicks | Impr | CTR | Pos | Pos. WoW |
|---|---|---:|---:|---:|---:|---|
| 1 | cold direct | 2 | 3 | 66.67% | 1.3 | improved 3.2 |
| 2 | commercial fridge repair london | 1 | 41 | 2.44% | 35.5 | worse 5.3 |
| 3 | ice cream machine repair | 1 | 15 | 6.67% | 27.1 | worse 2.9 |
| 4 | cooler repair service near me | 1 | 1 | 100.00% | 1.0 | n/a |
| 5 | foster fridge repair | 1 | 1 | 100.00% | 1.0 | improved 9.2 |
| 6 | commercial refrigeration service | 0 | 207 | 0.00% | 67.9 | worse 2.2 |
| 7 | commercial refrigeration repair | 0 | 203 | 0.00% | 65.4 | worse 1.7 |
| 8 | refrigeration repair london | 0 | 191 | 0.00% | 62.0 | improved 0.4 |
| 9 | commercial refrigeration london | 0 | 177 | 0.00% | 64.4 | worse 3.6 |
| 10 | cold room repairs | 0 | 136 | 0.00% | 46.2 | improved 0.9 |
| 11 | catering fridge freezer breakdown | 0 | 128 | 0.00% | 69.8 | worse 4.5 |
| 12 | commercial freezer breakdown | 0 | 116 | 0.00% | 74.4 | worse 4.9 |
| 13 | commercial refrigerator service | 0 | 106 | 0.00% | 61.8 | worse 1.6 |
| 14 | refrigeration repairs | 0 | 106 | 0.00% | 66.6 | worse 7.3 |
| 15 | commercial chiller repair | 0 | 101 | 0.00% | 64.1 | worse 1.8 |
| 16 | refrigeration repair | 0 | 100 | 0.00% | 65.3 | worse 4.0 |
| 17 | commercial refrigeration repairs | 0 | 83 | 0.00% | 74.5 | worse 10.9 |
| 18 | commercial refrigerator repair near me | 0 | 83 | 0.00% | 58.8 | worse 6.1 |
| 19 | catering refrigeration breakdown | 0 | 82 | 0.00% | 76.2 | improved 0.8 |
| 20 | refrigeration service support | 0 | 81 | 0.00% | 72.8 | worse 0.6 |
| 21 | commercial chiller service | 0 | 75 | 0.00% | 65.1 | improved 4.4 |
| 22 | commercial refrigeration services | 0 | 70 | 0.00% | 72.3 | worse 0.9 |
| 23 | refrigerator repairs london | 0 | 64 | 0.00% | 67.4 | worse 19.8 |
| 24 | commercial fridge repair | 0 | 63 | 0.00% | 40.1 | improved 14.1 |
| 25 | commercial refrigeration maintenance | 0 | 63 | 0.00% | 65.7 | worse 13.3 |

## Top 25 queries by impressions

Same 7-day list as above for rows 6–25 (highest impressions this week, all 0 clicks). No query in this complete week had more than 207 impressions. **28-day impression ranking: not available.**

## Top pages by clicks (money-page table from the weekly job — not a sitewide top 25)

The weekly report does not return a sitewide top-25 pages query. Live figures below are homepage + 9 money hubs + Enfield for 20–26 December 2026.

| Page | Clicks (WoW) | Impr (WoW) | CTR | Pos (WoW) | #1 query this week |
|---|---|---|---:|---|---|
| Homepage `/` | 4 (+3, +300%) | 1,493 (−409, −22%) | 0.27% | 50.4 (worse 1.7) | commercial fridge repair london — 1 clk / 25 impr |
| `/fridge-repair-london/` | 0 | 134 (+27, +25%) | 0.00% | 64.7 (worse 6.1) | refrigeration repair london — 0 / 34 |
| `/freezer-repair-london/` | 0 | 32 (−35, −52%) | 0.00% | 65.7 (better 4.3) | freezer repair london — 0 / 23 |
| `/commercial-fridge-repair-london/` | 0 | 12 (−18, −60%) | 0.00% | 35.9 (better 37.8) | smeg fridge freezer control panel — 0 / 1 |
| `/commercial-freezer-repair-london/` | 0 | 4 (−6, −60%) | 0.00% | 51.5 (better 10.5) | commercial freezer breakdown — 0 / 4 (prev. week) |
| `/cold-room-repair-london/` | 0 | 219 (+8, +4%) | 0.00% | 28.1 (better 7.4) | cold room repairs — 0 / 52 |
| `/catering-repair-london/` | 0 | 160 (+57, +55%) | 0.00% | 71.6 (better 2.2) | catering fridge freezer breakdown — 0 / 41 |
| `/commercial-appliances-repair-london/` | 0 | 286 (−76, −21%) | 0.00% | 73.5 (better 0.3) | catering refrigeration breakdown — 0 / 37 |
| `/air-conditioning-repair-london/` | 0 | 257 (+57, +28%) | 0.00% | 53.1 (better 6.2) | commercial air con repair — 0 / 36 |
| `/cellar-cooler-repair-london/` | 0 (−2, −100%) | 117 (−18, −13%) | 0.00% | 36.5 (worse 7.1) | cellar repair — 0 / 27 |
| `/commercial-fridge-repair-enfield/` | 0 | 12 (−2, −14%) | 0.00% | 33.1 (better 2.8) | commercial refrigerator repair near me — 0 / 5 |

The nine core money pages together: **0 clicks** (was 2 the previous week; cellar cooler lost those two).

## Watch queries (7-day live; 28-day not available)

| Query | Clicks | Impr | CTR | Pos | Notes (20–26 Dec) |
|---|---:|---:|---:|---:|---|
| cold room repair london | 0 | 5 | 0.00% | 12.4 | Best landing: `/cold-room-repair-london/`. Family: 0 clicks / 7 impr / pos 11.1 |
| commercial fridge repair london | 1 | 41 | 2.44% | 35.5 | Exact-query click landed on **homepage** (1 / 25), not the dedicated URL (0 / 12, pos 35.9). Family: 1 / 91 / pos 34.1 |
| fridge repair london | 0 | — | — | — | Exact not in top 25. Dedicated page 0 clicks / 134 impr / pos 64.7. Family: 0 / 45 / pos 30.8 |
| freezer repair london | 0 | 23* | 0.00% | — | Dedicated page #1 query 0 / 23. Family: 0 / 41 / pos 28.5 |
| commercial freezer repair london | 0 | — | — | — | Exact not in top 25. Dedicated page 0 / 4 / pos 51.5. Family: 0 / 45 / pos 46.0 |

\*23 impressions is the dedicated-page #1-query figure from the weekly money-page table, not a sitewide exact-query row.

## Watch pages (7-day live)

See the money-page table. Homepage holds 4 of 9 site clicks, including the commercial-fridge leak. Cold-room, fridge, freezer, commercial-fridge and commercial-freezer hubs: **0 clicks**. URL Inspection on 28 December: all six watch URLs **PASS / Submitted and indexed**. This job did **not** request indexing.

## High-impression, low-CTR queries (impr > 300, CTR < 2%)

**None in the complete 7-day window** (highest impressions this week: 207). Whether any query meets that threshold over 28 days **cannot be measured** without a 28-day pull.

Closest 7-day pattern: generic refrigeration queries (rows 6–9 above) at 177–207 impressions, 0 clicks, average position ~62–68.

## Movers and risks (from the 7-day live pull only)

- **Win:** Site clicks 5 → 9 (+80%); CTR 0.07% → 0.14%.
- **Win:** `/commercial-fridge-repair-london/` average position improved by 37.8 places (to 35.9) though still 0 clicks and only 12 impressions.
- **Win:** `/cold-room-repair-london/` still the strongest money-page position (28.1, better by 7.4) with 219 impressions; exact `cold room repair london` sits at pos 12.4 on that URL.
- **Risk:** Nine money hubs together have **0 clicks**; cellar cooler lost the previous week’s 2.
- **Risk:** `commercial fridge repair london` still leaks the only money click to the homepage (dedicated URL indexed, 0 clicks).
- **Risk:** Average position worsened 49.9 → 55.0; `refrigerator repairs london` dropped 19.8 places.
- **Risk:** 28-day country/device/top-pages and period-on-period movers are **unknown** until credentials are bound to this job.
- **Infra:** Next scheduled Weekly Sync is Monday 4 January 2027 06:00 UTC (public-repo schedule often runs later the same day). 29 December even-day 48-hour backup did not fire.

## Recommended next actions (do not edit HTML in this report run)

1. **Platform:** Bind GitHub secret `GSC_CREDENTIALS_JSON` (already used by GSC Weekly Sync) into this daily automation, or attach a Search Console MCP, so the 28-day totals / top 25 / country / device queries can actually run.
2. **SEO Writer (later session):** Keep `/commercial-fridge-repair-london/` as the target URL for `commercial fridge repair london`. The leak is homepage, not a missing page. Do not clone a second hub. Do not rewrite frozen money titles/H1 in this job.
3. **SEO Writer:** Strike-distance to work on existing URLs, not new pages — `cold room maintenance` (pos 9.0, 25 impr → `/cold-room-repair-london/`); `commercial fridge repairs london` (pos 14.1, 14 impr, still landing on `/`).
4. **Indexer:** Do not ping from this daily job. Core money URLs already inspect as indexed. Two watchlist URLs remain redirects (`/cold-room-repair-edgware/`, `/cold-room-repair-wembley/`).
5. Leave informational/generic refrigeration queries (0% CTR at pos 60+) until a 28-day CTR table exists; do not chase them with title churn.

## Chat summary

**Totals (7-day live, 20–26 Dec vs 13–19 Dec):** 9 clicks (was 5), 6,646 impressions (was 6,981), CTR 0.14% (was 0.07%), average position 55.0 (was 49.9). **28-day totals: not available.**

**3 biggest wins:** (1) Clicks +80% week-on-week. (2) CTR doubled. (3) Commercial-fridge dedicated URL position improved ~38 places (still 0 clicks).

**3 biggest risks:** (1) All nine money hubs at 0 clicks; cellar lost the last 2. (2) `commercial fridge repair london` still leaking to the homepage. (3) This daily job still cannot pull 28-day Search Analytics (no credentials / no MCP).
