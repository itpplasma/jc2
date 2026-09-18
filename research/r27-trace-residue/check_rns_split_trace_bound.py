#!/usr/bin/env python3
"""Exact arithmetic checks for the R27-A RNS split-cluster trace bound.

The theorem itself is elementary once the independently reviewed R22
inequalities are assumed.  This script provides two independent checks:
(1) exhaustive rational arithmetic over a large bounded family of admissible
integer chart data; (2) direct residues for sharp monomial local models.
It proves only the scoped formulas in 02-rns-split-cluster-trace-bound.md.
"""

from fractions import Fraction
import math
import sympy as sp


def floor_fraction(q: Fraction) -> int:
    return q.numerator // q.denominator


def exhaustive_arithmetic():
    checked = 0
    visible_zero = 0
    # q is allowed to be any rational with denominator dividing e.  To stress
    # the lower boundary, take q = ceil(e*q0)/e and several higher values.
    for u in range(1, 9):
        for v in range(u + 1, 13):
            for A in range(1, 7):
                for B in range(1, 7):
                    D = B * v - A * u
                    if D <= 0:
                        continue
                    for mu in range(1, u + 1):
                        q0 = Fraction(D, mu)
                        for e in range(1, 7):
                            n0 = (q0.numerator * e + q0.denominator - 1) // q0.denominator
                            for bump in range(3):
                                q = Fraction(n0 + bump, e)
                                if q < q0:
                                    continue
                                E_over_e = q + A - B
                                if E_over_e <= 0:
                                    raise AssertionError("R22 positivity failed")
                                # Reviewed R22 lower envelope.
                                lower = Fraction(B * (v - u), u)
                                if E_over_e < lower:
                                    raise AssertionError(
                                        f"envelope failed: {(u,v,A,B,mu,e,q)}"
                                    )
                                for k in range(1, 13):
                                    sharp = floor_fraction(Fraction(k * B, 1) / E_over_e)
                                    envelope = (k * u) // (v - u)
                                    if sharp > envelope:
                                        raise AssertionError(
                                            f"trace bound failed: {(u,v,A,B,mu,e,q,k,sharp,envelope)}"
                                        )
                                    if k * u < v - u:
                                        if envelope != 0 or sharp != 0:
                                            raise AssertionError("visibility threshold failed")
                                        visible_zero += 1
                                    checked += 1
    return checked, visible_zero


def direct_residue_models():
    # Local finite target model: Q-b=t^E, f=t^-M.  The exact residue is a
    # rational function in d-b.  Its pole order never exceeds floor(M/E).
    t, z = sp.symbols("t z")  # z=d-b
    models = 0
    for E in range(1, 6):
        for M in range(0, 13):
            omega = t ** (-M) * (E * t ** (E - 1)) / (t**E - z)
            res = sp.cancel(sp.residue(omega, t, 0))
            den = sp.denom(res)
            if res == 0:
                pole = 0
            else:
                poly = sp.Poly(den, z)
                # In these monomial models the denominator is a power of z.
                pole = poly.degree()
            bound = M // E
            if pole > bound:
                raise AssertionError((E, M, res, pole, bound))
            models += 1
    return models


def main():
    checked, zero = exhaustive_arithmetic()
    models = direct_residue_models()
    print(
        f"R27 RNS split trace bound: PASS; {checked} arithmetic tuples, "
        f"{zero} forced-invisible cases, {models} direct residue models"
    )


if __name__ == "__main__":
    main()
