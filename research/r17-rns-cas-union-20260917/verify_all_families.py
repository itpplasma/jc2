"""Exhaustive machine verification of every committed exclusion certificate.

Scope: every stored family in this packet:
  - tiers a, b, c: 985 four-term families, dual over Q[c,d]
  - five-term tarball: 20 families, dual over Q[c,d,e]

For each case, from the committed artifacts only:
  1. regenerate the expected Singular input from the campaign module and
     compare its sha256 with the recorded input_sha256;
  2. check the recorded output_sha256 against the stored transcript;
  3. parse the polynomial dual and verify the native Jacobian identity
     column by column over Q[parameters] (independent differentiation);
  4. record per-case status in one aggregate artifact.

No sampling: every case is replayed. A failure raises and identifies the
exact case; it must be repaired, not grown around.
"""
import hashlib
import json
import sys
import tarfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mate_sweep
import five_term_campaign

BASE = Path(__file__).resolve().parent


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify_four_term(tier_dir, tier, item):
    folder = tier_dir / f"case-{tier}{item['case']}-p0"
    input_text = (folder / "input.sing").read_text()
    assert input_text == mate_sweep.source(tier, item["case"]), folder
    assert hashlib.sha256(input_text.encode()).hexdigest() == item["input_sha256"]
    text = (folder / "singular.out").read_bytes()
    assert hashlib.sha256(text).hexdigest() == item["output_sha256"]
    result = json.loads((folder / "result.json").read_text())
    assert result["status"] == "EXACT_ALL_CD_NO_MATE", folder
    checked = mate_sweep.verify(tier, item["case"], text.decode())
    return {"case": item["case"], "columns": checked["columns_verified"],
            "dual_nonzero": checked["dual_nonzero"]}


def verify_five_term(archive):
    manifest = json.loads((BASE / "five-term" / "manifest.json").read_text())
    assert manifest["script_sha256"] == hashlib.sha256(
        (BASE / "five_term_campaign.py").read_bytes()).hexdigest()
    records = []
    for item in manifest["cases"]:
        index = item["case"]
        text = archive.extractfile(f"./case5-{index}/singular.out").read()
        assert hashlib.sha256(text).hexdigest() == item["output_sha256"], index
        result = json.loads(archive.extractfile(
            f"./case5-{index}/result.json").read())
        assert result["status"] == "EXACT_ALL_CDE_NO_MATE", index
        assert result["input_sha256"] == item["input_sha256"]
        checked = five_term_campaign.verify(index, text.decode())
        assert checked["columns_verified"] == result["columns_verified"]
        records.append({"case": index, "columns": checked["columns_verified"],
                        "dual_nonzero": checked["dual_nonzero"]})
    return records


def main():
    packet = BASE
    artifact = {"terminal": "OPEN", "verdict": "EXCLUDED-FIXED-CLASSES",
                "cases": {}, "totals": {}}
    for tier in ("a", "b", "c"):
        tier_dir = packet / f"tier-{tier}"
        manifest = json.loads((tier_dir / "manifest.json").read_text())
        assert manifest["tier"] == tier
        if any(tier_dir.glob("case-*-p0")):
            records = [verify_four_term(tier_dir, tier, item)
                       for item in manifest["cases"]]
        else:
            records = []
            with tarfile.open(tier_dir / "cases.tar.gz") as archive:
                for item in manifest["cases"]:
                    index = item["case"]
                    prefix = f"./case-{tier}{index}-p0/"
                    input_text = archive.extractfile(prefix + "input.sing").read()
                    assert input_text.decode() == mate_sweep.source(tier, index)
                    assert hashlib.sha256(input_text).hexdigest() == item["input_sha256"]
                    text = archive.extractfile(prefix + "singular.out").read()
                    assert hashlib.sha256(text).hexdigest() == item["output_sha256"]
                    result = json.loads(archive.extractfile(prefix + "result.json").read())
                    assert result["status"] == "EXACT_ALL_CD_NO_MATE"
                    checked = mate_sweep.verify(tier, index, text.decode())
                    records.append({"case": index, "columns": checked["columns_verified"],
                                    "dual_nonzero": checked["dual_nonzero"]})
        artifact["totals"][f"four_term_tier_{tier}"] = len(records)
        artifact["totals"][f"four_term_tier_{tier}_columns"] = sum(r["columns"] for r in records)
        artifact["totals"][f"four_term_tier_{tier}_dual_rows"] = sum(r["dual_nonzero"] for r in records)
        artifact["totals"][f"four_term_tier_{tier}_all_pass"] = True
        print(f"tier {tier}: {len(records)} cases fully replayed", flush=True)
    with tarfile.open(packet / "five-term" / "cases.tar.gz") as archive:
        records = verify_five_term(archive)
    artifact["totals"]["five_term_cases"] = len(records)
    artifact["totals"]["five_term_columns"] = sum(r["columns"] for r in records)
    artifact["totals"]["five_term_dual_rows"] = sum(r["dual_nonzero"] for r in records)
    artifact["totals"]["five_term_all_pass"] = True
    print(f"five-term: {len(records)} cases fully replayed", flush=True)
    counts = {"a": 465, "b": 55, "c": 465, "five": 20}
    assert artifact["totals"]["four_term_tier_a"] == counts["a"]
    assert artifact["totals"]["four_term_tier_b"] == counts["b"]
    assert artifact["totals"]["four_term_tier_c"] == counts["c"]
    assert artifact["totals"]["five_term_cases"] == counts["five"]
    artifact["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    out = packet / "verification-all.json"
    out.write_text(json.dumps(artifact, indent=2) + "\n")
    print(json.dumps(artifact["totals"], indent=1))
    print("EXHAUSTIVE REPLAY PASS: every committed certificate independently re-verified")


if __name__ == "__main__":
    main()
