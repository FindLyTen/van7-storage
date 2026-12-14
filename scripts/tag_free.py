#!/usr/bin/env python3
"""Tag catalog items with what they cost, from the evidence in their own entry.

Adds two optional fields to `data.json` items and leaves everything else alone:

    free     "oss" | "free" | "freemium"   — strongest claim that holds
    checked  "YYYY-MM-DD"                  — date the URL was last confirmed alive

The tagger is deliberately conservative: an item is only tagged when its own
description says so. No tag means "unknown", not "paid" — most of the catalog
is simply not described in price terms.

    python3 scripts/tag_free.py --dry-run   # print the buckets, change nothing
    python3 scripts/tag_free.py             # write data.json

Rules, in priority order:

    oss       open source / open weights / self-hostable, or an explicit
              licence (MIT, Apache-2.0, GPL, AGPL, BSD, MPL, CC0)
    free      usable at no cost with no key, account or card
    freemium  a free tier, plan, trial or credit allowance exists

`checked` comes from a linkcheck report (scripts/linkcheck.py --json FILE):
only URLs that answered are stamped, so the field means "alive on that date".
"""
from __future__ import annotations

import argparse
import collections
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

OSS = re.compile(
    r"open[- ]source\b|open[- ]weights?\b|\bopen weights\b|self[- ]host(?:ed|able|ing)?\b"
    r"|\bMIT\b|\bapache[- ]2\.0\b|\bGPL(?:v\d)?\b|\bAGPL\b|\bBSD\b|\bMPL\b|\bCC0\b|\bFOSS\b"
    r"|source[- ]available|public (?:repo|repository)\b",
    re.I,
)
# Phrases that say nothing about the entry's own licence:
#   "open-source intelligence" and "open sources"  — the OSINT sense
#   "open-source models" and friends                — what a service runs, not what it is
NOISE = re.compile(
    r"open[- ]sources?\s+(?:\w+\s+){0,2}intelligence|open\s+sources\b"
    r"|open[- ]source\s+(?:ai\s+)?(?:models?|llms?|weights?|datasets?|images?|libraries|tools?)\b",
    re.I,
)
# "MIT, Harvard and Oxford" is a university, not a licence.
UNIVERSITY = re.compile(
    r"\b(?:harvard|oxford|stanford|yale|princeton|university|universities|college|institute of technology)\b",
    re.I,
)
# Any hint that money is involved somewhere in the entry.
PAID = re.compile(
    r"\bpaid\b|\bpremium\b|\bpro plan\b|\bcosts? apply\b|\busage costs?\b|\bbilling\b|\bsubscription\b|\benterprise\b",
    re.I,
)
FREE = re.compile(
    r"\bno (?:api )?key\b|without (?:an? )?(?:api )?key\b|\bno (?:login|account|sign[- ]?up|signup|registration)\b"
    r"|\bno credit card\b|100% free|completely free|totally free|entirely free|free forever"
    r"|free[- ]to[- ]use|free to use|free, no\b|free and open"
    r"|\bfree (?:tool|utility|app|application|service|api|software|library|editor|client|server|platform|suite|extension|plugin)\b",
    re.I,
)
FREEMIUM = re.compile(
    r"free (?:tier|plan|credits?|trial|quota|allowance|month|monthly|daily|account|version)\b"
    r"|\bfreemium\b|free[- ]to[- ]try|free up to\b|\bpaid (?:tier|plan|version|accounts?)\b"
    r"|\bfree\b[^.]{0,40}\bpaid\b",
    re.I,
)


def classify(item: dict) -> str | None:
    text = NOISE.sub(" ", item["desc"])
    if UNIVERSITY.search(text):
        text = re.sub(r"\bMIT\b", " ", text)
    if OSS.search(text):
        return "oss"
    if FREE.search(text):
        # "free to use with premium options" is a free tier, not a free tool.
        return "freemium" if PAID.search(text) else "free"
    if FREEMIUM.search(text):
        return "freemium"
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--report", help="linkcheck JSON report used to stamp `checked`")
    ap.add_argument("--date", help="date to stamp with (default: today, UTC)")
    args = ap.parse_args()

    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = data["items"]

    alive: set[str] = set()
    stamp = args.date
    if args.report:
        report = json.loads(Path(args.report).read_text(encoding="utf-8"))
        alive = {r["url"].rstrip("/").lower() for r in report if r["status"] == "ok"}
        if not stamp:
            import datetime as dt

            stamp = dt.datetime.now(dt.timezone.utc).date().isoformat()

    buckets: dict[str, list[dict]] = collections.defaultdict(list)
    changed = 0
    for it in items:
        tag = classify(it)
        if tag:
            buckets[tag].append(it)
            if it.get("free") != tag:
                it["free"] = tag
                changed += 1
        elif "free" in it:
            del it["free"]  # description changed and no longer supports the tag
            changed += 1

        if stamp and it["url"].rstrip("/").lower() in alive:
            if it.get("checked") != stamp:
                it["checked"] = stamp
                changed += 1
        elif "checked" in it and it["url"].rstrip("/").lower() not in alive:
            del it["checked"]
            changed += 1

    for tag in ("oss", "free", "freemium"):
        rows = buckets[tag]
        print(f"{tag:<9} {len(rows):>5}")
        for it in rows[:6]:
            print(f"          {it['cat']:<14} {it['name'][:30]:<30} {it['desc'][:70]}")
    print(f"untagged  {len(items) - sum(len(v) for v in buckets.values()):>5}")
    print(f"checked   {sum(1 for it in items if it.get('checked')):>5}" + (f" (stamped {stamp})" if stamp else ""))
    print(f"changes   {changed:>5}")

    if args.dry_run:
        return 0

    eol = "\r\n" if b"\r\n" in DATA.read_bytes()[:4096] else "\n"
    text = json.dumps(data, ensure_ascii=False, indent=1)
    DATA.write_bytes(text.replace("\n", eol).encode("utf-8"))
    print("data.json written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
