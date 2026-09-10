#!/usr/bin/env python3
"""Structural validator for the external-result provenance ledger."""

import json
from pathlib import Path


PATH = Path(__file__).with_name("external-results.json")


def main() -> None:
    data = json.loads(PATH.read_text())
    assert data["schema"] == "jc2-external-results/1"
    sources = data["sources"]
    claims = data["claims"]
    source_ids = [item["id"] for item in sources]
    claim_ids = [item["id"] for item in claims]
    assert len(source_ids) == len(set(source_ids))
    assert len(claim_ids) == len(set(claim_ids))
    assert set(data["trust_tiers"]) == {
        "published_checked",
        "external_audited_claim",
        "external_claim",
        "local_verified",
    }
    allowed_sources = set(source_ids) | {"local"}
    for claim in claims:
        assert claim["source"] in allowed_sources
        assert claim["trust"] in data["trust_tiers"]
        assert claim["statement"] and claim["scope"] and claim["search_action"]
    for source in sources:
        for digest in source.get("artifact_hashes", {}).values():
            assert len(digest) == 64 and set(digest) <= set("0123456789abcdef")
    print(f"PASS: {len(sources)} sources, {len(claims)} claims")


if __name__ == "__main__":
    main()
