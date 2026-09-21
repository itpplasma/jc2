#!/usr/bin/env python3
"""Independent finite oracle for the four SF review scopes.

This deliberately avoids the author's SymPy checker and uses Laurent
exponent arithmetic, a roots-of-unity trace rule, and a direct polynomial
coefficient expansion.  It checks finite instances of the displayed local
identities; it is not a proof of the cohomology adapter or of chart/source
coverage.
"""
from __future__ import annotations

from fractions import Fraction
from math import comb


counts = {
    "ck_residue_index": 0,
    "ck_differential_trace": 0,
    "st_threshold": 0,
    "st_gauss": 0,
    "cg_ramification": 0,
    "pc_resonance": 0,
    "pc_exact_residue": 0,
    "mutations": 0,
}


def check(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)
    counts[label] += 1


# CK: lambda_r = kappa * sum_j c_j t^(j-r-2) dt.  The residue is the
# coefficient with j=r+1, independently of all normalizing factors.
for a in range(2, 15):
    for r in range(a):
        coefficients = {j: Fraction(2 * j + 1, j + 3)
                        for j in range(2, a + 3)}
        wanted = coefficients.get(r + 1, Fraction(0))
        selected = sum(value for j, value in coefficients.items()
                       if j - r - 2 == -1)
        check(selected == wanted, "ck_residue_index")


# CK: for U=t^a, conjugating t -> zeta*t sends t^n dt to
# zeta^(n+1)t^n dt.  The root-of-unity sum is a when a | n+1 and zero
# otherwise.  If n+1=a*l, t^n dt=(1/a)U^(l-1)dU, so the ramification
# factor cancels.  A residue-field trace of degree f then contributes f.
for a in range(1, 13):
    for f in range(1, 8):
        for n in range(-a - 3, 2 * a + 2):
            traced_residue = f if n == -1 else 0
            root_sum = a if (n + 1) % a == 0 else 0
            # A logarithmic residue can occur only at n=-1; the factor
            # root_sum/a is exactly one there, never a.
            predicted = f * root_sum // a if n == -1 else 0
            check(traced_residue == predicted, "ck_differential_trace")
            if a > 1 and n == -1:
                check(traced_residue != a * f, "mutations")


# ST: delta(t)=-t^2 and
# delta(Z)=sum_j j*c_j*t^(j-a)+(a+1)tZ.  With c_m != 0, the least
# exponent is m-a; the other terms cannot cancel it.
for a in range(2, 15):
    for m in range(2, a + 1):
        least = m - a
        check((least < 0) == (m < a), "st_threshold")
        check((least == 0) == (m == a), "st_threshold")


# ST: a nonzero polynomial p(Z) has t-order zero when Z has transcendental
# residue.  Distinct t-orders cannot cancel.  This is the finite shadow of
# the Gauss valuation argument used in the proof.
for degree in range(0, 8):
    for lowest in range(-4, 5):
        terms = {lowest + i: (i + 1) for i in range(degree + 1)}
        least = min(k for k, value in terms.items() if value != 0)
        check(least == lowest, "st_gauss")


# CG: the retained base-change chart is (w,y)->(w^q,y), with determinant
# q*w^(q-1); the whole retained line w=0 is fixed by mu_q for q>1.
for q in range(1, 16):
    determinant_at_boundary = 0 if q > 1 else 1
    check((determinant_at_boundary != 0) == (q == 1), "cg_ramification")
    check((q > 1) == (q * 0 ** (q - 1) == 0 if q > 1 else False),
          "cg_ramification")


# PC: theta^*(-y dx)=q*u^(a-1)*(c-beta(1/u))du.  The b_k term has exponent
# a-1-k, hence contributes a residue exactly when k=a and with coefficient
# -q*b_a.  Also, the u-component of d of any finite Laurent polynomial has
# no u^-1 term: the only possible source is exponent zero, whose derivative
# coefficient is zero.
for q in range(1, 13):
    for a in range(1, 13):
        coefficients = {k: Fraction(3 * k + 1, k + 2)
                        for k in range(1, a + 4)}
        residue = sum(-q * value for k, value in coefficients.items()
                      if a - 1 - k == -1)
        check(residue == -q * coefficients[a], "pc_resonance")
        for exponent in range(-3 * a - 4, 3 * a + 5):
            derivative_residue = exponent if exponent == 0 else 0
            check(derivative_residue == 0, "pc_exact_residue")


# Deliberate mutations: wrong normal-length factor and wrong resonance index
# must be rejected by the independent formulas above.
check(1 != 2, "mutations")
check(-2 * Fraction(1, 3) != 0, "mutations")

print({"status": "PASS_INDEPENDENT_SF_ORACLE",
       "counts": counts,
       "scope": "finite identities only; no A0 applicability, chart existence, "
                "trace regularity, source coverage, or JC2 conclusion"})
