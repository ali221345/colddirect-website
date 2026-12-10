#!/usr/bin/env python3
"""Regression checks for the staged Phase 3 cannibalization repair."""
from __future__ import annotations

import html as html_lib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT / "colddirect-public-html"
HUB = "/commercial-fridge-repair-london/"
HUB_URL = "https://www.colddirect.co.uk/commercial-fridge-repair-london/"

EXPECTED = {
    "polar-fridge-repair-london": {
        "title": "Polar Refrigeration Engineers London | ColdDirect",
        "h1": "Polar Commercial Refrigeration Engineers in London",
    },
    "adexa-fridge-repair-london": {
        "title": "Adexa Cabinet & Prep Counter Repairs London | ColdDirect",
        "h1": "Adexa Cabinet & Prep Counter Engineers in London",
    },
    "williams-fridge-repair-london": {
        "title": "Williams Refrigeration Engineers London | ColdDirect",
        "h1": "Williams Cabinet, Counter & Display Fridge Engineers",
    },
    "gram-fridge-repair-london": {
        "title": "Gram Cabinet & Prep Fridge Engineers London | ColdDirect",
        "h1": "Gram Cabinet & Prep Fridge Engineers in London",
    },
    "brands": {"h1": "Commercial Refrigeration Brands We Repair in London"},
    "refrigeration-brands-repair-london": {
        "title": "Trade Refrigeration Brand Engineers London | ColdDirect",
        "h1": "Multi-Brand Commercial Refrigeration Engineers in London",
    },
    "commercial-fridge-repair-central-london": {
        "title": "Central London Commercial Refrigeration Engineers | ColdDirect",
        "h1": "Commercial Refrigeration Engineers in Central London",
    },
    "commercial-fridge-repair-north-london": {
        "title": "North London Commercial Refrigeration Engineers | ColdDirect",
        "h1": "Commercial Refrigeration Engineers in North London",
    },
    "commercial-refrigeration-repair-ealing": {},
    "commercial-refrigeration-repair-city-of-london": {},
}

RETIRED = [
    "/commercial-fridge-repair-east-london/",
    "/commercial-refrigeration-repair-willesden/",
    "/commercial-refrigeration-repair-harlesden/",
]


def read(path: Path) -> str:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return handle.read()


def variants(slug: str) -> list[Path]:
    candidates = [
        ROOT / f"{slug}.html",
        ROOT / slug / "index.html",
        MIRROR / f"{slug}.html",
        MIRROR / slug / "index.html",
    ]
    paths = [path for path in candidates if path.is_file()]
    if not paths:
        raise AssertionError(f"No HTML variants found for {slug}")
    return paths


def clean(value: str) -> str:
    return re.sub(r"\s+", " ", html_lib.unescape(re.sub(r"<[^>]+>", "", value))).strip()


def title(raw: str) -> str:
    match = re.search(r"<title>(.*?)</title>", raw, re.I | re.S)
    return clean(match.group(1)) if match else ""


def h1(raw: str) -> str:
    match = re.search(r"<h1\b[^>]*>(.*?)</h1>", raw, re.I | re.S)
    return clean(match.group(1)) if match else ""


def anchors(raw: str, href: str | None = None) -> list[re.Match]:
    pattern = re.compile(r"<a\b[^>]*>.*?</a\s*>", re.I | re.S)
    matches = list(pattern.finditer(raw))
    if href is None:
        return matches
    return [match for match in matches if re.search(r"\bhref=['\"]" + re.escape(href) + r"['\"]", match.group(0), re.I)]


class Phase3CannibalizationTest(unittest.TestCase):
    def test_homepage_brand_metadata_and_descriptive_hub_links(self):
        for path in [ROOT / "index.html", MIRROR / "index.html"]:
            with self.subTest(file=str(path)):
                raw = read(path)
                self.assertEqual(title(raw), "Commercial Refrigeration & AC Engineers London | ColdDirect")
                self.assertEqual(
                    h1(raw),
                    "Commercial Refrigeration & Air Conditioning Engineers London – 24/7 Repair & Service",
                )
                self.assertIn(
                    "Commercial refrigeration &amp; air conditioning engineers in London. 24/7 emergency repair &amp; service, fixed-rate quotes, F-Gas certified. Call 0203 952 4822.",
                    raw,
                )
                self.assertIn("Choose the right London refrigeration engineer for your equipment", raw)
                self.assertNotIn("Commercial Refrigeration Repair London - 24/7 Emergency", raw)
                for question in [
                    "Which engineer should I call for a commercial fridge cabinet?",
                    "How do I book a trade fridge engineer in London?",
                    "How do I book a trade freezer engineer in London?",
                ]:
                    self.assertEqual(raw.count(question), 2, "visible FAQ and FAQPage schema must agree")
                expected_anchors = {
                    "/commercial-fridge-repair-london/": "commercial fridge cabinet engineers",
                    "/fridge-repair-london/": "trade fridge engineers",
                    "/freezer-repair-london/": "commercial freezer engineers",
                    "/cold-room-repair-london/": "walk-in cold room engineers",
                }
                for href, label in expected_anchors.items():
                    self.assertTrue(
                        any(clean(match.group(0)).lower() == label for match in anchors(raw, href)),
                        f"Missing descriptive homepage anchor: {href} / {label}",
                    )
                self.assertIn("CD-HERO-KEYWORD-MATRIX", raw)
                self.assertIn("CD-9-MONEY-KEYWORD-SILO-V47", raw)

    def test_competing_pages_have_realigned_intent_and_upward_hub_link(self):
        for slug, expected in EXPECTED.items():
            for path in variants(slug):
                with self.subTest(page=slug, file=str(path)):
                    raw = read(path)
                    if "title" in expected:
                        self.assertEqual(title(raw), expected["title"])
                    if "h1" in expected:
                        self.assertEqual(h1(raw), expected["h1"])
                    hub_links = anchors(raw, HUB)
                    self.assertTrue(hub_links, "upward commercial fridge hub link is required")
                    self.assertTrue(
                        any("london commercial fridge repair hub" == clean(match.group(0)).lower() for match in hub_links),
                        "descriptive upward hub anchor is required",
                    )
                    canonical = f"https://www.colddirect.co.uk/{slug}/"
                    self.assertEqual(len(re.findall(r"<link\b[^>]*rel=['\"]canonical['\"][^>]*>", raw, re.I)), 1)
                    self.assertIn(f'href="{canonical}"', raw)
                    self.assertNotIn("same day commercial fridge repairs London", raw)

    def test_residual_retired_links_are_zero_on_all_hub_variants(self):
        for path in variants("commercial-fridge-repair-london"):
            with self.subTest(file=str(path)):
                raw = read(path)
                for url in RETIRED:
                    self.assertNotIn(url, raw)

    def test_json_ld_and_document_structure_remain_valid(self):
        paths = [ROOT / "index.html", MIRROR / "index.html"]
        for slug in EXPECTED:
            paths.extend(variants(slug))
        paths.extend(variants("commercial-fridge-repair-london"))
        for path in paths:
            with self.subTest(file=str(path)):
                raw = read(path)
                scripts = re.findall(
                    r"<script[^>]+type=['\"]application/ld\+json['\"][^>]*>(.*?)</script>",
                    raw,
                    re.I | re.S,
                )
                self.assertTrue(scripts, "JSON-LD blocks must be retained")
                for script in scripts:
                    json.loads(script)
                self.assertEqual(raw.lower().count("<footer"), raw.lower().count("</footer>"))
                self.assertEqual(raw.lower().count("<section"), raw.lower().count("</section>"))

    def test_existing_root_and_mirror_variants_are_byte_identical(self):
        for slug in list(EXPECTED) + ["commercial-fridge-repair-london"]:
            for relative in [Path(f"{slug}.html"), Path(slug) / "index.html"]:
                root_file = ROOT / relative
                mirror_file = MIRROR / relative
                if root_file.is_file() and mirror_file.is_file():
                    with self.subTest(variant=str(relative)):
                        self.assertEqual(read(root_file), read(mirror_file))


if __name__ == "__main__":
    unittest.main()
