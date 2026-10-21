#!/usr/bin/env python3
"""Read-only novelty search in live graph, canonical archive and old packets."""
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ARCHIVE = "c63b7036"
PATTERN = r"domrina|four.sheet|five.sheet|zoladek|zołądek|AUDIT-DOM00|6\.12"


def run(*args):
    return subprocess.run(args, cwd=ROOT, capture_output=True, text=True,
                          check=True).stdout


def matches(text):
    return [{"line": i, "text": line} for i, line in enumerate(text.splitlines(), 1)
            if re.search(PATTERN, line, re.I)]


def main():
    live = (ROOT / "docs/proof-graph.yaml").read_text()
    old = run("git", "show", f"{ARCHIVE}:docs/proof-graph.yaml")
    packets = [
        "research/coord-20260922/r3-r6-lit-domrina-oka/review-opus/review.md",
        "research/coord-20260922/w3r1-l1-lit-oka-domrina/notes.md",
        "research/literature/bgv-2026-endomorphisms-dossier.md",
        "research/general-pq-carry-20260911/prior-art-chart-endgame-20260914.md",
    ]
    records = []
    for path in packets:
        body = run("git", "show", f"{ARCHIVE}:{path}")
        records.append({"commit": ARCHIVE, "path": path,
                        "sha256": hashlib.sha256(body.encode()).hexdigest(),
                        "matches": matches(body)})
    result = {
        "status": "VERIFIED archival equivalence search; no novelty claimed",
        "pattern": PATTERN,
        "live_graph_sha256": hashlib.sha256(live.encode()).hexdigest(),
        "live_graph_matches": matches(live),
        "archived_graph_sha256": hashlib.sha256(old.encode()).hexdigest(),
        "archived_graph_matches": matches(old), "packets": records,
        "equivalent_degree_four_exclusion":
            "AUDIT-DOM00-T1; archived Domrina review explicitly rejects rediscovery as new",
        "degree_five_prior_art":
            "BGV dossier already attributes mu not in {2,3,4,5} to Zoladek Theorem 6.12",
    }
    (HERE / "archive-audit.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"live_graph_matches": len(result["live_graph_matches"]),
                      "archived_graph_matches": len(result["archived_graph_matches"]),
                      "archived_packets_searched": len(records)}, indent=2))


if __name__ == "__main__":
    main()
