#!/usr/bin/env python3
"""Startup guard for Cold Direct. Read-only. Run this before any SEO or redirect edit.

Prints the locked milestones and exits 0 when they are still intact, so a new
session skips work that is already live. Exits 1 when a locked artifact is
missing: that is a regression to repair, not a reason to rebuild the milestone.

    python tools/check_locked_state.py
    python tools/check_locked_state.py --selftest
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COOLDOWN_UNTIL = "2026-10-31"

# Live-audited sitemap size on https://www.colddirect.co.uk (131 <loc> URLs
# verified 200 OK, self-canonical, zero redirect hops on 2026-10-31; bumped to
# 136 on 2026-11-01 after Phase 3 added 5 commercial district landing pages:
# Soho, Shoreditch, Canary Wharf, Park Royal, Mayfair; 137 on 2026-11-11 when
# /cellar-repair-london/ was added). Deliberately reduced to 136 on 2026-11-19:
# /blog/why-commercial-freezer-icing-up/ retired (301 to
# /blog/commercial-freezer-ice-buildup-causes/) in the blog consolidation.
# Deliberately reduced to 129 on 2026-12-03 after seven zero-record borough URLs
# were consolidated into their parent London service hubs.
# Deliberately raised to 132 on 2026-12-13 (Package 4 topical authority): three
# new B2B guides /blog/pub-cellar-cooler-breakdown-guide/,
# /blog/commercial-kitchen-refrigeration-breakdown-guide/ and
# /blog/commercial-ice-machine-kitchen-ac-breakdown-guide/.
# Deliberately raised to 133 on 2026-12-15 (Package 4 Option A): include
# /commercial-catering-repair-london/ as the primary catering money page.
# Deliberately reduced to 132 on 2026-12-30: /chiller-repairs-london/ has been
# noindex since 2026-12-27, and the live sitemap already leaves it out.
SITEMAP_URL_COUNT = 132

# Bare-slug -> slash 301 rules, one per page folder. 102 when locked. Deliberately
# raised to 103 on 2026-12-27: commit 49da1a8 added the
# /air-conditioning-repairs-london/ folder, whose bare URL would otherwise 404 on IIS.
BARE_SLUG_COUNT = 103

# (url path, repo file, markers that must still be in that file)
PAGES = [
    ("/", "index.html", ("CD-HERO-KEYWORD-MATRIX", "CD-9-MONEY-KEYWORD-SILO-V47", "CD-HOMEPAGE-6-BLOG-HUB", "#business")),
    ("/fridge-repair-london/", "fridge-repair-london/index.html", ("CD-HERO-KEYWORD-MATRIX", "CD-9-MONEY-TECH-MATRIX-V47", "CD-9-MONEY-KEYWORD-SILO-V47", "#business")),
    ("/freezer-repair-london/", "freezer-repair-london/index.html", ("CD-HERO-KEYWORD-MATRIX", "CD-9-MONEY-TECH-MATRIX-V47", "CD-9-MONEY-KEYWORD-SILO-V47", "#business")),
    ("/commercial-fridge-repair-london/", "commercial-fridge-repair-london/index.html", ("CD-HERO-KEYWORD-MATRIX", "CD-9-MONEY-TECH-MATRIX-V47", "CD-9-MONEY-KEYWORD-SILO-V47", "#business")),
    ("/commercial-freezer-repair-london/", "commercial-freezer-repair-london/index.html", ("CD-HERO-KEYWORD-MATRIX", "CD-9-MONEY-TECH-MATRIX-V47", "CD-9-MONEY-KEYWORD-SILO-V47", "#business")),
    ("/cold-room-repair-london/", "cold-room-repair-london/index.html", ("CD-HERO-KEYWORD-MATRIX", "CD-9-MONEY-TECH-MATRIX-V47", "CD-9-MONEY-KEYWORD-SILO-V47", "#business")),
    ("/catering-repair-london/", "catering-repair-london/index.html", ("CD-HERO-KEYWORD-MATRIX", "CD-9-MONEY-TECH-MATRIX-V47", "CD-9-MONEY-KEYWORD-SILO-V47", "#business")),
    ("/commercial-appliances-repair-london/", "commercial-appliances-repair-london/index.html", ("CD-HERO-KEYWORD-MATRIX", "CD-9-MONEY-TECH-MATRIX-V47", "CD-9-MONEY-KEYWORD-SILO-V47", "#business")),
    ("/air-conditioning-repair-london/", "air-conditioning-repair-london/index.html", ("CD-HERO-KEYWORD-MATRIX", "CD-9-MONEY-TECH-MATRIX-V47", "CD-9-MONEY-KEYWORD-SILO-V47", "#business")),
    ("/cellar-cooler-repair-london/", "cellar-cooler-repair-london/index.html", ("CD-HERO-KEYWORD-MATRIX", "CD-9-MONEY-TECH-MATRIX-V47", "CD-9-MONEY-KEYWORD-SILO-V47", "#business")),
]

# Bare slug -> somewhere else, on purpose. A self-slash rule here would be a second hop.
LEGACY_ELSEWHERE = (
    ("walk-in-cold-room-repair-london", "/cold-room-repair-london/"),
    ("cold-room-repairs-london", "/cold-room-repair-london/"),
    ("commercial-dishwasher-repair-london", "/commercial-catering-repair-london/"),
    ("about", "/about-us/"),
    ("news", "/blog/"),
)

PIPELINES = (
    "auto-seo.aspx",
    ".github/workflows/auto-seo-nightly.yml",
    ".github/workflows/site-backup-48h.yml",
    "tools/backup_site.py",
    "tools/live_production_audit.py",
    "tools/seo_integrity_check.py",
)


def page_gaps(text: str, markers: tuple[str, ...]) -> list[str]:
    return [m for m in markers if m not in text]


def sitemap_gaps(text: str, name: str = "sitemap.xml") -> list[str]:
    locs = len(re.findall(r"<loc>", text))
    if locs != SITEMAP_URL_COUNT:
        return ["%s has %d <loc> URLs, want %d" % (name, locs, SITEMAP_URL_COUNT)]
    return []


def bare_slugs(web_config: str) -> list[str]:
    return re.findall(r'<rule name="Bare slug to slash: ([a-z0-9-]+)"', web_config)


def redirect_gaps(htaccess: str, web_config: str) -> list[str]:
    gaps = []
    slugs = bare_slugs(web_config)
    if len(slugs) != BARE_SLUG_COUNT or len(set(slugs)) != BARE_SLUG_COUNT:
        gaps.append("web.config has %d bare-slug rules, want %d unique" % (len(slugs), BARE_SLUG_COUNT))
    for slug in slugs:
        rule = "RewriteRule ^%s$ /%s/ [R=301,L]" % (slug, slug)
        if rule not in htaccess:
            gaps.append(".htaccess missing " + rule)
        if ('<match url="^%s$" ignoreCase="true" />' % slug) not in web_config:
            gaps.append("web.config missing match for " + slug)
    for slug, target in LEGACY_ELSEWHERE:
        if target not in htaccess or target not in web_config:
            gaps.append("legacy target %s missing for %s" % (target, slug))
        self_rule = "RewriteRule ^%s$ /%s/ [R=301,L]" % (slug, slug)
        if self_rule in htaccess:
            gaps.append("self-slash rule would chain " + slug)
    return gaps


def pipeline_gaps(root: Path) -> list[str]:
    gaps = []
    for rel in PIPELINES:
        if not (root / rel).is_file():
            gaps.append("missing " + rel)
    aspx = root / "auto-seo.aspx"
    if aspx.is_file():
        text = aspx.read_text(encoding="utf-8", errors="replace")
        if "V4.9" not in text:
            gaps.append("auto-seo.aspx is not V4.9")
        if "ContentDiffers" not in text:
            gaps.append("auto-seo.aspx missing ContentDiffers")
    return gaps


def check(root: Path = ROOT) -> list[str]:
    problems = []
    for url, rel, markers in PAGES:
        path = root / rel
        if not path.is_file():
            problems.append("missing %s (%s)" % (rel, url))
            continue
        gaps = page_gaps(path.read_text(encoding="utf-8", errors="replace"), markers)
        if gaps:
            problems.append("%s missing %s" % (url, ", ".join(gaps)))
    ht = root / ".htaccess"
    wc = root / "web.config"
    for rel in ("sitemap.xml", "colddirect-public-html/sitemap.xml"):
        sm = root / rel
        if not sm.is_file():
            problems.append("missing " + rel)
        else:
            problems.extend(sitemap_gaps(sm.read_text(encoding="utf-8", errors="replace"), rel))
    if not ht.is_file() or not wc.is_file():
        problems.append("missing .htaccess or web.config")
    else:
        problems.extend(redirect_gaps(ht.read_text(encoding="utf-8"), wc.read_text(encoding="utf-8")))
        mirror_wc = root / "colddirect-public-html" / "web.config"
        if mirror_wc.is_file() and bare_slugs(mirror_wc.read_text(encoding="utf-8")) != bare_slugs(wc.read_text(encoding="utf-8")):
            problems.append("web.config mirror does not match root")
    problems.extend(pipeline_gaps(root))
    return problems


def report(problems: list[str]) -> str:
    lines = [
        "LOCKED #1 money pages + homepage: markers present. SKIP title, H1 and meta description edits until %s." % COOLDOWN_UNTIL,
        "LOCKED #2 trailing-slash 301s (87e96a0, 5aad3d0): %d bare-slug rules plus the legacy single-hop aliases. SKIP .htaccess and web.config redirect edits." % BARE_SLUG_COUNT,
        "LOCKED #3 pipelines: auto-seo.aspx V4.9, 24h nightly, 48h backup, live_production_audit.py. SKIP rebuilding them.",
        "LOCKED #4 sitemap.xml and colddirect-public-html/sitemap.xml mirror: each exactly %d <loc> URLs (131 live-audited 2026-10-31 all 200 OK + self-canonical; 136 since 2026-11-01 Phase-3 district pages: Soho, Shoreditch, Canary Wharf, Park Royal, Mayfair; 137 after /cellar-repair-london/ on 2026-11-11; 136 since 2026-11-19 after retiring /blog/why-commercial-freezer-icing-up/ via 301 consolidation; 129 since 2026-12-03 after seven zero-record borough 301 consolidations; 132 since 2026-12-13 after three Package-4 B2B guides; 133 since 2026-12-15 after including /commercial-catering-repair-london/; 132 since 2026-12-30 after removing noindex /chiller-repairs-london/). SKIP sitemap edits unless the count is deliberately changed here." % SITEMAP_URL_COUNT,
    ]
    if problems:
        lines.append("REGRESSION: %d locked artifact(s) missing. Repair these; do not rebuild the milestone from scratch." % len(problems))
        lines.extend("  - " + p for p in problems)
    else:
        lines.append("check_locked_state: ALL LOCKS INTACT")
    return "\n".join(lines)


def selftest() -> None:
    assert page_gaps("CD-HERO-KEYWORD-MATRIX #business", ("CD-HERO-KEYWORD-MATRIX", "#business")) == []
    assert page_gaps("x", ("CD-HERO-KEYWORD-MATRIX",)) == ["CD-HERO-KEYWORD-MATRIX"]
    assert sitemap_gaps("<loc>a</loc>" * SITEMAP_URL_COUNT) == []
    assert any("want %d" % SITEMAP_URL_COUNT in g for g in sitemap_gaps("<loc>a</loc>" * (SITEMAP_URL_COUNT - 1)))
    good_wc = "\n".join(
        '<rule name="Bare slug to slash: slug-%02d" stopProcessing="true">\n<match url="^slug-%02d$" ignoreCase="true" />' % (i, i)
        for i in range(BARE_SLUG_COUNT)
    )
    good_ht = "\n".join("RewriteRule ^slug-%02d$ /slug-%02d/ [R=301,L]" % (i, i) for i in range(BARE_SLUG_COUNT))
    for slug, target in LEGACY_ELSEWHERE:
        good_ht += "\n# %s -> %s" % (slug, target)
        good_wc += "\n<!-- %s %s -->" % (slug, target)
    assert redirect_gaps(good_ht, good_wc) == []
    chained = good_ht + "\nRewriteRule ^about$ /about/ [R=301,L]"
    assert any("chain about" in g for g in redirect_gaps(chained, good_wc))
    short = good_wc.replace('slug-00', "slug-xx", 1)
    assert any("%d unique" % BARE_SLUG_COUNT in g or "missing" in g for g in redirect_gaps(good_ht, short))
    print("check_locked_state selftest OK (7 checks)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()
    if args.selftest:
        selftest()
        return 0
    problems = check()
    print(report(problems))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
