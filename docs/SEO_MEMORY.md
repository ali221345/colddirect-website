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

Set by the owner on 2027-01-01. This replaces the list of 2026-12-29. Each keyword has one primary page, with a self-referencing canonical at `https://www.colddirect.co.uk` plus the path shown.

| # | Primary keyword | Primary page | Pages that must not compete for it |
|---|---|---|---|
| 1 | cold room repair London | `/cold-room-repair-london/` | `/walk-in-chiller-repair/`, `/commercial-cold-room-repair-london/` |
| 2 | commercial fridge repair London | `/commercial-fridge-repair-london/` | `/fridge-repair-london/` |
| 3 | freezer repair London | `/freezer-repair-london/` | `/commercial-freezer-repair-london/` |
| 4 | fridge repair London | `/fridge-repair-london/` | `/commercial-fridge-repair-london/` |
| 5 | cellar repair London | `/cellar-cooler-repair-london/` | `/cellar-repair-london/` (kept as the cellar survey page) |
| 6 | commercial freezer repair London | `/commercial-freezer-repair-london/` | `/freezer-repair-london/` |
| 7 | catering repair London | `/catering-repair-london/` | `/commercial-catering-repair-london/`, `/commercial-appliances-repair-london/` |
| 8 | walk-in fridge repair London | `/walk-in-fridge-repair-london/` | `/cold-room-repair-london/`, `/walk-in-chiller-repair/` |
| 9 | walk-in freezer repair London | `/walk-in-freezer-repair-london/` | `/freezer-room-repair-london/`; `/walk-in-freezer-room-repair-london/` is already noindex |
| 10 | cooler cellar repair London | `/cellar-cooler-repair-london/` (shared with 5) | As 5 |

**Modifiers:** emergency repair, service, servicing, same day repair, same day service. Use them only where they read naturally. Never create a page for a modifier.

**Still protected, but no longer core keywords:** ice machine, air conditioning, commercial catering and commercial appliances.

**Walk-in fridge page:** the live page is served from `walk-in-fridge-repair-london.html`. It has no `index.html` in the repo.

## Protected pages

No blind title, URL or canonical changes. The owner confirmed these 12 pages on 2026-12-30. `/walk-in-fridge-repair-london/` and `/walk-in-freezer-repair-london/` became primary pages on 2027-01-01, so treat them with the same care:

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

**Freeze lifted for approved batches:** the owner froze these pages on 2026-12-30, then on 2027-01-01 approved improvements to them in small, tested PRs without waiting for 27 January.

**Branch lock:** `main` has two GitHub rulesets with no bypass. `protect` stays active at all times. `seo freeze` blocks every update to `main`; the owner approved disabling it while an approved batch is merged, and it goes back to Active afterwards.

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

**Company F-Gas certificate** (confirmed by the owner on 2026-12-30; held by the company, separate from Ali's personal qualification):

- **Type:** FGAS Certification – Stationary Equipment Qualification Company Certificate
- **Issuer:** REFCOM Certification Ltd (BESA Group company), appointed by the Secretary of State for the Environment, Food and Rural Affairs
- **Regulation:** Fluorinated Greenhouse Gases Regulations 2015 No 310 (Articles 2, 6 and 7 of implementing regulation 2015/2067)
- **Company:** ColdDirect, 27 Felixstowe Road, London, N9 0DX
- **REFCOM company number:** `REF1027402`
- **Scope:** stationary refrigeration, air conditioning and heat pump equipment. All systems under or over 3 kg (5 tonnes CO2 eq), or hermetically sealed systems over 6 kg (10 tonnes CO2 eq)
- **Issued:** 21 December 2026
- **Expires:** 21 December 2029. Pages that show this date must be updated on renewal.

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

- **Clicks have fallen sharply,** from a peak of 115 a week in late October to about 8 in late December. See the click-drop investigation below.
- **Many large changes landed close together** between October and December, so the effect of any one of them cannot be isolated. This is the strongest reason to slow down.
- **Indexing worked.** The 28 December check reported the money pages as submitted and indexed.
- **Not yet indexed on 28 December:** the ice machine and pub cellar guides were unknown to Google. The commercial kitchen guide was discovered but not indexed.
- **Tried and reversed:** canonicalising the catering page to the appliances page. Do not repeat it without new data.

## Click-drop investigation, 2026-12-30

Read-only. No pages were changed. Figures come from the Search Console reports in the GitHub Actions logs ("GSC Weekly Sync" and "Site backup (48h)"). Report windows overlap, so do not add them together.

**Conclusion:** the most likely cause of the lasting drop is a site-wide loss of rankings during Google's November 2026 core update. The October peak was a genuine busy week, not test traffic (owner confirmed, 2026-12-30). Weekly clicks fell from 42–74 before the peak, and 115 at the peak, to about 8.

| Week | Clicks | Impressions | Average position | Homepage position |
|---|---|---|---|---|
| 30 Sep–6 Oct | 42 | 8,655 | 29.9 | not recorded |
| 21–27 Oct (peak) | 115 | 7,132 | 27.9 | 18.9 |
| 3–9 Nov | 21 | 8,358 | 31.9 | 21.0 |
| 15–21 Nov | 6 | 6,672 | 43.0 | 43.1 |
| 19–25 Nov | 5 | 7,277 | 50.9 | 48.8 |
| 21–27 Dec | 8 | 6,284 | 55.4 | 49.6 |

### Phase 1: late October to 9 November

Clicks fell from 115 to 21 while average position barely moved (27.9 to 31.9).

- **Correction, 2026-12-30: the peak was genuine.** The owner confirmed that calls and bookings for 21–27 October came from real customers. The earlier suggestion of test clicks is withdrawn. Why clicks then fell while average position held is not explained.
- **What raised the question:** "fridge repair london" had 22 clicks from 121 impressions (18%) at position 9.6, then 1 from 108 (about 1%) at position 11.0.
- **25 October alone brought at least 25 clicks.** The voice widget was also being changed that day, but the owner's answer above rules out testing as the main explanation.
- **Some loss was real.** "cold room repair london" slipped from position 6.2 to 11.1.

Daily data, added later on 2026-12-30 with `tools/gsc_breakdown.py`:

- 262 of the 266 clicks from 12 October to 15 November came from the UK, mostly on mobile. That rules out foreign bots.
- 25 October had 28 clicks, 10 of them from "fridge repair london". Clicks then fell to 1–4 a day from 28 to 31 October.

### Phase 2: 13 to 25 November

This is the lasting damage. The homepage fell from about position 21 to 49, and nearly every money page fell too.

- Google's November 2026 core update ran from 10 to 24 November. Industry reports saw most movement from 13–14 November, which matches this site.
- The fall was sudden: "fridge repair london" went from position 10.1 on 12 November to 22.4 on the 13th and 34.1 on the 14th.
- A December core update followed from 2 to 18 December, with a spam update on 8–9 December. Neither brought a recovery.

### Likely contributor: repetition added before the update

Google gives no site-specific reasons, so this is the best explanation, not a proven cause. Median values across indexable service pages:

| Measure | 18 Oct | 10 Nov | 29 Dec |
|---|---|---|---|
| Page text also found on at least 10% of service pages | 19% | 43% | 41% |
| Uses of "London" per page | 25 | 58 | 55 |
| Words per page | 841 | 1,344 | 1,337 |
| Indexable service pages | 103 | 122 | 122 |
| Area pages among them | 40 | 51 | 51 |

The increase came from bulk edits: keyword blocks, internal-link blocks and new area pages. The November clean-up barely reduced it.

Method: five-word phrases in root `<slug>/index.html` pages, excluding navigation, header, footer, `noindex` pages and pages canonicalised elsewhere.

### Less likely causes

- **Indexing:** the main money pages were still reported as submitted and indexed on 28 December.
- **Outages:** no sign of a long outage was found. The live-site alerts checked from 11–12 November were about metadata differences.
- **The three protected plural redirects:** already in place in September, before the drop.

### Early signs of improvement

`/cold-room-repair-london/` moved from position 52.0 (19–25 November) to 28.9 (21–27 December), but had no clicks in that last week.

### Next steps

1. **Done, 2026-12-30: Search Console checked.** The owner confirmed that Manual actions says "No issues detected", so a manual penalty is ruled out. The click data has also been checked.
2. **Done, 2026-12-30: homepage claim confirmed.** The owner states that "Rated 4.9 out of 5 from 38 commercial clients" and the testimonials are genuine, from real commercial clients after completed work. Keep them. Where the ratings were collected is not recorded here.
3. **Pause bulk edits and new area pages.** Google has announced another core update for January 2027.
4. **Then reduce repeated text in small batches,** starting with area pages, not money pages. Each batch needs the owner's approval. Recovery is not guaranteed and may take until a later core update.

**Next review:** at least one full week after the January 2027 core update finishes. Compare with a week before 10 November, and note that 21–27 October was an unusually busy week.

## Open issues

**Logged only. Do not start any of these without the owner's go-ahead.**

| Issue | Detail | Status |
|---|---|---|
| October to December click drop | Investigated 2026-12-30: most likely the November core update. Manual actions shows no issues. | Diagnosed: monitor on 2027-01-04 and 2027-01-27 |
| Repeated text across service pages | 41% of a typical service page also appears on many others. The worst are 20 borough pages, at 64–80%. | In progress: batch 1 is Wandsworth, Chelsea and Lambeth. Measure it before starting batch 2 |
| "EN 2079" certification wording | 57 pages use this outdated wording. Replace it with the REFCOM certificate as each page is updated, not in bulk. | In progress: wording confirmed, 54 pages left |
| Conflicting response times | Confirmed on 2027-01-02: 60–90 minutes for North London, 1–3 hours for Central London and the rest of the M25, and 90–95 minutes for Wandsworth, Chelsea and Lambeth. | Resolved 2027-01-02 |
| Synthetic-looking images | Many service images look AI-generated, and no real photo of that equipment is in the repo. This includes the "engineer" photos on the fridge, commercial fridge and catering pages, and the Polar, Williams, Foster, Gram, True, Adexa and Empire pages. | Open: owner to supply real job photos |
| Arrival times disagree | The owner confirmed the times on 2027-01-02. The pages and the `auto-seo.aspx` fallback descriptions were corrected. | Resolved 2027-01-02 |
| Old Google Sites page | `sites.google.com/view/colddirect-co-uk` offers domestic and boiler repairs under the Cold Direct name. | Open: owner to update or delete |
| `areaServed` in the schema | Still lists Brent, Willesden and Harlesden, from the old address. | Open: ask the owner |
| Credentials missing on two protected pages | Add Ali Hossein Khorani's credentials to the JSON-LD on `/ice-machine-repair-london/` and `/air-conditioning-repair-london/`. | Open: not started |
| Cursor settings outside the rules files | `.cursor/cli.json` still sets Cursor's approval mode to "unrestricted", and Cursor automations have their own prompts, stored outside this repo. The owner's Windows PC may also have scheduled tasks named `ColdDirect-24h-AutoUpdate` and `ColdDirect-48h-Backup`. | Open: owner to review in Cursor |
| `auto-seo.aspx` fallback title for the appliances page | The script still holds "Commercial Catering Repair London \| 24/7 Same-Day Engineers". It is used only if the page has no title, so the live page is unaffected. `seo_integrity_check.py` reports it as its one remaining failure. | Open: needs its own PR, because the script runs on the live server |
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

### 2027-01-02: Owner-confirmed arrival times, call-out charge and first-visit wording

- **Files changed:** 128 pages, in every copy that held the old figures, plus their mirrors; `auto-seo.aspx` and its mirror, `index.php`, `llms.txt`, `CLAUDE.md` and `docs/SEO_MEMORY.md`
- **Why:** pages disagreed on arrival times, the FAQ call-out figure was wrong, and "over 85%" had no evidence. The owner confirmed the correct facts on 2027-01-02. This is a correction of facts, not a keyword edit.
- **Arrival times:** before, "60–90 minutes" for North and Central London or all of London, "2–4 hours" for the M25, and separate minute ranges on borough pages. After, 60–90 minutes for North London and 1–3 hours for Central London and the rest of the M25. The split follows the site's own zone table, so Camden, Islington and Hackney count as Central London. The owner confirmed this, and that 1–3 hours also applies across the full 25-mile radius.
- **`auto-seo.aspx` (approved by the owner):** nine fallback descriptions changed from "60–90 min" to "1–3 hour". Nothing else in the script changed.
- **Blog banner:** "Need 60–90 Min Emergency…" is now "Need Emergency…", because it applied to all of London.
- **Call-out charge:** before, "£90 to £150 ex VAT". After, "£50 + VAT at all hours, including nights and Sundays". The FAQ line "Night and Sunday emergency work is higher" was removed, as the owner confirmed one charge for all hours.
- **First visit:** before, "over 85% of breakdowns are resolved on the first visit". After, "we aim to resolve most faults on the first visit".
- **F-Gas:** on pages already being corrected, "every engineer is F-Gas certified (EN 2079)" became "our engineers are F-Gas qualified (company certificate REFCOM REF1027402)".
- **Meta descriptions:** only the arrival time changed, on the contact, chiller, walk-in freezer, walk-in freezer room and Soho pages.
- **Not changed:** titles, H1s, URLs, canonicals, links, redirects, Ali Hossein Khorani's credentials, and the Wandsworth, Chelsea and Lambeth pages. Old `.asp` files were left alone because they redirect.
- **Validators:** all five passed. JSON-LD on every changed page still parses.
- **GSC follow-up date:** 2027-01-29
- **Result (complete at follow-up):**

### 2027-01-01: Clear company facts for AI assistants (batch 3)

- **Files changed:** `robots.txt`, `llms.txt`, `faqs/index.html`, `about-us/index.html`, the 15 blog guides, and the fridge, commercial fridge, cellar cooler and catering pages, with mirrors where they exist; `docs/SEO_MEMORY.md`
- **Why:** the owner asked for ColdDirect to be easier for AI assistants to understand and recommend. Company facts were vague or inconsistent in several places.
- **Crawlers:** `robots.txt` already allowed all public pages to every bot. `OAI-SearchBot`, `Claude-SearchBot`, `Claude-User` and `Perplexity-User` are now named as well. Nothing was blocked before.
- **`llms.txt`:** it already existed. It now has the credentials, the walk-in pages, the guides and the right appliances scope. Google says it does not use this file, so expect little from it.
- **FAQs page:** two questions added (who repairs in London; working temperatures). The F-Gas answer now names `REF1027402`. North London arrival changed from "two to four hours" to the confirmed 60 to 90 minutes. "Not the default diary" became a plain "we do not repair household" answer.
- **About page:** new "ColdDirect at a glance" list in plain text.
- **Service pages:** one sentence added to the existing F-Gas answer, in the text and the FAQ schema. No new FAQ blocks, because each page already has 8 to 10 questions and repeating them would bring back the duplication behind the November drop.
- **Blog guides:** the business schema now has `REF1027402` and "Enfield, London". `auto-seo.aspx` does not manage blog schema, so this lives in the files.
- **Correction, same day:** the live server serves most guides from `blog/<slug>.html`, not `blog/<slug>/index.html`, so the first release reached only two of them. The same schema change was then made in the `.html` copies. **Always edit both copies of a guide.**
- **Not changed:** titles, descriptions, H1s, URLs, canonicals and redirects.
- **Needs the owner:** arrival times outside the confirmed areas; the £90 to £150 call-out figure on the FAQs page; "over 85%" first-visit repairs; "every engineer" holds full F-Gas certification.
- **Validators:** all five passed.
- **GSC follow-up date:** 2027-01-29
- **Result (complete at follow-up):**

### 2027-01-01: Separate the fridge pages, rewrite catering, add cellar servicing (batch 2)

- **Files changed:** the fridge, commercial fridge, cellar cooler, catering and ice machine pages, `index.html`, `blog/index.html`, `.htaccess` and `web.config`, all with mirrors; `tools/gsc_keyword_status.py`; `.github/workflows/gsc-breakdown.yml`; `docs/SEO_MEMORY.md`
- **Why (Search Console, 3–30 December 2026):**
  - The homepage outranked the service pages. For "fridge repair london" it had 99 impressions, against 8 for the fridge page.
  - The commercial fridge page was not among the top five pages shown for its own keyword.
  - Cellar servicing searches had impressions but no clicks ("cellar cooler servicing": 98 at position 42.4).
  - Ten catering paragraphs were identical to `/commercial-catering-repair-london/`.
- **Fridge page:** now starts from the symptom. Repeated introductions, area lists and two tables shared with the commercial fridge page were removed; it links to those tables instead.
- **Commercial fridge page:** now organised by cabinet type. The H1 changed from "Same-Day Walk-In & Display Chiller Engineers" to "Uprights, Prep Counters & Display Fridges", because walk-ins have their own pages. Five cold room links and a repeated article were removed.
- **Cellar page:** new "Cellar cooler servicing" section, and "cellar repair" used once in the introduction.
- **Catering page:** the ten copied paragraphs were rewritten by kitchen station.
- **Homepage:** two links now say "commercial fridge repair" and one says "fridge repair". This partly reverses the 10 December anchor change (`eac5287f`). The data above is the reason. The other vague anchors stay.
- **Images:** "ColdDirect engineer" pictures that look AI-generated were removed from the fridge, commercial fridge and catering pages. The cellar page lost two near-identical photos.
- **Guides:** the cellar, kitchen and ice machine guides were missing from the blog index, and no service page linked to them. They are now on the index, with one link each from the matching service page.
- **Redirect:** `/_backup_index_old` (with or without `/` or `.html`) goes to the homepage in one 301. The file itself was kept.
- **Tool:** `tools/gsc_keyword_status.py` reports the 10 keywords, modifiers, sitemap and crawl dates. Run the "GSC breakdown" workflow. It is read-only.
- **Overlap (five-word phrases):** catering and commercial catering 55% to 34%; fridge and commercial fridge 38% to 35%. The rest is mostly tables and FAQs still shared across the service pages.
- **Not changed:** titles, descriptions, URLs, canonicals, FAQs, FAQ schema, credentials and arrival times.
- **Validators:** all five passed.
- **GSC follow-up date:** 2027-01-29
- **Result (complete at follow-up):**

### 2027-01-01: New keyword map, image corrections and REFCOM schema (batch 1)

- **Files changed:** `index.html`, `cold-room-repair-london/index.html`, `freezer-repair-london/index.html`, `commercial-freezer-repair-london/index.html` and their mirrors; `auto-seo.aspx`; `docs/SEO_MEMORY.md`
- **Why:** the owner's brief of 2027-01-01. Some images did not match their page or alt text, several homepage alts were keyword phrases, and the company certificate was missing from the schema.
- **Before:**
  - The homepage air conditioning card showed a kitchen image with garbled lettering. The chiller card showed a compressor, and the freezer card a walk-in room.
  - Two homepage photos appeared twice.
  - The cold room page showed a compressor photo twice, once described as a stocked room, plus a supermarket cabinet image.
  - The freezer page showed a made-up "Highgate N6" shop and a row of fridges.
  - The commercial freezer page showed a supermarket fridge.
- **After:** photos from the repo's on-site set replace those images, except the homepage freezer card, which uses an existing chest freezer image. The fridge image on the freezer page was removed. Homepage alts describe the picture. The heading "Commercial equipment and repair evidence" on the three service pages now says equipment "we work on", because not every picture is a job photo.
- **Schema:** `REF1027402` added to `#business`, and the address locality changed from "London" to "Enfield, London". Ali Hossein Khorani's credentials are unchanged.
- **Link:** on the freezer page, the "keeps icing up" link now goes straight to `/blog/commercial-freezer-ice-buildup-causes/` instead of through a redirect.
- **Not changed:** titles, descriptions, URLs, canonicals, H1s, redirects and body paragraphs.
- **Baseline, 24–30 December 2026:** 3 clicks (8 the week before), average position 53.3. Keyword group positions: cold room 6.8 (13 impressions), commercial fridge 30.7 (79), commercial freezer 25.5 (25), fridge 33.8 (36), freezer 27.9 (57), cellar cooler 16.4 (10).
- **Competitors:** the clearest gap is outside the site. Rival firms show far more Google reviews (U&G Cooling 248, Xpress Refrigeration 207 on its own site). North London Appliance Repairs has separate walk-in fridge and freezer pages. These came from web searches, not measured Google UK rankings.
- **Timing:** Google's January 2027 core update was announced but had not started on 1 January. Compare results with its dates.
- **Validators:** all five passed.
- **GSC follow-up date:** 2027-01-29
- **Result (complete at follow-up):**

### 2026-12-30: Workflows no longer write to main

- **Files changed:** `deploy.yml`, `gsc-weekly-sync.yml`, `site-backup-48h.yml`, `auto-seo-nightly.yml` and `colddirect-source-backup.yml` in `.github/workflows/`, plus `docs/SEO_MEMORY.md`
- **Why:** the owner is locking `main` for the freeze. Four workflows added a report line to `docs/ai-memory/WORK_LOG.md` after each run, which the lock would block. Each line also triggered another Plesk deployment.
- **Before:** all five could write to the repo. The source backup never used that access.
- **After:** all five have read-only repo access. Job reports go only to GitHub issue #84, and `WORK_LOG.md` stops updating automatically. Deployments, backups and Search Console jobs are otherwise unchanged.
- **Access:** the owner reported suspending the Cursor GitHub app on 2026-12-30.
- **Validators:** all five passed, as did the report script's self-test.
- **GSC follow-up date:** not applicable, as no page changed.

### 2026-12-30: Cursor rules aligned with CLAUDE.md

- **Files changed:** `.cursorrules`, `colddirect-public-html/.cursorrules` (an older, separate version), `.cursor/rules/colddirect-agent-memory.mdc`, `.cursor/rules/vercel-auto.mdc`, `docs/ai-memory/OWNER_MASTER_PROMPT.md`, `CLAUDE.md`, `docs/SEO_MEMORY.md`
- **Why:** Cursor was still told to push to `main` without asking, and that the money-page freeze had been lifted. Four rules files gave standing permission to work without approval.
- **Before:** standing permission to push, deploy and upload without approval.
- **After:** Cursor must work on a branch, open a PR and wait for the owner's approval. Money pages are frozen until the owner lifts the freeze. The voice assistant, server and reporting rules are kept.
- **Validators:** all five passed.
- **GSC follow-up date:** not applicable, as no page changed.

### 2026-12-30: Owner's answers and money-page freeze recorded

- **Files changed:** `docs/SEO_MEMORY.md`, `CLAUDE.md`
- **Why:** keep the owner's confirmed facts and decision for future chats.
- **Before:** the North London arrival time and the Manual actions result were unconfirmed.
- **After:** North London is 60–90 minutes, Manual actions shows "No issues detected", and the money pages are frozen.
- **Next checks:** 2027-01-04, that the weekly Search Console job ran without indexing requests; 2027-01-27, results for the three area pages and the About page.
- **Validators:** all five passed.
- **GSC follow-up date:** not applicable, as no page changed.

### 2026-12-30: About page credentials moved above the footer

- **Files changed:** `about-us/index.html` and its mirror, `docs/SEO_MEMORY.md`
- **Why:** the credentials section, including the new REFCOM certificate, came after the footer, where few visitors would see it.
- **Before:** below the footer and outside the main content.
- **After:** the last section of the main content, above the footer. Only its position changed, not its wording, image or schema.
- **Also fixed:** the footer on this page showed "Â©" instead of "©".
- **Validators:** all five passed.
- **GSC follow-up date:** 2027-01-27, together with the certificate change below.

### 2026-12-30: REFCOM certificate added to the About page

- **Files changed:** `about-us/index.html` and its mirror, `images/refcom-f-gas-company-certificate-2026.webp` and its mirror, `docs/SEO_MEMORY.md`
- **Why:** the owner supplied a photo of the new company certificate and asked for it to replace the old one.
- **Before:** the page listed only Ali Hossein Khorani's personal credentials. No image of an older certificate was found in the repo, so there was none to remove.
- **After:** the certificate details and a straightened photo appear in the credentials section.
- **Unchanged:** Ali's personal City & Guilds qualification stays, as it is a separate credential. Title, H1, meta description and schema are unchanged.
- **Validators:** all five passed.
- **GSC follow-up date:** 2027-01-27. Replace the image and dates when the certificate is renewed, before 21 December 2029.

### 2026-12-30: Area pages, batch 1 (Wandsworth, Chelsea and Lambeth)

- **Files changed:** all four copies of `/commercial-refrigeration-repair-wandsworth/`, `/commercial-refrigeration-repair-chelsea/` and `/commercial-refrigeration-repair-lambeth/`, plus `CLAUDE.md` and `docs/SEO_MEMORY.md`
- **Why:** these three pages had the most repeated text on the site. They had two FAQ sections with much the same questions, long link blocks, and broken template sentences such as "What does Wandsworth cost in London?".
- **Before:** 80% of each page's text also appeared on at least 10% of service pages. About 1,920 words and 46–47 uses of "London" each. Two sets of FAQ schema.
- **After:** 32–36% shared, 604–618 words and 14 uses of "London". One FAQ of four questions, with matching schema. Copy was rewritten separately for each area, using facts already on the page or confirmed by the owner.
- **Facts corrected:** arrival time is now 90–95 minutes from Enfield (previously 55–90 for Wandsworth, 50–85 for Chelsea and Lambeth). "EN 2079" was replaced with the REFCOM company certificate. The owner confirmed that the call-out fee is fixed and deducted if the work goes ahead.
- **Removed blocks:** `CD-INTERNAL-ANCHOR-MESH-V5`, `CD-DS5-P2-PRICING-FAQ`, `CD-DS5-AREA-BRAND-MESH` and `CD-COLD-ROOM-HUB-CONSOLIDATION-V1`. Do not add them back to these pages.
- **Unchanged:** URLs, titles, H1s, meta descriptions, canonicals, phone numbers, images and `AUTO-SEO-V4` blocks.
- **Validators:** all five passed.
- **GSC follow-up date:** 2027-01-27, then again at least one full week after the January core update finishes. Do not edit these pages before then, except to correct a fact.

### 2026-12-30: Sitemap count, indexing requests and autonomous mode

- **Files changed:** `sitemap.xml` and its mirror, `tools/check_locked_state.py`, `tools/test_phase2_package2.py`, `.github/workflows/gsc-weekly-sync.yml`, `tools/gsc_weekly_sync.py`, `CLAUDE.md`, `docs/SEO_MEMORY.md`
- **Why:** the repo sitemap listed `/chiller-repairs-london/`, which has been `noindex` since 2026-12-27. The weekly job also sent ordinary service pages to Google's Indexing API, which Google supports only for job-posting and livestream pages.
- **Before:** 133 sitemap URLs in the repo and 132 on the live site. Up to 80 indexing requests a week.
- **After:** 132 in both, and no weekly indexing requests. The weekly sitemap submission, read-only index checks and performance report continue.
- **Approval:** the owner approved the validator count change and autonomous mode in chat on 2026-12-30. The limits are in `CLAUDE.md`.
- **Not changed:** web pages, redirects and `auto-seo.aspx`. The nightly GitHub workflow also has indexing requests in it, but it is switched off. Set its cap to 0 before ever turning it back on.
- **Validators:** all five passed.
- **GSC follow-up date:** 2027-01-27. Check that the sitemap still reads without errors and the money pages remain indexed.

### 2026-12-30: Read-only Search Console breakdown added

- **Files changed:** `tools/gsc_breakdown.py`, `.github/workflows/gsc-breakdown.yml` (both new), `docs/SEO_MEMORY.md`
- **Why:** the existing reports have no split by day, country or device, which is needed to test whether the late October peak was genuine.
- **Before:** that data needed screenshots from the owner.
- **After:** the workflow can be run by hand for any range of up to 120 days, using the existing service account. It only reads data.
- **Limits:** manual actions are not available through any Google API. The repo is public, so the output is too.
- **Validators:** all five passed, as did the tool's own self-test.
- **GSC follow-up date:** not applicable, as no page changed.

### 2026-12-30: SEO integrity check brought up to date

- **Files changed:** `tools/seo_integrity_check.py`, `docs/SEO_MEMORY.md`
- **Why:** the check reported 10 failures after each deployment. Nine came from outdated expectations, not faults on the site.
- **Before:** it required the `CD-MONEY-V1` text block on nine pages, although that block had been removed as duplicated filler. It also expected the old "Cellar Repair London" title and description.
- **After:** it fails if that block returns, and expects the approved cellar cooler title and description. Every other check is unchanged.
- **Remaining failure:** one, left visible on purpose. See `auto-seo.aspx` under "Open issues".
- **Not changed:** web pages, redirects, `auto-seo.aspx` and `money_data.py`.
- **Validators:** all five passed, as did the check's own self-test.
- **GSC follow-up date:** not applicable, as no page changed.

### 2026-12-30: Click-drop investigation recorded

- **Files changed:** `docs/SEO_MEMORY.md`
- **Why:** keep the full diagnosis so it is not repeated, and so no money page is changed on a wrong assumption.
- **Before:** the cause of the October to December drop was not established.
- **After:** both phases, the core update timing, repetition measurements and four next steps are recorded. No page changes.
- **Validators:** all five pass when combined with the redirect fix below.
- **GSC follow-up date:** at least one full week after the January 2027 core update finishes.

### 2026-12-30: Air conditioning plural redirect and locked-state check (finished)

- **Files changed:** `.htaccess`, `colddirect-public-html/.htaccess`, `tools/check_locked_state.py`
- **Why:** on 2026-12-27, commit `49da1a8` added the folder `/air-conditioning-repairs-london/`. Its bare URL would then have returned 404 on IIS, so `969073c` added a redirect to `web.config`. The matching `.htaccess` rule and the locked rule count were missed.
- **Before:** `web.config` redirected the bare URL to its slash version; `.htaccess` served the page without redirecting. The check expected 102 rules and found 103.
- **After:** both `.htaccess` copies have the same one-hop `301` as `web.config`. The locked count is 103, still an exact match, and no check was relaxed.
- **Unchanged:** page content, titles and canonicals. The plural page stays `noindex, follow`, with its canonical pointing to `/air-conditioning-repair-london/`.
- **Validators:** all five passed on the fix branch. Removing a rule still makes the check fail.
- **Release:** PR #185, merged and deployed on 2026-12-30. The owner confirmed the live redirect. All five validators pass on `main`.
- **GSC follow-up date:** 2027-01-27. Little or no impact is expected, as the page is `noindex`.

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
