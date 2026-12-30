# SEO memory: Cold Direct

The lasting record of SEO targets, frozen elements, past work and results. Working rules and commands are in `CLAUDE.md`.

Page data below was read from commit `6a36a1d` on 2026-12-30.

## Permanent operating rules

### 1. Persistent memory: zero repetition

- **Read this file before any suggestion or edit.** Know what has been done, what worked, what failed and what is frozen.
- **After every change, even a small one, add an entry to the change log** using the template below.
- **Never redo, revert or repeat a past SEO edit** unless new data proves the earlier change failed.

### 2. Human, organic SEO: no spam, no robotic churn

- **Diagnose first,** make a small targeted improvement, then let Google crawl and settle before touching the same page again.
- **Never** stuff keywords, repeat exact-match phrases unnaturally, create doorway pages, or bulk-rewrite pages from a template.
- **Write in natural, trustworthy British English** for commercial customers in London, showing real engineering expertise: Ali Hossein Khorani, F-Gas Category I, commercial only.

## Positioning

- **Commercial only, no domestic work.**
- **Base:** 27 Felixstowe Road, Enfield, London N9 0DX
- **Coverage:** North London and a 25-mile radius across Greater London, plus the Hertfordshire and Essex borders.

## Core keywords and page map

Every page below has a self-referencing canonical: `https://www.colddirect.co.uk` plus the path shown.

| # | Primary keyword | Page and canonical path | Current title |
|---|---|---|---|
| 1 | commercial fridge repair London | `/commercial-fridge-repair-london/` | Commercial Fridge Repair London \| 24/7 Same-Day Service |
| 2 | fridge repair London | `/fridge-repair-london/` | Fridge Repair London \| Same-Day 24/7 Emergency Engineers |
| 3 | commercial freezer repair London | `/commercial-freezer-repair-london/` | Commercial Freezer Repair London \| 24/7 Same-Day Service |
| 4 | cold room repair London | `/cold-room-repair-london/` | Cold Room Repair London \| 24/7 Same-Day Emergency Repairs |
| 5 | commercial catering repair London | `/commercial-catering-repair-london/` | Commercial Catering Repair London \| 24/7 Same-Day Service |
| 6 | commercial appliances repair London | `/commercial-appliances-repair-london/` | Commercial Appliances Repair London \| 24/7 Kitchen Engineers |
| 7 | walk-in cold room engineers | `/cold-room-repair-london/` (shared with 4) | As 4 |
| 8 | cellar cooler repair London | `/cellar-cooler-repair-london/` | Cellar Cooler Repair London \| 24/7 Pub & Bar Engineers |
| 9 | ice machine repair London | `/ice-machine-repair-london/` | Ice Machine Repairs & Service London |
| 10 | air conditioning repair London | `/air-conditioning-repair-london/` | Air Conditioning Repair London \| 24/7 Same-Day Emergency AC |

**Natural variations:** repairs, service, services, emergency, cheap, affordable. Use them only where they read naturally. Never create a page for a variation.

**Services outside the core 10:** `/ice-cream-machine-repair-london/`, `/display-cabinet-repair-london/`, `/commercial-display-cabinet-repair-london/`, `/freezer-room-repair-london/`.

## Protected pages

No blind title, URL or canonical changes. The 10 keywords map to nine pages. The repo's own lock also covers the homepage, `/freezer-repair-london/` and `/catering-repair-london/`, so all 12 are protected (confirmed by the owner on 2026-12-30):

- `/`
- `/fridge-repair-london/`
- `/freezer-repair-london/`
- `/commercial-fridge-repair-london/`
- `/commercial-freezer-repair-london/`
- `/cold-room-repair-london/`
- `/catering-repair-london/`
- `/commercial-catering-repair-london/`
- `/commercial-appliances-repair-london/`
- `/cellar-cooler-repair-london/`
- `/ice-machine-repair-london/`
- `/air-conditioning-repair-london/`

Before proposing a change to one, record:

1. The symptom, with dates and Search Console data.
2. Causes checked: indexing, canonical, redirects, internal links, competing pages, content, recent changes.
3. The most likely root cause and its evidence.
4. The smallest fix, and how to roll it back.

## Protected redirects

Single-hop `301`s, defined in both `.htaccess` and `web.config`. The rules cover the bare, `/`, `.html` and `.asp` forms.

| From | To |
|---|---|
| `/fridge-repairs-london` | `/fridge-repair-london/` |
| `/freezer-repairs-london` | `/freezer-repair-london/` |
| `/commercial-fridge-repairs-london` | `/commercial-fridge-repair-london/` |

`tools/config_parity.py` passed on 2026-12-30. That is an offline check of the rules, not a live test.

**Other redirects to preserve:** `/cold-room-repairs-london` and `/walk-in-cold-room-repair-london` → `/cold-room-repair-london/`.

**Do not redirect without new evidence:** `/ice-machine-repairs-london/`. It is a separate live page about descaling and planned servicing.

## Protected schema and E-E-A-T

Never remove these from the `Person` node inside `#business`:

- **Person:** Ali Hossein Khorani
- **Qualification:** City & Guilds Level 2 Award in F Gas and ODS Regulations, Category I
- **Environment Agency waste carrier registration:** `CBDL485619`
- **Safety test:** CITB Health, Safety & Environment Specialist HVACR test

Present on the homepage, `/about-us/` and every protected page **except** `/ice-machine-repair-london/` and `/air-conditioning-repair-london/`.

If a credential expires or changes, tell the owner. Do not edit or remove it.

## Overlap review, 2026-12-30

### Cold room repair London and walk-in cold room engineers: low risk

- One page correctly targets both. `/walk-in-cold-room-repair-london/` already redirects to it.
- The page uses "walk-in cold room" 13 times, and its H1 mentions "Walk-In Chiller Engineers". It does not use the exact phrase "walk-in cold room engineers".
- **Decision:** keep one page. Do not create a separate page for keyword 7.
- **Watch:** `/commercial-cold-room-repair-london/` is titled "Modular Cold Storage Plant Rooms London", but still has the H2 "Emergency Cold Room Repair London" and 52 internal links reading "commercial cold room repair London". These send mixed signals.

### Commercial catering repair London and commercial appliances repair London: real overlap

- The pages have distinct titles, H1s and self-referencing canonicals. That part is right.
- **Main cause: internal links.** Of about 396 text links to the appliances page, about 356 use "catering" wording and only about 40 use "appliances". The catering page receives about 241 "catering" links.
- **On the page:** the appliances page has the H2s "Commercial Catering Repair London: Controller Fault Codes…" and "Frequently Asked Questions — Commercial Catering & Refrigeration Appliances Repair London".
- **In the tooling:** `tools/money_data.py` still describes the appliances page as the "commercial catering repair London hub". `auto-seo.aspx` still holds a catering title for it, although the live job preserves existing titles.
- About a third of the appliances page's five-word phrases also appear on the catering page. This includes shared navigation and footer text.
- **History:** the catering page was once canonicalised to the appliances page. That was reversed on 2026-12-15. The links and tooling were only partly updated.
- **Suggested fix, not approved:** correct the source data, then the links in small batches, then the two H2s. Leave both titles, URLs and canonicals alone.
- **Watch:** `/catering-repair-london/` shares much more text with the catering page (about 54%, same measure).

Link counts cover root HTML only, not the mirror, and are approximate.

## Commercial-only check: fridge repair London

**Confirmed on 2026-12-30,** in the repo and on the live page. A banner above the H1 reads "COMMERCIAL ONLY - We Don't Repair Domestic Fridge/Freezers". The intro, body and FAQs repeat the point. The title does not say "commercial", but the meta description names restaurants, pubs and shops. No change needed.

## What the record shows

- **Clicks have fallen sharply.** Repo reports show 99 clicks and 7,068 impressions for 19–25 October 2026, then 8 clicks and 6,801 impressions for 17–23 December. The cause is not established. A commit on 2026-11-20 refers to recovery after a Google core update.
- **Many large changes landed close together** between October and December, so the effect of any one of them cannot be isolated. This is the strongest reason to slow down.
- **Indexing worked.** The 28 December check reported the money pages as submitted and indexed.
- **Not yet indexed on 28 December:** the ice machine and pub cellar guides were unknown to Google. The commercial kitchen guide was discovered but not indexed.
- **Tried and reversed:** canonicalising the catering page to the appliances page. Do not repeat it without new data.

## Open issues

**Logged only. Do not start any of these without the owner's go-ahead.**

| Issue | Detail | Status |
|---|---|---|
| October to December click drop | 99 clicks (19–25 October) to 8 (17–23 December), with similar impressions. Find the cause before making further changes to money pages. | Open: investigate |
| Credentials missing on two protected pages | Add Ali Hossein Khorani's credentials to the JSON-LD on `/ice-machine-repair-london/` and `/air-conditioning-repair-london/`. | Open: not started |
| Conflicting `.cursorrules` | It tells AI tools to push to `main` without asking. `CLAUDE.md` overrides this for Claude only; Cursor still follows it. | Open: not started |
| `check_locked_state.py` fails on `main` | Fix prepared on `fix/ac-plural-redirect-lock`; see the 2026-12-30 entry. | Awaiting PR and merge |
| Catering links point to the appliances page | See the overlap review. | Open: proposal needed |
| Outdated cellar title in the tooling | `money_data.py` and `auto-seo.aspx` say "Cellar Repair London \| 24/7 Pub and Bar Engineers"; the live title is different and correct. | Open: do not run `--apply` |
| Internal wording in an old page copy | `fridge-repair-london.html` contains "Do not imply domestic repair coverage". It is not on the live canonical page. | Open: low priority |

## Change log

Newest first. Never delete an entry; add a correction instead.

### Entry template

```text
### YYYY-MM-DD: short title
- Files changed:
- Why (root cause and evidence):
- Before:
- After:
- Validators: check_locked_state / html_preflight / config_parity / npm test / protect_fixed_pages
- GSC follow-up date:
- Result (complete at follow-up):
```

Unless there is a reason to choose otherwise, set the follow-up about four weeks after release and compare equal-length periods.

### 2026-12-30: Air conditioning plural redirect and locked-state check (prepared, not merged)

- **Files changed:** `.htaccess`, `colddirect-public-html/.htaccess`, `tools/check_locked_state.py`
- **Why:** on 2026-12-27, commit `49da1a8` added the folder `/air-conditioning-repairs-london/`. Its bare URL would then have returned 404 on IIS, so `969073c` added a redirect to `web.config`. The matching `.htaccess` rule and the locked rule count were missed.
- **Before:** `web.config` redirected the bare URL to its slash version; `.htaccess` served the page without redirecting. The check expected 102 rules and found 103.
- **After:** both `.htaccess` copies have the same one-hop `301` as `web.config`. The locked count is 103, still an exact match, and no check was relaxed.
- **Unchanged:** page content, titles and canonicals. The plural page stays `noindex, follow`, with its canonical pointing to `/air-conditioning-repair-london/`.
- **Validators:** all five passed on the fix branch. Removing a rule still makes the check fail.
- **GSC follow-up date:** set at release, four weeks after merge. Little or no impact is expected, as the page is `noindex`.

### 2026-12-30: Added CLAUDE.md and SEO memory

- **Files changed:** `CLAUDE.md`, `docs/SEO_MEMORY.md` (both new)
- **Why:** give Claude one source of rules and history, and stop repeated edits.
- **Before:** guidance was spread across several files, some out of date or contradictory.
- **After:** these two files take priority for Claude. No page, redirect or schema changes.
- **Validators:** all five pass when combined with the redirect fix above. Without it, `check_locked_state` fails, so merge the fix first.
- **GSC follow-up date:** not applicable, as no page changed.

### Earlier work, summarised from Git history

These entries were added later from commit records. Validator results and follow-up dates are not restated. See `git log`, `seo_fixes.md` and `docs/ai-memory/WORK_LOG.md` for detail.

| Date | Change | Commit |
|---|---|---|
| 2026-12-27 | Air conditioning and chiller plural pages set to `noindex, follow`, with canonicals to the singular pages; bare-slug redirect added for the air conditioning plural | `49da1a8`, `969073c` |
| 2026-12-24 | Verified credentials added to the appliances page | `60737ed` |
| 2026-12-19 | Secondary ice and cold room pages retargeted; some catering links corrected | `6aa737b` |
| 2026-12-15 | Catering page made the primary catering page and added to the sitemap; appliances page retitled | `ada52af` |
| 2026-12-13 | Cellar survey page retitled; "Commercial" removed from the catering repair page's H1 | `dcd39ba` |
| 2026-12-13 | Cost matrix, fault-code and response-time blocks added across the money pages | `459444b` |
| 2026-12-10 | Homepage, brand and borough overlap work | `eac5287` |
| 2026-11-25 | Money-page copy rewritten in a more natural engineer's voice; stuffed FAQs replaced | `d0cfc5a` |
