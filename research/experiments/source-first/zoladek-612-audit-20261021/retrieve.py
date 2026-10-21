#!/usr/bin/env python3
"""Fetch sources in memory; keep metadata, never third-party PDFs on disk."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request
import urllib.error

HERE = Path(__file__).resolve().parent


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            raw = response.read()
            meta = {"url": url, "final_url": response.url,
                    "status": response.status, "bytes": len(raw),
                    "content_type": response.headers.get("Content-Type"),
                    "sha256": hashlib.sha256(raw).hexdigest()}
    except Exception as exc:
        return {"url": url, "failure": str(exc),
                "failure_location": "retrieve.py:fetch/urlopen"}, ""
    if raw.startswith(b"%PDF"):
        proc = subprocess.run(["pdftotext", "-layout", "-", "-"],
                              input=raw, capture_output=True, check=True)
        body = proc.stdout.decode()
        meta["pdf_pages"] = len(body.rstrip("\f\n").split("\f"))
    else:
        body = raw.decode("utf-8", errors="replace")
    return meta, body


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("--name", required=True)
    parser.add_argument("--pages", help="one-based PDF pages, comma separated")
    parser.add_argument("--find", help="case-insensitive excerpt locator")
    parser.add_argument("--limit", type=int, default=10000)
    args = parser.parse_args()
    meta, body = fetch(args.url)
    (HERE / (args.name + ".json")).write_text(json.dumps(meta, indent=2) + "\n")
    print(json.dumps(meta, indent=2))
    if args.pages and body:
        pages = body.split("\f")
        for page in map(int, args.pages.split(",")):
            print(f"PDF PAGE {page}\n" + pages[page - 1][:args.limit])
    elif args.find:
        start = 0
        for _ in range(10):
            pos = body.lower().find(args.find.lower(), start)
            if pos < 0:
                break
            print(body[max(0, pos - 500):pos + args.limit])
            start = pos + len(args.find)
    else:
        print(body[:args.limit])


if __name__ == "__main__":
    main()
