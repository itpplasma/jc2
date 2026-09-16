#!/usr/bin/env python3
"""Audit retrieved R15 sCluster roots without trusting remote path names."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from fixed_f_linear import linear_system, make_f, TEMPLATES


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def checked(root):
    count = 0
    for line in (root / "SHA256SUMS").read_text().splitlines():
        expected, remote = line.split(None, 1)
        local = root / Path(remote).name
        if not local.is_file() or sha256(local) != expected:
            raise AssertionError(f"checksum failure: {local}")
        count += 1
    return count


def load(path):
    with path.open() as stream:
        return json.load(stream)


def fraction(value):
    """Parse the exact Fraction spelling emitted by the solver."""
    from fractions import Fraction
    return Fraction(value)


def verify_linear_certificate(record, matrix, rhs, names, supports):
    """Recompute both left-kernel identities from the displayed certificate."""
    index = {key: i for i, key in enumerate(supports)}
    weights = {}
    for label, value in record["certificate"]["linear_combination_of_rows"].items():
        part, tail = label.split(":q^")
        q_text, r_text = tail.split("r^")
        key = (1 if part == "w" else 0, int(q_text), int(r_text))
        assert key in index, (label, key)
        weights[index[key]] = fraction(value)
    for column in zip(*matrix):
        assert sum(weight * column[row] for row, weight in weights.items()) == 0
    target = sum(weight * rhs[row] for row, weight in weights.items())
    assert target == fraction(record["certificate"]["right_hand_side"])


def verify_linear_root(linear_root, cap, replay_certificates):
    counts = {}
    for n in (2, 4, 6):
        result = load(linear_root / f"n{n}/linear.json")
        assert result["result"] == "PASS"
        assert len(result["records"]) == len(TEMPLATES)
        assert all(item["result"] == "EXACT_NO_MATE" for item in result["records"])
        counts[n] = checked(linear_root / f"n{n}")
        if replay_certificates:
            for item in result["records"]:
                f = make_f(TEMPLATES[item["fixed_F"]])
                supports, names, matrix, rhs = linear_system(
                    f, n, item["q_cap"], item["r_cap"]
                )
                assert item["q_cap"] == cap
                assert item["r_cap"] == cap
                assert len(names) == item["G_variables"]
                assert len(supports) == item["normal_form_equations"]
                verify_linear_certificate(item, matrix, rhs, names, supports)
    return counts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("research/general-pq-carry-20260911/r15/x1-poisson-counterexample/results"))
    args = parser.parse_args()
    root = args.root
    replay = root / "cluster-a2286b12/replay"
    bilinear = root / "cluster-0099c242/bilinear"
    linear = root / "cluster-0099c242/linear"
    linear_cap12 = root / "cluster-0099c242/linear-cap12"
    replay_count = checked(replay)
    bilinear_counts = {n: checked(bilinear / f"n{n}") for n in (2, 4, 6)}
    linear_counts = verify_linear_root(linear, 8, False)
    linear_cap12_counts = verify_linear_root(linear_cap12, 12, True)
    linear_cap16 = root / "cluster-0099c242/linear-cap16"
    replay_json = load(replay / "bilinear-certificate.json")
    assert replay_json["result"] == "PASS"
    assert all(item["result"] == "PASS" for item in replay_json["records"])
    native = load(replay / "native.json")
    assert native["result"] == "PASS"
    assert all(item["collision_certified"] for item in native["records"])
    jets = load(replay / "unbounded-jet.json")
    assert jets["result"] == "PASS"
    assert len(jets["records"]) == 15
    for n in (2, 4, 6):
        result = load(linear / f"n{n}/linear.json")
        assert result["result"] == "PASS"
        assert len(result["records"]) == 5
        assert all(item["result"] == "EXACT_NO_MATE" for item in result["records"])
        assert all(item["certificate"]["right_hand_side"] != "0" for item in result["records"])
    cap16_counts = verify_linear_root(linear_cap16, 16, True)
    for n in (2, 4, 6):
        summary = (bilinear / f"n{n}/summary.txt").read_text().splitlines()
        assert summary == ["BASIS_SIZE=1", "UNIT_REMAINDER=0", "G[1]=1"]
    print(json.dumps({
        "result": "PASS",
        "replay_files": replay_count,
        "bilinear_files": bilinear_counts,
        "linear_cap8_files": linear_counts,
        "linear_cap12_files": linear_cap12_counts,
        "linear_cap12_certificates_replayed": 3 * len(TEMPLATES),
        "linear_cap16_files": cap16_counts,
        "linear_cap16_certificates_replayed": 3 * len(TEMPLATES),
    }, indent=2))


if __name__ == "__main__":
    main()
