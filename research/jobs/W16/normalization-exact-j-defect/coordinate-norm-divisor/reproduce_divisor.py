#!/usr/bin/env python3
"""Aggregate the norm/discriminant divisor formulas for a finite ledger."""
import json
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ledger = json.loads((ROOT / "control-ledger.json").read_text())
zero = ledger["retained_zero"]
if not isinstance(zero["f"], int) or zero["f"] < 1:
    raise ValueError("retained residue degree f must be a positive integer")

norm = defaultdict(int)
disc = defaultdict(int)
norm[zero["curve"]] += zero["f"]

print(ledger["scope"])
print(f"H -> {zero['curve']}: f0={zero['f']}, norm coefficient=+{zero['f']}")
for row in ledger["missing"]:
    q, e, f = row["q"], row["e"], row["f"]
    if any(not isinstance(v, int) for v in (q, e, f)) or min(q, e, f) < 1:
        raise ValueError(f"{row['name']}: q, e, f must be positive integers")
    norm[row["curve"]] -= q * f
    disc[row["curve"]] += (e - 1) * f
    print(
        f"{row['name']} -> {row['curve']}: q={q}, e={e}, f={f}; "
        f"norm={-q*f}, discriminant={(e-1)*f}"
    )

curves = sorted(set(norm) | set(disc))
print("Aggregated target coefficients:")
for curve in curves:
    n = norm[curve]
    d = disc[curve]
    signed_sum = n + d
    signed_difference = d - n
    print(
        f"{curve}: norm={n}, discriminant={d}, "
        f"norm+discriminant={signed_sum}, discriminant-norm={signed_difference}"
    )
