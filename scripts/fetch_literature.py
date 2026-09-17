#!/usr/bin/env python3
"""Fetch open-access copies of the papers in docs/literature-manifest.yaml.

PDFs go to literature/, which is gitignored: third-party PDFs are never
committed (docs/external-source-and-copyright-policy.md). Only sources that
offer the file openly are used - arXiv, and whatever Unpaywall reports as a
legal open location. Nothing here circumvents a paywall; a paywalled paper is
reported as MISSING so a human can obtain it through their institution.

    python3 scripts/fetch_literature.py            # fetch what is open
    python3 scripts/fetch_literature.py --report   # no downloads, just status
    python3 scripts/fetch_literature.py --priority 1
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
MANIFEST = REPO / "docs" / "literature-manifest.yaml"
OUTDIR = REPO / "literature"
MAILTO = "albert@tugraz.at"
UA = "jc2-literature-fetch/1.0 (mailto:%s)" % MAILTO
TIMEOUT = 45


def get(url: str, accept: str | None = None) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    if accept:
        req.add_header("Accept", accept)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read()


def looks_like_pdf(blob: bytes) -> bool:
    return blob[:5] == b"%PDF-"


def arxiv_pdf(arxiv_id: str) -> bytes | None:
    for url in (f"https://arxiv.org/pdf/{arxiv_id}", f"https://arxiv.org/pdf/{arxiv_id}v1"):
        try:
            blob = get(url)
        except Exception:
            continue
        if looks_like_pdf(blob):
            return blob
    return None


def unpaywall_pdf(doi: str) -> tuple[bytes | None, str]:
    """Ask Unpaywall for a legal open location; returns (blob, note)."""
    api = f"https://api.unpaywall.org/v2/{urllib.parse.quote(doi)}?email={MAILTO}"
    try:
        data = json.loads(get(api).decode("utf-8", "replace"))
    except Exception as exc:
        return None, f"unpaywall lookup failed ({str(exc)[:40]})"
    if not data.get("is_oa"):
        return None, "not open access"
    loc = data.get("best_oa_location") or {}
    url = loc.get("url_for_pdf") or loc.get("url")
    if not url:
        return None, "open access but no pdf url"
    try:
        blob = get(url)
    except Exception as exc:
        return None, f"oa url failed ({str(exc)[:40]})"
    return (blob, f"oa via {loc.get('host_type', '?')}") if looks_like_pdf(blob) else (None, "oa url is not a pdf")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--report", action="store_true", help="do not download, only report what is present")
    ap.add_argument("--priority", type=int, default=3, help="fetch entries at this priority or better")
    args = ap.parse_args()

    papers = yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))["papers"]
    OUTDIR.mkdir(exist_ok=True)
    have, got, missing = [], [], []

    for p in sorted(papers, key=lambda x: (x.get("priority", 3), x["key"])):
        target = OUTDIR / f"{p['key']}.pdf"
        if target.exists() and target.stat().st_size > 1024:
            have.append(p)
            continue
        if args.report or p.get("priority", 3) > args.priority:
            missing.append((p, "not fetched"))
            continue
        blob, note = None, "no open source"
        if p.get("arxiv"):
            blob = arxiv_pdf(str(p["arxiv"]))
            note = "arxiv" if blob else "arxiv miss"
        if blob is None and p.get("doi"):
            blob, note = unpaywall_pdf(p["doi"])
        if blob is None and p.get("url", "").endswith(".pdf"):
            try:
                cand = get(p["url"])
                if looks_like_pdf(cand):
                    blob, note = cand, "direct url"
            except Exception:
                pass
        if blob:
            target.write_bytes(blob)
            got.append((p, note))
        else:
            missing.append((p, note))
        time.sleep(0.3)

    print(f"present: {len(have)}   fetched now: {len(got)}   missing: {len(missing)}\n")
    for p, note in got:
        print(f"  FETCHED  {p['key']:38s} {note}")
    if have:
        print()
        for p in have:
            print(f"  HAVE     {p['key']:38s} literature/{p['key']}.pdf")
    if missing:
        print("\nMISSING - obtain manually (institutional access), save as literature/<key>.pdf:\n")
        for p, note in sorted(missing, key=lambda x: x[0].get("priority", 3)):
            src = p.get("url") or (f"https://doi.org/{p['doi']}" if p.get("doi") else f"arXiv:{p['arxiv']}")
            print(f"  P{p.get('priority', 3)}  {p['key']}.pdf")
            print(f"      {p['cite']}")
            print(f"      {src}")
            print(f"      access: {p.get('access', 'unknown')}   [{note}]")
            print(f"      needed for: {p['why']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
