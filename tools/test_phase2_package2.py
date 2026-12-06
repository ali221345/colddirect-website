#!/usr/bin/env python3
"""Regression checks for the staged Package 2 changes."""
import re
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

import check_locked_state

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://www.colddirect.co.uk/"
REDIRECTS = {
    "cold-room-repair-edgware": "cold-room-repair-london",
    "cold-room-repair-tottenham": "cold-room-repair-london",
    "cold-room-repair-wembley": "cold-room-repair-london",
    "commercial-freezer-repair-tottenham": "commercial-freezer-repair-london",
    "commercial-fridge-repair-east-london": "commercial-fridge-repair-london",
    "commercial-refrigeration-repair-willesden": "commercial-fridge-repair-london",
    "commercial-refrigeration-repair-harlesden": "commercial-fridge-repair-london",
}
CORE_PAGES = [
    "commercial-fridge-repair-london",
    "commercial-freezer-repair-london",
    "cold-room-repair-london",
    "fridge-repair-london",
    "freezer-repair-london",
    "catering-repair-london",
    "commercial-catering-repair-london",
    "cellar-cooler-repair-london",
]
RETIRED_PATHS = {
    variant
    for slug in REDIRECTS
    for variant in (f"/{slug}", f"/{slug}/", f"/{slug}.html", f"/{slug}/index.html")
}


class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


class Anchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.hrefs.append(href)


def tracked_html():
    output = subprocess.check_output(["git", "ls-files", "*.html"], cwd=ROOT, text=True)
    return [line for line in output.splitlines() if line]


def source_base_url(relative_path):
    path = relative_path.replace("\\", "/")
    if path.startswith("colddirect-public-html/"):
        path = path[len("colddirect-public-html/"):]
    return urljoin(SITE, path)


class Package2Tests(unittest.TestCase):
    def test_single_hop_rules_exist_in_both_htaccess_files(self):
        for relative in (".htaccess", "colddirect-public-html/.htaccess"):
            text = (ROOT / relative).read_text(encoding="utf-8")
            self.assertIn("CD-PHASE2-ZERO-RECORD-CONSOLIDATION", text, relative)
            for source, target in REDIRECTS.items():
                rule = (
                    f"RewriteRule ^{source}(?:\\.html|/index\\.html|/)?$ "
                    f"/{target}/ [R=301,L]"
                )
                self.assertIn(rule, text, f"{relative}: {source}")
                self.assertLess(text.index(rule), text.index("# Generic .html -> slash canonical."), relative)

    def test_sitemaps_and_live_generator_exclude_all_retired_urls(self):
        for relative in ("sitemap.xml", "colddirect-public-html/sitemap.xml"):
            text = (ROOT / relative).read_text(encoding="utf-8")
            self.assertEqual(len(re.findall(r"<loc>", text)), 129, relative)
            for slug in REDIRECTS:
                self.assertNotIn(f"{SITE}{slug}/", text, relative)
        for relative in ("auto-seo.aspx", "colddirect-public-html/auto-seo.aspx"):
            text = (ROOT / relative).read_text(encoding="utf-8")
            match = re.search(r"HashSet<string> redirectedSlugs = .*?\);", text, re.S)
            self.assertIsNotNone(match, relative)
            block = match.group(0)
            for slug in REDIRECTS:
                self.assertIn(f'"{slug}"', block, f"{relative}: {slug}")
        self.assertEqual(check_locked_state.SITEMAP_URL_COUNT, 129)

    def test_no_tracked_html_anchor_targets_a_retired_url(self):
        offenders = []
        for relative in tracked_html():
            text = (ROOT / relative).read_text(encoding="utf-8", errors="replace")
            parser = Anchors()
            parser.feed(text)
            base = source_base_url(relative)
            for href in parser.hrefs:
                resolved = urlsplit(urljoin(base, href))
                if resolved.netloc in ("", "www.colddirect.co.uk") and resolved.path in RETIRED_PATHS:
                    offenders.append((relative, href))
        self.assertFalse(offenders, f"{len(offenders)} retired anchors remain; first: {offenders[:12]}")

    def test_core_pages_have_inert_verified_data_slots(self):
        for prefix in ("", "colddirect-public-html/"):
            for slug in CORE_PAGES:
                relative = f"{prefix}{slug}/index.html"
                text = (ROOT / relative).read_text(encoding="utf-8")
                self.assertIn("CD-VERIFIED-CREDENTIALS-SLOT-V1", text, relative)
                self.assertIn("CD-RECENT-LONDON-JOBS-SLOT-V1", text, relative)
                self.assertEqual(text.count('class="cd-job-log-entry"'), 2, relative)
                for label in (
                    "UK Companies House Registration Number",
                    "F-Gas / REFCOM Certificate Number",
                    "SafeContractor ID",
                    "27 Felixstowe Road, Enfield, London N9 0DX",
                    "Equipment Make/Model",
                    "Fault Diagnosed",
                    "Parts Fitted",
                    "Pull-Down Temp Verified",
                ):
                    self.assertIn(label, text, f"{relative}: {label}")
                self.assertIn("TODO_VERIFIED_DATA", text, relative)
                visible = VisibleText()
                visible.feed(text)
                self.assertNotIn("TODO_VERIFIED_DATA", " ".join(visible.parts), relative)
            about = (ROOT / f"{prefix}about-us/index.html").read_text(encoding="utf-8")
            self.assertIn("CD-VERIFIED-CREDENTIALS-SLOT-V1", about)
            self.assertIn("TODO_VERIFIED_DATA", about)

    def test_deploy_workflow_uses_full_history_and_changed_url_mode(self):
        workflow = (ROOT / ".github/workflows/deploy.yml").read_text(encoding="utf-8")
        self.assertIn("fetch-depth: 0", workflow)
        self.assertIn("Submit changed page URLs to IndexNow", workflow)
        self.assertIn("ping_indexnow.py --before", workflow)
        self.assertNotIn("Submit deployed sitemap URLs to IndexNow", workflow)


if __name__ == "__main__":
    unittest.main()
