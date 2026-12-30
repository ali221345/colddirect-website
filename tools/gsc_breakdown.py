#!/usr/bin/env python3
"""READ-ONLY Search Console breakdown by day, country, device and query for a chosen date range.

  python tools/gsc_breakdown.py              needs GSC_CREDENTIALS_JSON, START_DATE and END_DATE (YYYY-MM-DD)
  python tools/gsc_breakdown.py --selftest   offline test, no credentials

Run by .github/workflows/gsc-breakdown.yml (manual only). It never submits, pings or changes anything.
The repository is public, so anyone can read the output: it prints totals only, never credentials.
Google withholds rare queries, so query rows never add up to the daily totals.
Manual actions are not available through any Google API and must be checked in Search Console itself.
"""
from __future__ import annotations

import os
import sys
import urllib.parse
from collections import defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gsc_weekly_report as gw  # noqa: E402

QUERIES = ("fridge repair london", "commercial fridge repair london", "cold room repair london", "freezer repair london")
MAX_DAYS = 120


def parse_range(start: str, end: str) -> tuple[date, date]:
    s, e = date.fromisoformat(start.strip()), date.fromisoformat(end.strip())
    if e < s or (e - s).days >= MAX_DAYS:
        raise ValueError("END_DATE must be on or after START_DATE, and the range at most %d days" % MAX_DAYS)
    return s, e


def table(title: str, head: str, rows: list[tuple[str, gw.Agg]]) -> list[str]:
    out = ["## " + title, "", "| %s | Clicks | Impressions | CTR | Position |" % head, "|---|---:|---:|---:|---:|"]
    out += ["| %s | %s | %s | %s | %s |" % (gw.esc(k), gw.n(a.clicks), gw.n(a.impressions), gw.pct(a.ctr), gw.pos_s(a.pos))
            for k, a in rows]
    return out + [""]


def grouped(rows: list[dict], i: int = 0) -> dict[str, gw.Agg]:
    d: dict[str, gw.Agg] = defaultdict(gw.Agg)
    for r in rows:
        d[r["keys"][i]].add(r["clicks"], r["impressions"], r["position"])
    return d


def build(gsc, s: date, e: date) -> str:
    out = ["# Search Console breakdown: %s to %s" % (s, e), ""]
    out += table("By day", "Date", sorted(grouped(gsc.fetch(s, e, ["date"])).items()))
    by_clicks = lambda d: sorted(d.items(), key=lambda kv: (-kv[1].clicks, -kv[1].impressions))  # noqa: E731
    out += table("By country (top 10)", "Country", by_clicks(grouped(gsc.fetch(s, e, ["country"])))[:10])
    out += table("By device", "Device", by_clicks(grouped(gsc.fetch(s, e, ["device"]))))
    dc: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
    for r in gsc.fetch(s, e, ["date", "country", "device"]):
        dc[r["keys"][0]]["%s %s" % (r["keys"][1], r["keys"][2])] += r["clicks"]
    out += ["## Clicks by day, country and device", "", "| Date | Clicks |", "|---|---|"]
    out += ["| %s | %s |" % (d, ", ".join("%s %d" % (k, v) for k, v in sorted(m.items(), key=lambda kv: -kv[1]) if v) or "0")
            for d, m in sorted(dc.items())]
    dq = gsc.fetch(s, e, ["date", "query"])
    out += ["", "## Main queries by day (clicks/impressions @ position)", "",
            "| Date | " + " | ".join(QUERIES) + " |", "|---|" + "---|" * len(QUERIES)]
    cell = {(r["keys"][0], r["keys"][1]): r for r in dq}
    for d in sorted({r["keys"][0] for r in dq}):
        out.append("| %s | " % d + " | ".join(
            "%d/%d @ %.1f" % (c["clicks"], c["impressions"], c["position"]) if (c := cell.get((d, q))) else "-" for q in QUERIES) + " |")
    return "\n".join(out) + "\n"


def sitemaps(session, site: str) -> str:
    r = session.get("https://www.googleapis.com/webmasters/v3/sites/%s/sitemaps" % urllib.parse.quote(site, safe=""), timeout=30)
    if r.status_code != 200:
        return "\n## Sitemaps\n\nCould not be read (HTTP %s).\n" % r.status_code
    out = ["", "## Sitemaps", "", "| Sitemap | Last downloaded | Errors | Warnings |", "|---|---|---:|---:|"]
    for m in r.json().get("sitemap", []):
        out.append("| %s | %s | %s | %s |" % (gw.esc(m.get("path", "")), m.get("lastDownloaded", "-"), m.get("errors", 0), m.get("warnings", 0)))
    return "\n".join(out) + "\n"


def main() -> int:
    try:
        s, e = parse_range(os.environ.get("START_DATE", ""), os.environ.get("END_DATE", ""))
    except ValueError as exc:
        print("Invalid date range: %s" % gw.esc(str(exc)))
        return 1
    from google.auth.transport.requests import AuthorizedSession
    from request_indexing import get_credentials
    session = AuthorizedSession(get_credentials())
    try:
        site = gw.detect_property(session)
        text = build(gw.Gsc(session, site), s, e) + sitemaps(session, site)
    except gw.GscError as exc:
        print("Search Console error: %s" % exc)
        return 1
    print(text)
    if gw.SUMMARY_PATH:
        with open(gw.SUMMARY_PATH, "a", encoding="utf-8") as f:
            f.write(text)
    return 0


def selftest() -> None:
    class Fake:
        def fetch(self, s, e, dims):
            v = {"date": "2026-10-25", "country": "gbr", "device": "MOBILE", "query": QUERIES[0]}
            return [{"keys": [v[d] for d in dims], "clicks": 3, "impressions": 10, "position": 9.5}]

    text = build(Fake(), date(2026, 10, 19), date(2026, 11, 9))
    assert "| 2026-10-25 | 3 | 10 | 30.00% | 9.5 |" in text and "| 2026-10-25 | gbr MOBILE 3 |" in text
    assert "3/10 @ 9.5 | - | - | - |" in text
    for bad in (("2026-11-09", "2026-10-19"), ("2026-01-01", "2026-12-31"), ("", "")):
        try:
            parse_range(*bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    print("gsc_breakdown selftest OK")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        sys.exit(main())
