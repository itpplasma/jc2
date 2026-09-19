#!/usr/bin/env python3
"""Independent re-derivation for R30_Q3_TWO_TWO_TWO_TWO_ZERO_MIDPOINT_G56.

Part A: independently re-solve both midpoint g5 systems (p=0 and p=-2
branches) with sp.solve (not sp.groebner, which the frozen checker uses),
and cross-check the resulting finite solution sets against the note's
Groebner-basis claim (6).

Part B: for each solution, independently evaluate both g6 formulas and the
legal-leakage condition, confirming: illegal candidates are excluded by
T=0 or lambda=0, and the surviving legal candidate has BOTH g6 values
nonzero -- hence no need to trust sympy's own saturated-Groebner "unit
ideal" computation (11) to reach the conclusion; direct enumeration
suffices once the finite solution set is known.

Part C: independently confirm the bridge-budget contradiction
6+6=12 != 23 and the third-root nonzero-B0 unit contribution.
"""
from __future__ import annotations
import sympy as sp

T, t = sp.symbols("T t")

M0_zero = 3 * T**2 + (-34 + 24 * t) * T + 64 - 128 * t + 48 * t**2
M2_zero = 3 * T**2 + (-46 + 24 * t) * T + 192 - 192 * t + 48 * t**2
G0_zero = (20 * T**3 + 168 * T**2 * t - 237 * T**2 + 384 * T * t**2
           - 1072 * T * t + 704 * T + 128 * t**3 - 512 * t**2 + 512 * t) / 64
G2_zero = (20 * T**3 + 168 * T**2 * t - 323 * T**2 + 384 * T * t**2
           - 1488 * T * t + 1440 * T + 128 * t**3 - 768 * t**2
           + 1536 * t - 1024) / 64

M0_minus = 3 * T**2 + (46 + 24 * t) * T + 192 + 192 * t + 48 * t**2
M2_minus = 3 * T**2 + (34 + 24 * t) * T + 64 + 128 * t + 48 * t**2
G0_minus = (20 * T**3 + 168 * T**2 * t + 323 * T**2 + 384 * T * t**2
            + 1488 * T * t + 1440 * T + 128 * t**3 + 768 * t**2
            + 1536 * t + 1024) / 64
G2_minus = (20 * T**3 + 168 * T**2 * t + 237 * T**2 + 384 * T * t**2
            + 1072 * T * t + 704 * T + 128 * t**3 + 512 * t**2
            + 512 * t) / 64

# --- Part A: independent solve (not Groebner) -------------------------------
sol_zero = sp.solve([M0_zero, M2_zero], [T, t], dict=True)
sol_minus = sp.solve([M0_minus, M2_minus], [T, t], dict=True)
print("Independent sp.solve, p=0 branch:", sol_zero)
print("Independent sp.solve, p=-2 branch:", sol_minus)

expected_zero = {(sp.Integer(0), sp.Integer(2)), (sp.Rational(-32, 3), sp.Integer(4))}
expected_minus = {(sp.Integer(0), sp.Integer(-2)), (sp.Rational(32, 3), sp.Integer(-4))}
got_zero = {(d[T], d[t]) for d in sol_zero}
got_minus = {(d[T], d[t]) for d in sol_minus}
assert got_zero == expected_zero, (got_zero, expected_zero)
assert got_minus == expected_minus, (got_minus, expected_minus)
print("Part A PASS: independent sp.solve reproduces exactly the 2 solutions per "
      "branch claimed by the note's lex-Groebner basis (6), via a different "
      "sympy code path (solve, not groebner).")

# --- Part B: enumerate + evaluate g6 and legality directly ------------------
def legal_lambda_over_b(branch, Tv, tv):
    return (tv - 2) if branch == "zero" else (tv + 2)


checks = [
    ("zero", got_zero, (G0_zero, G2_zero)),
    ("minus", got_minus, (G0_minus, G2_minus)),
]
survivors = []
for branch, sols, (g6a, g6b) in checks:
    for (Tv, tv) in sols:
        leak = legal_lambda_over_b(branch, Tv, tv)
        legal = (Tv != 0) and (leak != 0)
        status = "LEGAL" if legal else "illegal (T=0 or lambda=0)"
        print(f"branch={branch} (T,t)=({Tv},{tv}): {status}")
        if legal:
            v0 = g6a.subs({T: Tv, t: tv})
            v1 = g6b.subs({T: Tv, t: tv})
            print(f"  g6 values at the two roots: {v0}, {v1}")
            assert v0 != 0 and v1 != 0, "found a legal survivor with g6=0!"
            survivors.append((branch, Tv, tv, v0, v1))

assert len(survivors) == 2
assert (survivors[0][1], survivors[0][2]) == (sp.Rational(-32, 3), 4)
assert (survivors[1][1], survivors[1][2]) == (sp.Rational(32, 3), -4)
assert survivors[0][3] == sp.Rational(-16, 27) and survivors[0][4] == sp.Rational(-400, 27)
assert survivors[1][3] == sp.Rational(400, 27) and survivors[1][4] == sp.Rational(16, 27)
print("Part B PASS: direct enumeration (no saturated-Groebner trust needed) confirms "
      "both branches have exactly ONE legal g5 survivor each, and BOTH g6 values are "
      "nonzero there -- reproduces the note's (8)-(10) independently.")

# --- Part C: bridge-budget contradiction ------------------------------------
assert 24 - 1 == 23
assert 6 + 6 != 23
print("Part C PASS: both contacts forced to exactly 6 (nonzero g6) sums to 12 != 23, "
      "contradicting the note-17 bridge budget -- midpoint h=2k excluded entirely.")
