#!/usr/bin/env python3
"""Submit only page URLs changed between two commits to IndexNow."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://www.colddirect.co.uk"
HOST = "www.colddirect.co.uk"
KEY_FILE = ROOT / "09f0efc65468d3e8598408ac29953023.txt"
SITEMAP_FILE = ROOT / "sitemap.xml"
ENDPOINT = "https://api.indexnow.org/indexnow"
MIRROR_PREFIX = "colddirect-public-html/"
PRIVATE_ROOTS = {
    ".github",
    ".cursor",
    ".vercel",
    ".vscode",
    "_wa_src",
    "agent",
    "docs",
    "images",
    "logs",
    "node_modules",
    "plesk-hero-upload",
    "plesk-upload",
    "scripts",
    "tools",
}


def parse_sitemap(path: Path) -> list[str]:
    """Retained for sitemap tooling compatibility; submissions never use it."""
    root = ET.parse(path).getroot()
    return [node.text.strip() for node in root.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url/{http://www.sitemaps.org/schemas/sitemap/0.9}loc") if node.text]


def page_urls_from_paths(paths: list[str]) -> list[str]:
    """Map changed public HTML files to canonical URLs, without mirror duplicates."""
    urls = []
    for raw_path in paths:
        path = raw_path.strip().replace("\\", "/")
        if path.startswith(MIRROR_PREFIX):
            path = path[len(MIRROR_PREFIX):]
        if not path.lower().endswith(".html") or path.startswith(("/", "../")):
            continue
        parts = PurePosixPath(path).parts
        if not parts or ".." in parts or "node_modules" in parts:
            continue
        if parts[0] in PRIVATE_ROOTS or parts[-1].startswith("gsc-analysis-"):
            continue
        if path == "index.html":
            url = SITE + "/"
        elif path.endswith("/index.html"):
            url = SITE + "/" + path[:-len("index.html")]
        else:
            url = SITE + "/" + path[:-len(".html")] + "/"
        if url not in urls:
            urls.append(url)
    return urls


def changed_page_urls(before: str, after: str, runner=None) -> list[str]:
    """Return public page URLs changed in the commit range; never fall back to all URLs."""
    if not before or not after or set(before) == {"0"} or set(after) == {"0"}:
        return []
    command = [
        "git", "diff", "--name-only", "--diff-filter=ACMRD", "--no-renames",
        before, after, "--", "*.html",
    ]
    if runner is None:
        runner = lambda cmd: subprocess.check_output(cmd, cwd=ROOT, text=True)
    try:
        output = runner(command)
    except (OSError, subprocess.CalledProcessError):
        return []
    return page_urls_from_paths(output.splitlines())


def build_payload(key: str, urls: list[str]) -> dict:
    if not re.fullmatch(r"[0-9a-f]{32}", key):
        raise ValueError("IndexNow key must be exactly 32 lowercase hexadecimal characters")
    unique = list(dict.fromkeys(urls))
    if not unique or any(not url.startswith(SITE + "/") for url in unique):
        raise ValueError("URL list must contain only Cold Direct URLs and cannot be empty")
    return {
        "host": HOST,
        "key": key,
        "keyLocation": f"{SITE}/{key}.txt",
        "urlList": unique,
    }


def submit_indexnow(payload: dict, urlopen=urllib.request.urlopen) -> int:
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "ColdDirect-IndexNow/1.0"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=30) as response:
            status = response.status
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"IndexNow returned HTTP {exc.code}") from exc
    if status not in (200, 202):
        raise RuntimeError(f"IndexNow returned HTTP {status}")
    return status


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", required=True, help="Previously deployed commit")
    parser.add_argument("--after", required=True, help="Currently deployed commit")
    parser.add_argument("--dry-run", action="store_true", help="Build and validate the payload without sending it")
    args = parser.parse_args()

    urls = changed_page_urls(args.before, args.after)
    if not urls:
        print("IndexNow skipped: no changed public page URLs or no valid commit baseline")
        return 0
    key = KEY_FILE.read_text(encoding="ascii").strip()
    payload = build_payload(key, urls)
    print(f"IndexNow changed URLs: {len(payload['urlList'])}")
    if args.dry_run:
        print("Dry run: payload valid; no request sent")
        return 0
    status = submit_indexnow(payload)
    print(f"IndexNow submit: HTTP {status}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
