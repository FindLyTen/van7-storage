#!/usr/bin/env python3
"""Check that every catalog URL still answers.

    python3 scripts/linkcheck.py                 # check data.json, print a summary
    python3 scripts/linkcheck.py --section ai    # one section only
    python3 scripts/linkcheck.py --json out.json # machine-readable report

A URL counts as alive when it answers 2xx/3xx. 403 and 429 are reported as
`blocked` — bot protection or rate limiting, not a dead link — and 5xx as
`error`. Only `dead` (404, 410, DNS failure, connection refused) should lead to
an entry being fixed or removed.

github.com URLs are checked through the GitHub API when GITHUB_TOKEN (or
GH_TOKEN) is set: that verifies sub-paths such as /tree/main/src/slack, which
a plain HTTP request happily answers with 200 even after the folder is gone.

A 404 on HEAD is retried with GET — several large sites answer 404 to HEAD
and 200 to a browser. Hosts in scripts/linkcheck-allow.txt are downgraded
from `dead` to `allowed` (still printed): they serve 404 to datacenter IPs
while being alive for real users, which the weekly CI run cannot tell apart
from a truly dead link without a human-verified exception.

Exit code 1 when at least one dead link is found, so CI can fail on it.
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures as cf
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}
DEAD_CODES = {404, 410}
GH_API = "https://api.github.com"
GH_URL = re.compile(r"^https?://(?:www\.)?github\.com/([^/]+)/([^/?#]+)(?:/([^/?#]+)(?:/([^?#]*))?)?/?$")
# First path segments that are site features, not repository owners.
GH_RESERVED = {
    "about", "apps", "blog", "collections", "contact", "copilot", "customer-stories", "dashboard",
    "enterprise", "events", "explore", "features", "issues", "join", "login", "marketplace",
    "new", "notifications", "orgs", "pricing", "pulls", "readme", "search", "security",
    "settings", "site", "sponsors", "stars", "topics", "trending",
}
GH_TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""


def _gh(path: str, timeout: float) -> tuple[str, int]:
    """Ask the GitHub API about a repo or a path inside it."""
    headers = {"Accept": "application/vnd.github+json", "User-Agent": UA["User-Agent"]}
    if GH_TOKEN:
        headers["Authorization"] = f"Bearer {GH_TOKEN}"
    req = urllib.request.Request(f"{GH_API}{path}", headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return "ok", resp.status
    except urllib.error.HTTPError as exc:
        if exc.code in DEAD_CODES:
            return "dead", exc.code
        if exc.code in (401, 403, 429):
            return "blocked", exc.code
        return "error", exc.code
    except Exception as exc:  # noqa: BLE001
        return type(exc).__name__.lower(), 0


def classify_github(url: str, timeout: float) -> tuple[str, int] | None:
    """Check a github.com URL through the API, so sub-paths are verified too.

    Returns None for URL shapes the API cannot answer, so the caller falls back
    to a plain HTTP request.
    """
    m = GH_URL.match(url)
    if not m or m.group(1).lower() in GH_RESERVED:
        return None
    owner, repo, kind, rest = m.group(1), m.group(2), m.group(3), m.group(4) or ""
    repo = repo[:-4] if repo.endswith(".git") else repo
    if kind is None:
        return _gh(f"/repos/{owner}/{repo}", timeout)
    if kind in ("tree", "blob") and rest:
        ref, _, path = rest.partition("/")
        if not path:
            return _gh(f"/repos/{owner}/{repo}/git/trees/{ref}", timeout)
        return _gh(f"/repos/{owner}/{repo}/contents/{path}?ref={ref}", timeout)
    if kind == "releases":
        return _gh(f"/repos/{owner}/{repo}/releases/latest", timeout)
    return None


def classify(url: str, timeout: float) -> tuple[str, int]:
    if not url.startswith(("http://", "https://")):
        return "bad-url", 0
    if "github.com/" in url:
        api = classify_github(url, timeout)
        if api is not None and api[0] != "blocked":
            return api
    last = ("unknown", 0)
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, headers=UA, method=method)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return "ok", resp.status
        except urllib.error.HTTPError as exc:
            code = exc.code
            if method == "HEAD" and (code in (400, 403, 405, 406, 501) or code in DEAD_CODES):
                continue  # HEAD is often rejected or answered 404; retry with GET
            if code in DEAD_CODES:
                return "dead", code
            if code in (401, 403, 429):
                return "blocked", code
            return "error", code
        except Exception as exc:  # noqa: BLE001 - any transport failure
            last = (type(exc).__name__.lower(), 0)
            if method == "HEAD":
                continue
    return last


def load_allowlist() -> set[str]:
    path = Path(__file__).resolve().parent / "linkcheck-allow.txt"
    if not path.exists():
        return set()
    hosts = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            hosts.add(line.lower())
    return hosts


def host_allowed(url: str, allow: set[str]) -> bool:
    host = (urllib.parse.urlparse(url).hostname or "").lower()
    return any(host == h or host.endswith("." + h) for h in allow)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--section", help="only items whose cat starts with this prefix")
    ap.add_argument("--workers", type=int, default=24)
    ap.add_argument("--timeout", type=float, default=15.0)
    ap.add_argument("--json", dest="out", help="write the full report here")
    args = ap.parse_args()

    data = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
    items = data["items"]
    if args.section:
        items = [it for it in items if it["cat"].startswith(args.section)]

    allow = load_allowlist()
    report = []
    with cf.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(classify, it["url"], args.timeout): it for it in items}
        for fut in cf.as_completed(futures):
            it = futures[fut]
            status, code = fut.result()
            if status == "dead" and host_allowed(it["url"], allow):
                status = "allowed"
            report.append({"id": it["id"], "name": it["name"], "url": it["url"], "cat": it["cat"], "status": status, "code": code})

    report.sort(key=lambda r: (r["status"], r["cat"], r["name"].lower()))
    counts = collections.Counter(r["status"] for r in report)
    print(f"checked {len(report)} urls: " + ", ".join(f"{k}={v}" for k, v in counts.most_common()))

    for status in ("dead", "bad-url", "allowed", "error", "blocked"):
        rows = [r for r in report if r["status"] == status]
        if not rows:
            continue
        print(f"\n{status} ({len(rows)}):")
        for r in rows[:80]:
            print(f"  {r['code'] or '-':>4}  {r['cat']:<14} {r['name'][:34]:<34} {r['url'][:80]}")
        if len(rows) > 80:
            print(f"  … {len(rows) - 80} more")

    if args.out:
        Path(args.out).write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"\nreport written to {args.out}")

    return 1 if any(r["status"] in ("dead", "bad-url") for r in report) else 0


if __name__ == "__main__":
    sys.exit(main())
