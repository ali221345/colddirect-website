#!/usr/bin/env python3
"""Regression checks for document-supported credentials and supplied work photos."""
from __future__ import annotations

import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT / "colddirect-public-html"
CORE = [
    "commercial-fridge-repair-london",
    "commercial-freezer-repair-london",
    "cold-room-repair-london",
    "fridge-repair-london",
    "freezer-repair-london",
    "catering-repair-london",
    "commercial-catering-repair-london",
    "cellar-cooler-repair-london",
    "commercial-appliances-repair-london",
]
PAGES = ["index.html", "about-us/index.html"] + [f"{slug}/index.html" for slug in CORE]
KITCHEN_PAGES = {
    "commercial-fridge-repair-london/index.html",
    "fridge-repair-london/index.html",
    "catering-repair-london/index.html",
    "commercial-catering-repair-london/index.html",
}
IMAGES = {
    "commercial-kitchen-refrigerated-prep-counter.webp": (900, 1200),
    "walk-in-cold-room-condensing-unit.webp": (675, 1200),
    "walk-in-cold-room-interior-racking.webp": (900, 1200),
    "cold-room-base-frame-layout.webp": (900, 1200),
    "cold-room-base-frame-assembly.webp": (900, 1200),
    "cold-room-insulated-wall-panels.webp": (900, 1200),
    "cold-room-panel-installation.webp": (900, 1200),
    "cold-room-floor-installation.webp": (900, 1200),
}
SCRIPT_RE = re.compile(
    r'<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
    re.I | re.S,
)


class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.ignored = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style"}:
            self.ignored += 1

    def handle_endtag(self, tag):
        if tag in {"script", "style"} and self.ignored:
            self.ignored -= 1

    def handle_data(self, data):
        if not self.ignored:
            self.parts.append(data)


class EvidenceIntegrationTests(unittest.TestCase):
    def read(self, relative: str) -> str:
        return (ROOT / relative).read_text(encoding="utf-8")

    def business_schema(self, relative: str) -> dict:
        matches = []
        for raw in SCRIPT_RE.findall(self.read(relative)):
            data = json.loads(raw)
            if data.get("@id") == "https://www.colddirect.co.uk/#business":
                matches.append(data)
        self.assertEqual(len(matches), 1, relative)
        return matches[0]

    def test_every_target_page_has_precise_visible_credentials(self):
        for prefix in ("", "colddirect-public-html/"):
            for page in PAGES:
                relative = prefix + page
                text = self.read(relative)
                normalized = re.sub(r"\s+", " ", text)
                self.assertEqual(text.count('data-verification-state="verified"'), 1, relative)
                self.assertGreaterEqual(text.count("CBDL485619"), 2, relative)  # HTML and JSON-LD
                self.assertIn("Awarded 15 July 2015", normalized, relative)
                self.assertIn("Passed 10 May 2023", normalized, relative)
                self.assertIn("27 Felixstowe Road, Enfield, London N9 0DX", text, relative)
                self.assertIn('/css/cd-evidence.css?v=20261206a', text, relative)
                self.assertNotIn("REF1020468", text, relative)
                self.assertNotIn("PL-PSC10003397372", text, relative)
                visible = VisibleText()
                visible.feed(text)
                self.assertNotIn("TODO_VERIFIED_DATA", " ".join(visible.parts), relative)

    def test_business_schema_names_the_individual_record_holder(self):
        for page in PAGES:
            business = self.business_schema(page)
            employee = business.get("employee", {})
            self.assertEqual(employee.get("name"), "Ali Hossein Khorani", page)
            self.assertEqual(employee.get("identifier", {}).get("value"), "CBDL485619", page)
            credentials = employee.get("hasCredential", [])
            self.assertEqual(len(credentials), 2, page)
            self.assertTrue(all(item.get("@type") == "EducationalOccupationalCredential" for item in credentials), page)
            self.assertNotIn("REF1020468", json.dumps(business), page)
            self.assertNotIn("SafeContractor", json.dumps(business), page)

    def test_only_matching_pages_receive_each_gallery(self):
        kitchen = "/images/commercial-kitchen-refrigerated-prep-counter.webp"
        cold_room_assets = [f"/images/{name}" for name in IMAGES if name != kitchen.split("/")[-1]]
        for prefix in ("", "colddirect-public-html/"):
            for page in PAGES:
                relative = prefix + page
                text = self.read(relative)
                expected_kitchen = 1 if page in KITCHEN_PAGES else 0
                self.assertEqual(text.count(f'src="{kitchen}"'), expected_kitchen, relative)
                expected_cold_room = 1 if page == "cold-room-repair-london/index.html" else 0
                for asset in cold_room_assets:
                    self.assertEqual(text.count(f'src="{asset}"'), expected_cold_room, relative)
                if expected_kitchen or expected_cold_room:
                    self.assertEqual(text.count('class="cd-work-gallery cd-evidence"'), 1, relative)
                    self.assertNotIn("TODO_VERIFIED_DATA", text.split('class="cd-work-gallery cd-evidence"', 1)[1].split("</section>", 1)[0], relative)

    def test_homepage_footer_no_longer_claims_unsupplied_accreditations(self):
        for prefix in ("", "colddirect-public-html/"):
            text = self.read(prefix + "index.html")
            trust = text.split("Verified engineer credentials", 1)[1].split("</section>", 1)[0]
            self.assertNotIn("REFCOM Registered", trust)
            self.assertNotIn("SafeContractor Approved", trust)
            self.assertNotIn("2,000+ Commercial Jobs Completed", trust)
            self.assertIn("CBDL485619", trust)

    def test_images_are_optimized_stripped_webp_and_mirrored(self):
        for name, dimensions in IMAGES.items():
            root_image = ROOT / "images" / name
            mirror_image = MIRROR / "images" / name
            self.assertTrue(root_image.is_file(), name)
            self.assertEqual(root_image.read_bytes(), mirror_image.read_bytes(), name)
            self.assertLess(root_image.stat().st_size, 250_000, name)
            with Image.open(root_image) as image:
                self.assertEqual(image.format, "WEBP", name)
                self.assertEqual(image.size, dimensions, name)
                self.assertFalse(image.getexif(), name)

    def test_root_and_mirror_html_css_and_assets_match(self):
        for page in PAGES:
            self.assertEqual((ROOT / page).read_bytes(), (MIRROR / page).read_bytes(), page)
        self.assertEqual(
            (ROOT / "css/cd-evidence.css").read_bytes(),
            (MIRROR / "css/cd-evidence.css").read_bytes(),
        )


if __name__ == "__main__":
    unittest.main()
