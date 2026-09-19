#!/usr/bin/env python3
"""Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Independent cross-check of R29_Q3_TRIPLE_ONE_THREE_ACCOUNTING (note 16,
opposite-face partition [3,1,1,1]).  This partition-level bridge is simple
enough (an exact polynomial-derivative evaluation) that the strongest
independent check is a direct, from-scratch symbolic verification plus
several numeric distinct-root instances, rather than a second CAS engine:

(a) F(0,alpha) = A0'(alpha) is confirmed to equal exactly the displayed
    product (p-a)^3(p-q)(p-r) etc. by direct sympy differentiation of
    A0=(u-a)^3(u-p)(u-q)(u-r), independently of note 16's own derivation.
(b) At several random rational pairwise-distinct instances, F(0,p), F(0,q),
    F(0,r) are confirmed numerically nonzero (i.e. units in the residue
    field), matching the "unit ideal" / zero-contribution claim.
(c) The budget arithmetic 14+0+0+0 = 14 < 24 is re-derived directly from the
    imported R29 local bound (<=14) and the imported R27 budget (=24).

Requires: sympy only. Not a JC2 proof.
"""
import random

import sympy as sp


def check_symbolic_derivative_identity() -> None:
    u, a, p, q, r = sp.symbols("u a p q r")
    A0 = sp.expand((u - a) ** 3 * (u - p) * (u - q) * (u - r))
    Fp = sp.diff(A0, u).subs(u, p)
    Fq = sp.diff(A0, u).subs(u, q)
    Fr = sp.diff(A0, u).subs(u, r)
    assert sp.factor(Fp - (p - a) ** 3 * (p - q) * (p - r)) == 0
    assert sp.factor(Fq - (q - a) ** 3 * (q - p) * (q - r)) == 0
    assert sp.factor(Fr - (r - a) ** 3 * (r - p) * (r - q)) == 0
    print("PASS symbolic identity: F(0,p)=A0'(p)=(p-a)^3(p-q)(p-r), and cyclic")


def check_numeric_units(seed=20260919, trials=6) -> None:
    random.seed(seed)
    u, a, p, q, r = sp.symbols("u a p q r")
    A0 = sp.expand((u - a) ** 3 * (u - p) * (u - q) * (u - r))
    Fp = sp.diff(A0, u).subs(u, p)
    Fq = sp.diff(A0, u).subs(u, q)
    Fr = sp.diff(A0, u).subs(u, r)
    for _ in range(trials):
        vals = {}
        used = set()
        for sym in (a, p, q, r):
            while True:
                num, den = random.randint(-20, 20), random.randint(1, 5)
                val = sp.Rational(num, den)
                if val not in used:
                    used.add(val)
                    vals[sym] = val
                    break
        fp, fq, fr = (Fp.subs(vals), Fq.subs(vals), Fr.subs(vals))
        assert fp != 0 and fq != 0 and fr != 0, (vals, fp, fq, fr)
    print(f"PASS numeric units: F(0,p),F(0,q),F(0,r) nonzero at {trials} "
          "random distinct rational instances")


def check_budget_arithmetic() -> None:
    triple_root_bound = 14        # imported: R29_Q3_TRIPLE_ROOT_LOCAL_BUNDLE
    opposite_budget = 24          # imported: R27_Q3_SMALLEST_POLAR_BUDGET (CONDITIONAL)
    simple_root_contributions = (0, 0, 0)
    total = triple_root_bound + sum(simple_root_contributions)
    assert total == 14
    assert total < opposite_budget
    print(f"PASS budget arithmetic: {triple_root_bound}+0+0+0={total} < {opposite_budget}")


if __name__ == "__main__":
    check_symbolic_derivative_identity()
    check_numeric_units()
    check_budget_arithmetic()
    print("SUMMARY: all independent Sonnet cross-checks PASS at the stated scope.")
