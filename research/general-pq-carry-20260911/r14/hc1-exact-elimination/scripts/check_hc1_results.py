#!/usr/bin/env python3
"""Independent local audit of the sealed HC1 result roots.

This checker intentionally uses only the Python standard library.  It checks
the retrieved checksum files and the result-status boundaries, while leaving
the source-specific symbolic certificates to their independent verifiers.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load(path: Path):
    with path.open() as stream:
        return json.load(stream)


def verify_checksums(root: Path) -> int:
    checked = 0
    for line in (root / "SHA256SUMS").read_text().splitlines():
        digest, remote_name = line.split(None, 1)
        remote_name = remote_name.strip()
        if "/results/" in remote_name:
            local = root / "results" / Path(remote_name).name
        else:
            local = root / Path(remote_name).name
        if not local.is_file():
            raise AssertionError(f"missing checksum target: {local}")
        actual = sha256(local)
        if actual != digest:
            raise AssertionError(f"digest mismatch: {local}: {actual} != {digest}")
        checked += 1
    return checked


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root",
        type=Path,
        default=Path("research/general-pq-carry-20260911/r14/hc1-exact-elimination/results/remote-scluster"),
    )
    args = parser.parse_args()
    exact = args.root / "exact-scluster"
    modular = args.root / "modrank-scluster"
    exact_count = verify_checksums(exact)
    modular_count = verify_checksums(modular)

    mate = load(exact / "results/x1-mate.json")
    dual = load(exact / "results/x1-dual-independent.json")
    candidates = load(exact / "results/x2-candidates.json")
    fixed_a = load(exact / "results/x2-fixed-A.json")
    modular_result = load(modular / "results/modular-rank.json")
    exact_manifest = load(exact / "RUN_MANIFEST.final.json")
    modular_manifest = load(modular / "RUN_MANIFEST.final.json")

    assert mate["result"] == "PASS"
    assert mate["full_jacobian_rows"] == 4341
    assert mate["Q_coefficients"] == 2125
    assert mate["independent_dual_verification"]["result"] == "PASS"
    assert dual["result"] == "PASS"
    assert all(item["all_columns_checked"] == 2125 for item in dual["certificates"])
    assert candidates["status"] == "PASS"
    names = {item["name"]: item for item in candidates["results"]}
    assert names["rational_degree_three_seed_slice"]["terminal_counterexample_certified"] is False
    assert names["rational_degree_three_seed_slice"]["native_polynomial"] is False
    assert names["polynomialised_but_ramified"]["constant_nonzero_jacobian"] is False
    assert names["polynomial_automorphism_control"]["collision_certified"] is False
    assert fixed_a["result"] == "PASS"
    assert fixed_a["scope"] == "fixed A only; does not exclude corrections to A"
    assert all(cap["exact_no_solution"] for cap in fixed_a["caps"])
    assert modular_result["result"] == "DISCOVERY_ONLY"
    assert modular_result["primes"] == [101, 1009, 32003]
    assert exact_manifest["slurm_job_id"] == "2791476"
    assert modular_manifest["slurm_job_id"] == "2791477"

    print(json.dumps({"result": "PASS", "exact_files": exact_count, "modular_files": modular_count}, indent=2))


if __name__ == "__main__":
    main()
