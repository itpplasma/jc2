#!/usr/bin/env python3
"""Freeze the required live/archived prior-equivalence searches."""
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PATTERN = re.compile(r"zoladek|żołądek|6\.12|4\.10|4\.12|AUDIT-DOM00-T1|AUDIT-OREV87-L42", re.I)


def main():
    out = []
    for file in ["docs/proof-graph.yaml", "docs/literature-statements.yaml", "docs/literature.md"]:
        data = (ROOT/file).read_bytes()
        out.append({"file":file,"sha256":hashlib.sha256(data).hexdigest(),
                    "hits":[{"line":i,"text":s[:1000]} for i,s in enumerate(data.decode().splitlines(),1) if PATTERN.search(s)]})
    for file in ["docs/proof-graph.yaml", "research/general-pq-carry-20260911/prior-art-chart-endgame-20260914.md", "research/literature/bgv-2026-endomorphisms-dossier.md"]:
        data = subprocess.check_output(["git","show","c63b7036:"+file],cwd=ROOT)
        out.append({"file":"c63b7036:"+file,"sha256":hashlib.sha256(data).hexdigest(),
                    "hits":[{"line":i,"text":s[:1000]} for i,s in enumerate(data.decode().splitlines(),1) if PATTERN.search(s)]})
    (HERE/"archive-audit.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps([{ "file":r["file"],"matches":len(r["hits"])} for r in out],indent=2))


if __name__ == "__main__":
    main()
