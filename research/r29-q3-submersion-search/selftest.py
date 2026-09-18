#!/usr/bin/env python3
"""Independent-oracle test for harness.critical_length. Not a JC2 proof.

Two independent anchors:
  1. note 13's sharp squarefree sample, computed there under lex, L = 24;
  2. a banked critical-point-free witness, where (P_x,P_y) = (1), L = 0.
A scorer that cannot separate these two is not measuring the submersion
condition, so the search is meaningless without this test.
"""
import sys
from pathlib import Path

import sympy as s

sys.path.insert(0, str(Path(__file__).parent))
import harness as h

SHARP = {k: str(v) for k, v in dict(
    a0=1, a1=0, a2=0, a3=0, a4=0, a5=0,
    b0=0, b1=1, b2=0, c0=0, c1=0, c2=0, d0=0).items()}

# 1. note 13 anchor
P = h.source(SHARP)
assert s.factor(P - (h.x**4*h.y**6 + h.x**4 + h.x**3*h.y - 2*h.x**2*h.y**5 + h.y**4)) == 0
assert h.critical_length(P) == 24, "lost note 13's affine critical length"
assert h.residual_scalar(SHARP) == 1
assert h.face_discriminant(SHARP) != 0, "sharp sample is the squarefree stratum"

# 2. critical-point-free anchor: Briancon's degree-10 polynomial,
#    (P_x,P_y) = (1), banked in research/counterexample-target-20260910/.
x, y = h.x, h.y
w = 1 + x*y
BRIANCON = s.expand(x**2*w**4 + 3*x*w**3 + (3 - s.Rational(8, 3)*x)*w**2 - 4*w + y)
assert h.critical_length(BRIANCON) == 0, "scorer cannot see a critical-point-free source"

# 3. a positive-dimensional critical scheme is rejected, not scored
assert h.critical_length(s.expand((x*y)**2)) is None

print("PASS r29 submersion scorer")
print("note 13 sharp sample L=24; Briancon witness L=0; degenerate case rejected")
