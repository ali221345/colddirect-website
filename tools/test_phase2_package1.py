#!/usr/bin/env python3
"""Regression checks for the approved Phase 2 Package 1 HTML edits."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "commercial-fridge-repair-london": "Prep counter and multideck faults we diagnose",
    "commercial-freezer-repair-london": "Defrost, door-heater and stock-safety checks",
    "cold-room-repair-london": "Airflow, panel seals and rooftop condenser checks",
    "fridge-repair-london": None,
    "freezer-repair-london": None,
    "catering-repair-london": "Catering refrigeration checks during service",
    "commercial-catering-repair-london": "Kitchen refrigeration fleet fault diagnosis",
    "cellar-cooler-repair-london": None,
}


def marked_block(raw, marker):
    match = re.search(
        rf"<!--\s*{re.escape(marker)}\s*-->(.*?)<!--\s*/{re.escape(marker)}\s*-->",
        raw,
        re.I | re.S,
    )
    return match.group(1) if match else ""


def anchor_text(anchor_html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", anchor_html)).strip().lower()


def anchors(html):
    return re.findall(r"<a\b[^>]*>.*?</a\s*>", html, re.I | re.S)


def catering_trade_block(raw):
    match = re.search(
        r"<!--\s*CD-CRO-CATERING-TRADE\s*-->(.*?)(?=<!--\s*CD-CRO-)",
        raw,
        re.I | re.S,
    )
    return re.sub(r"\s+", " ", match.group(1)).strip() if match else ""


class Phase2Package1Test(unittest.TestCase):
    def page_files(self, slug):
        return [
            ROOT / slug / "index.html",
            ROOT / "colddirect-public-html" / slug / "index.html",
        ]

    def test_money_silos_have_at_most_three_relevant_links(self):
        for slug in PAGES:
            for path in self.page_files(slug):
                with self.subTest(page=slug, file=str(path)):
                    raw = path.read_text(encoding="utf-8")
                    silo = marked_block(raw, "CD-9-MONEY-KEYWORD-SILO-V47")
                    self.assertTrue(silo, "money silo must be retained")
                    count = len(anchors(silo))
                    self.assertLessEqual(count, 3)
                    self.assertGreater(count, 0)

    def test_catering_anchor_uses_the_correct_service_url(self):
        for slug in PAGES:
            for path in self.page_files(slug):
                with self.subTest(page=slug, file=str(path)):
                    raw = path.read_text(encoding="utf-8")
                    matching = [a for a in anchors(raw) if anchor_text(a) == "commercial catering repair london"]
                    for anchor in matching:
                        self.assertNotIn('href="/commercial-appliances-repair-london/"', anchor)
                    if slug == "commercial-catering-repair-london":
                        self.assertFalse(any('href="/commercial-catering-repair-london/"' in a for a in matching))
                    else:
                        self.assertTrue(any('href="/commercial-catering-repair-london/"' in a for a in matching))

    def test_commercial_catering_anchor_mesh_is_removed(self):
        for path in self.page_files("commercial-catering-repair-london"):
            with self.subTest(file=str(path)):
                raw = path.read_text(encoding="utf-8")
                self.assertNotIn("CD-INTERNAL-ANCHOR-MESH-V5", raw)

    def test_repeated_breakdown_block_is_replaced_with_page_specific_copy(self):
        for slug, expected_heading in PAGES.items():
            if not expected_heading or slug in {"catering-repair-london", "commercial-catering-repair-london"}:
                continue
            for path in self.page_files(slug):
                with self.subTest(page=slug, file=str(path)):
                    raw = path.read_text(encoding="utf-8")
                    self.assertNotIn("Common Commercial Breakdowns We Fix Same-Day", raw)
                    self.assertIn(expected_heading, raw)

    def test_catering_trade_blocks_are_unique(self):
        for slug in ["catering-repair-london", "commercial-catering-repair-london"]:
            for path in self.page_files(slug):
                with self.subTest(page=slug, file=str(path)):
                    raw = path.read_text(encoding="utf-8")
                    self.assertNotIn("Specialist Commercial Catering Refrigeration &amp; Pub Cellar", raw)
                    self.assertIn(PAGES[slug], raw)
        for mirror in [ROOT, ROOT / "colddirect-public-html"]:
            first = catering_trade_block((mirror / "catering-repair-london" / "index.html").read_text(encoding="utf-8"))
            second = catering_trade_block((mirror / "commercial-catering-repair-london" / "index.html").read_text(encoding="utf-8"))
            self.assertTrue(first)
            self.assertTrue(second)
            self.assertNotEqual(first, second)


if __name__ == "__main__":
    unittest.main()
