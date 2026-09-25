#!/usr/bin/env python3
"""Exact check of the corrected J2 factor and preserved Q-cap controls."""

from pathlib import Path
import subprocess
import sys

import sympy as sp


root = Path(__file__).resolve().parents[7]
old_verifier = (
    root
    / "research/jobs/W16/delta-one-survivor-lifts/quintic-simple/children"
    / "qcap-j2-20260925/verify_qcap.py"
)
old_run = subprocess.run(
    [sys.executable, str(old_verifier)], text=True, capture_output=True, check=True
)
assert "fails both second caps" in old_run.stdout

z = sp.symbols("z")
B0, B1, B2, kappa = sp.symbols("B0 B1 B2 kappa", nonzero=True)
B = B0 + B1 * z + B2 * z**2
for h in (2, 3, 5):
    coeff = sp.expand(B ** (h - 1)).coeff(z, 1)
    exact = (h - 1) * B0 ** (h - 2) * B1
    assert sp.expand(coeff - exact) == 0
    assert sp.expand(h * kappa * coeff - h * (h - 1) * kappa * B0 ** (h - 2) * B1) == 0

# h=2 is the exceptional case where the old RHS happens to agree; h=3
# distinguishes it while keeping kappa symbolic and nonzero.
old_h2 = 2 * kappa * B0**0 * B1
new_h2 = 2 * kappa * (2 - 1) * B0**0 * B1
assert sp.expand(old_h2 - new_h2) == 0
old_h3 = 3 * kappa * B0 * B1
new_h3 = 3 * (3 - 1) * kappa * B0 * B1
assert sp.expand(new_h3 - old_h3 - 3 * kappa * B0 * B1) == 0
assert sp.expand(new_h3 - old_h3) != 0

# The pole-order subtraction is unchanged by the scalar correction.
p, w = 12, 6
for root_multiplicity in (5, 1):
    ord_A0 = root_multiplicity * p // 2
    ord_W = root_multiplicity * (w - 2) // 2
    ord_A0W = root_multiplicity * (p + w - 2) // 2
    assert ord_A0W - ord_W - 1 == ord_A0 - 1

print(
    "corrected [z]B^(h-1) factor passes for h=2,3,5; h=3 rejects the old RHS; "
    "prior exact R2/H sample and mutation pass; both root-gate exponents unchanged"
)
