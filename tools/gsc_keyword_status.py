#!/usr/bin/env python3
"""READ-ONLY Search Console status for the 10 core keywords, their modifiers, and crawl state of key pages.

  python tools/gsc_keyword_status.py              needs GSC_CREDENTIALS_JSON
  python tools/gsc_keyword_status.py --selftest   offline test, no credentials

It never submits, pings or changes anything. The repository is public, so the output is public: totals only.
Google withholds rare queries, so query rows never add up to the page or site totals.
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gsc_breakdown as gb  # noqa: E402
import gsc_weekly_report as gw  # noqa: E402

KEYWORDS = ("cold room repair london", "commercial fridge repair london", "freezer repair london", "fridge repair london",
            "cellar repair london", "commercial freezer repair london", "catering repair london",
            "walk-in fridge repair london", "walk-in freezer repair london", "cooler cellar repair london")
MODIFIER = re.compile(r"\b(emergency|same.?day|servic\w*|24.?(7|hour)|urgent)\b")
ACTION = re.compile(r"\b(repairs?|repairing|servic\w*|emergency|engineers?|maintenance|breakdown|fix\w*)\b")
BASE = "https://www.colddirect.co.uk"
PAGES = ("/", "/cold-room-repair-london/", "/freezer-repair-london/", "/commercial-freezer-repair-london/",
         "/fridge-repair-london/", "/commercial-fridge-repair-london/", "/cellar-cooler-repair-london/", "/cellar-repair-london/",
         "/catering-repair-london/", "/walk-in-fridge-repair-london/", "/walk-in-freezer-repair-london/",
         "/commercial-catering-repair-london/", "/fridge-repairs-london", "/freezer-repairs-london", "/commercial-fridge-repairs-london")


def family(q: str) -> str | None:
    """Assign a query to the single most specific keyword family, or None."""
    q = q.lower().replace("-", " ")
    if not ACTION.search(q) or re.search(r"\b(sub ?zero|samsung|smeg|american|domestic|home)\b", q):
        return None
    walk, com = "walk in" in q, "commercial" in q
    if "cellar" in q:
        return "cellar (5 and 10)"
    if re.search(r"\b(cold ?rooms?)\b", q):
        return "cold room"
    if walk and re.search(r"\bfreezer", q):
        return "walk-in freezer"
    if walk and re.search(r"\b(fridge|chiller|cooler|refrigerat)", q):
        return "walk-in fridge"
    if "freezer" in q and "fridge" not in q:
        return "commercial freezer" if com else "freezer"
    if re.search(r"\b(fridge|refrigerator)", q):
        return "commercial fridge" if com else "fridge"
    return "catering" if "catering" in q else None


def cell(a: gw.Agg) -> str:
    return "%d/%d @ %.1f" % (a.clicks, a.impressions, a.pos) if a.impressions else "-"


def latest_day(gsc, today: date) -> date:
    return max(date.fromisoformat(r["keys"][0]) for r in gsc.fetch(today - timedelta(days=14), today, ["date"]))


def build(gsc, today: date) -> str:
    end = latest_day(gsc, today)
    d = timedelta
    periods = [("Latest 7d", end - d(6), end), ("Previous 7d", end - d(13), end - d(7)),
               ("Baseline 24-30 Dec", date(2026, 12, 24), date(2026, 12, 30)),
               ("Latest 28d", end - d(27), end), ("Previous 28d", end - d(55), end - d(28))]
    out = ["# Keyword status: data to %s" % end, ""] + ["- %s: %s to %s" % p for p in periods]
    data = [gsc.fetch(s, e, ["query"]) for _, s, e in periods]
    head = "| %s | " + " | ".join(p[0] for p in periods) + " |"
    sep = "|---" * (len(periods) + 1) + "|"
    out += ["", "Cells are clicks/impressions @ average position.", "", "## Site totals", "", head % "", sep,
            "| all | " + " | ".join(cell(gw.agg_from_rows(gsc.fetch(s, e, ["date"]))) for _, s, e in periods) + " |"]
    norm = lambda q: q.lower().replace("-", " ")  # noqa: E731
    out += ["", "## Exact keywords", "", head % "Keyword", sep]
    for k in KEYWORDS:
        out.append("| %s | " % k + " | ".join(cell(gw.agg_from_rows([r for r in rows if norm(r["keys"][0]) == norm(k)])) for rows in data) + " |")
    for title, want in (("All repair and service variants", False), ("Modifier queries only", True)):
        fam = [defaultdict(gw.Agg) for _ in data]
        for i, rows in enumerate(data):
            for r in rows:
                f = family(r["keys"][0])
                if f and (not want or MODIFIER.search(r["keys"][0].lower())):
                    fam[i][f].add(r["clicks"], r["impressions"], r["position"])
        out += ["", "## " + title, "", head % "Family", sep]
        out += ["| %s | " % f + " | ".join(cell(m[f]) for m in fam) + " |" for f in sorted({f for m in fam for f in m})]
    rows = sorted((r for r in data[3] if family(r["keys"][0]) and MODIFIER.search(r["keys"][0].lower())), key=lambda r: -r["impressions"])
    out += ["", "## Top modifier queries, latest 28d", ""] + ["- %s [%s]: %d/%d @ %.1f" % (gw.esc(r["keys"][0]), family(r["keys"][0]), r["clicks"], r["impressions"], r["position"]) for r in rows[:30]]
    out += ["", "## Pages shown for each exact keyword, latest 28d", ""]
    qp = gsc.fetch(periods[3][1], end, ["query", "page"])
    for k in KEYWORDS:
        hit = sorted((r for r in qp if norm(r["keys"][0]) == norm(k)), key=lambda r: -r["impressions"])[:5]
        out.append("- %s: %s" % (k, "; ".join("/%s %d/%d @ %.1f" % (gw.page_key(r["keys"][1]), r["clicks"], r["impressions"], r["position"]) for r in hit) or "none"))
    return "\n".join(out) + "\n"


def inspect(session, site: str) -> str:
    out = ["", "## URL inspection", "", "| URL | Verdict | Coverage | Last crawl | Fetch | Google canonical | Rich results |", "|---" * 7 + "|"]
    for p in PAGES:
        r = session.post("https://searchconsole.googleapis.com/v1/urlInspection/index:inspect", timeout=60,
                         json={"inspectionUrl": BASE + p, "siteUrl": site})
        if r.status_code != 200:
            out.append("| %s | HTTP %s | - | - | - | - | - |" % (p, r.status_code))
            continue
        res = r.json().get("inspectionResult", {})
        i, rich = res.get("indexStatusResult", {}), res.get("richResultsResult", {})
        issues = ["%s %s: %s" % (x.get("severity", ""), t.get("richResultType", ""), x.get("issueMessage", ""))
                  for t in rich.get("detectedItems", []) for it in t.get("items", []) for x in it.get("issues", [])]
        out.append("| %s | %s | %s | %s | %s | %s | %s %s %s |" % (p, i.get("verdict"), i.get("coverageState"), i.get("lastCrawlTime", "never"),
                   i.get("pageFetchState"), i.get("googleCanonical", "-").replace(BASE, ""), rich.get("verdict", "-"),
                   ", ".join(t.get("richResultType", "") for t in rich.get("detectedItems", [])), gw.esc("; ".join(sorted(set(issues))))))
    return "\n".join(out) + "\n"


def main() -> int:
    from google.auth.transport.requests import AuthorizedSession
    from request_indexing import get_credentials
    session = AuthorizedSession(get_credentials())
    try:
        site = gw.detect_property(session)
        print(build(gw.Gsc(session, site), date.today()))
        print(gb.sitemaps(session, site))
        print(inspect(session, site))
    except gw.GscError as exc:
        print("Search Console error: %s" % exc)
        return 1
    return 0


def selftest() -> None:
    for q, f in {"walk-in freezer repair london": "walk-in freezer", "commercial fridge servicing": "commercial fridge",
                 "cellar cooling repair": "cellar (5 and 10)", "fridge repair london": "fridge", "cold rooms london": None,
                 "freezer repair near me": "freezer", "catering equipment repair": "catering"}.items():
        assert family(q) == f, (q, family(q))

    class Fake:
        def fetch(self, s, e, dims):
            v = {"date": "2026-12-30", "query": KEYWORDS[0], "page": BASE + "/"}
            return [{"keys": [v[x] for x in dims], "clicks": 1, "impressions": 4, "position": 6.5}]

    assert "| cold room repair london | 1/4 @ 6.5 |" in build(Fake(), date(2027, 1, 1))
    print("gsc_keyword_status selftest OK")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        sys.exit(main())
