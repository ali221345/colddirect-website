# CLAUDE.md: colddirect-website

Static website for Cold Direct (https://www.colddirect.co.uk), a commercial refrigeration, catering equipment and air conditioning repair business in London.

Repo facts below were checked against commit `6a36a1d` on 2026-12-30.

## Permanent operating rules

### 1. Persistent memory: zero repetition

- **Before any suggestion or edit, read `docs/SEO_MEMORY.md`.** Know what has been done, what worked, what failed and what is frozen.
- **After every change, however small, add a dated entry to `docs/SEO_MEMORY.md`** in plain English, covering: date, files changed, why, exact before and after, validator results, and the follow-up date for measuring Google Search Console impact.
- **Never redo, revert or repeat a past SEO edit** unless new data proves the earlier change failed. Cite that data in the entry.

### 2. Human, organic SEO: no spam, no robotic churn

- **Work like an experienced, cautious SEO specialist.** Diagnose the root cause first, make a small targeted improvement, then let Google crawl and settle before touching the same page again.
- **Never** stuff keywords, repeat exact-match phrases unnaturally, create doorway pages, or bulk-rewrite pages from a template.
- **Write in natural, trustworthy British English** for commercial customers in London. This covers titles, meta descriptions, headings, FAQs and body copy. Show real hands-on engineering expertise: Ali Hossein Khorani, F-Gas Category I, commercial only.

## Business facts

- **Commercial only.** Never add copy, keywords, FAQs or schema offering domestic repairs. Statements that domestic work is *not* covered are correct and must stay.
- **Base:** 27 Felixstowe Road, Enfield, London N9 0DX
- **Coverage:** North London and a 25-mile radius across Greater London, plus the Hertfordshire and Essex borders.
- **Services:** commercial fridge, commercial freezer, walk-in cold room and freezer room, cellar cooler, ice machine, ice cream machine, display cabinet/multideck, and commercial air conditioning repair.

Do not invent prices, response times, reviews, jobs, accreditations or service areas. If a fact is not already in the repo, ask.

## Hard guardrails

1. **Keep identity and credentials in the JSON-LD.** Never remove these from the `Person` node inside the `#business` schema:
   - `Ali Hossein Khorani`
   - City & Guilds F-Gas Category I (in schema: `City & Guilds Level 2 Award in F Gas and ODS Regulations, Category I`)
   - Environment Agency waste carrier registration `CBDL485619`
   - CITB Specialist HVACR (in schema: `CITB Health, Safety & Environment Specialist HVACR test — Refrigeration and Air Conditioning`)
2. **Keep the plural-to-singular redirects as one-hop `301`s:**
   - `/fridge-repairs-london` → `/fridge-repair-london/`
   - `/freezer-repairs-london` → `/freezer-repair-london/`
   - `/commercial-fridge-repairs-london` → `/commercial-fridge-repair-london/`
3. **Protect the primary money pages** listed in `docs/SEO_MEMORY.md`. No blind title, URL or canonical changes. Diagnose first, then propose a surgical PR.
4. **Sync root and `colddirect-public-html/`** wherever both copies exist (see "Page copies").
5. **Run every validator before pushing.** If one fails, do not push. Report it.

Never edit a validator, its baseline or `protected-pages.json` just to make a check pass. Changing one needs the owner's approval.

## Validators

Run from the repo root (`python` instead of `python3` on Windows):

```bash
python3 tools/check_locked_state.py
python3 tools/html_preflight.py --strict
python3 tools/config_parity.py
npm test
python3 agent/scripts/protect_fixed_pages.py check
```

If `check_locked_state.py` reports 103 bare-slug rules when it wants 102, your branch does not yet include the fix on `fix/ac-plural-redirect-lock`. See the 2026-12-30 entry in `docs/SEO_MEMORY.md`. Do not work around it.

`protect_fixed_pages.py check` covers only three pages: `/fridge-repair-london/`, `/commercial-fridge-repair-london/` and `/coverage/`. A pass does not prove that the other money pages are intact.

## Stack and hosting

- **Site:** hand-maintained static HTML, CSS and JavaScript. There is no framework or page build step; `npm run build` only validates.
- **Live host:** Windows/IIS on WHUK Plesk, web root `/httpdocs`. Legacy `.asp`, `.aspx` and `.php` files are also present.
- **Voice assistant API:** Node functions in `api/`, hosted on Vercel (`vercel.json`).
- **Tooling:** Python 3 and Node scripts in `tools/`, `scripts/` and `agent/scripts/`.
- **Local preview (Windows):** `scripts/serve-local.ps1`, then http://127.0.0.1:8765/. It does not apply the IIS redirects.
- **Redirects:** `.htaccess` and `web.config`, each with a copy in `colddirect-public-html/`. A redirect change must be made in both formats. The root and mirror config files are not byte-identical, so never copy one over the other.

## Page copies

A page can exist in four places:

| Copy | Role |
|---|---|
| `<slug>/index.html` | Served at the canonical URL `/<slug>/` |
| `<slug>.html` | Older root copy; its `.html` URL redirects to `/<slug>/` |
| `colddirect-public-html/<slug>/index.html` | Mirror of the first |
| `colddirect-public-html/<slug>.html` | Mirror of the second |

- Keep each root file identical to its mirror.
- On most money pages, `<slug>.html` and `<slug>/index.html` have **different** content, and only `index.html` has the engineer credentials. Never overwrite `index.html` with the `.html` version.

## Deployment: a push to `main` is a live release

- Every push to `main` runs `.github/workflows/deploy.yml`, which uploads to Plesk by FTP.
- Plesk's own Git webhook **also** deploys every push. `[skip ci]` stops GitHub Actions but not that webhook, so documentation-only commits still trigger a Plesk deployment.
- `auto-seo.aspx` runs on the live server each night at about 20:21. It fills missing metadata, manages its own marked blocks and rebuilds the live `sitemap.xml`.
- Never remove the `AUTO-SEO-V4` marker blocks. Never add `<!-- AUTO-SEO-LOCKED -->` without the owner's explicit instruction.
- Because the server can change live files, run `python tools/pull_live_plesk_v4.py` before editing HTML. It needs FTP credentials; if they are unavailable, say so.
- The repo is public. Never commit credentials, keys, customer data or anything confidential, including in this file.

## Do not run without approval

- `tools/money_keywords_apply.py --apply`: it would write to protected pages, and its source data is out of date for the cellar cooler title.
- Any bulk "apply", "boost", "mesh" or "inject" script in `tools/`.
- Any `tools/upload_*.py` or `deploy_to_plesk.py`: these write straight to the live site.

The Husky pre-commit hook runs Prettier on staged HTML, CSS, JS and JSON. Check the final diff for unrelated reformatting.

## Workflow

1. Read `docs/SEO_MEMORY.md`.
2. Work on a branch. Never push directly to `main`.
3. Diagnose, then make the smallest change that fixes the problem.
4. Sync the copies and run all five validators.
5. Add the entry to `docs/SEO_MEMORY.md`.
6. Show the owner the diff. **Push, open a PR or merge only after the owner approves.**
7. In the PR, state the root cause, evidence, pages affected, validator results and rollback.
8. After release, check the live pages. A successful push does not prove that the change is live.

## Relationship to older instructions

`.cursorrules`, `AGENT_MEMORY_AND_LESSONS.md` and `docs/ai-memory/` hold useful history, but parts are out of date. For Claude, **this file and `docs/SEO_MEMORY.md` take priority.** In particular, the `.cursorrules` instructions to push to `main` and never ask for approval do not apply.
