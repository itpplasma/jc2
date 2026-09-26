#!/usr/bin/env python3
"""Exact oracle for the quartic R2/J2/H-preserving second-layer family."""
import sympy as sp

s, u, theta = sp.symbols("s u theta")
c_coeffs = sp.symbols("c0:19")
C = sum(c_coeffs[i] * s**i for i in range(19))

for a in (0, 2):
    x = s - a
    F = x**2 - 1
    A0 = sp.expand(x**16 * F**4)
    B0 = sp.expand(x**40 * F**10)
    G0 = sp.expand(x**28 * F**7)
    A1 = sp.cancel(8 * A0 / x**2)
    B1 = sp.cancel(20 * B0 / x**2)
    G1 = sp.cancel(G0 * (sp.Rational(1, 2) / x**3 + 14 / x**2))
    A2_star = sp.cancel(28 * A0 / x**4)
    B2_star = sp.cancel(190 * B0 / x**4)
    G2_star = sp.Rational(13, 2) * x**23 * F**6 * (
        14 * x**3 + x**2 + 84 * x - 1
    )

    A2 = sp.expand(A2_star + C)
    B2 = sp.expand(B2_star + sp.Rational(5, 2) * x**24 * F**6 * C)
    G2 = sp.expand(
        G2_star + sp.Rational(7, 4) * x**12 * F**3 * C
        + theta * x**24 * F**6
    )

    # Exact R2 and indexed J2, including the fixed nonzero right side.
    R2 = sp.cancel(2 * B0 * B2 + B1**2 - 5 * A0**4 * A2 - 10 * A0**3 * A1**2)
    J2 = sp.cancel(
        12 * sp.diff(A0, s) * G2 - 8 * A0 * sp.diff(G2, s)
        + 13 * sp.diff(A1, s) * G1 - 7 * A1 * sp.diff(G1, s)
        + 14 * sp.diff(A2, s) * G0 - 6 * A2 * sp.diff(G0, s)
        + 4 * B1
    )
    assert R2 == 0
    assert J2 == 0

    # The two literal membership changes remain in Q[u].
    HP = sp.together(
        u**18 * A2.subs(s, 1 / u)
        - 7 * u**20 * A1.subs(s, 1 / u)
        + 28 * u**22 * A0.subs(s, 1 / u)
    )
    HQ = sp.together(
        u**54 * B2.subs(s, 1 / u)
        - 19 * u**56 * B1.subs(s, 1 / u)
        + 190 * u**58 * B0.subs(s, 1 / u)
    )
    sp.Poly(HP, u)
    sp.Poly(HQ, u)

    # At x=2, the R28 target has a nonzero affine theta slope c/48.
    at_fiber = {s: a + 2}
    c = sp.Rational(1, 2**52 * 3**13)
    delta = sp.cancel(C.subs(at_fiber) / A0.subs(at_fiber))
    normalized_G2 = sp.cancel(G2.subs(at_fiber) / B0.subs(at_fiber) ** 2)
    expected = c * (
        sp.Rational(3679, 192) + sp.Rational(7, 4) * delta + theta / 48
    )
    assert sp.cancel(normalized_G2 - expected) == 0
    assert sp.diff(normalized_G2, theta) == c / 48

    # Mutated homogeneous coefficient must fail J2, guarding the 7/4 factor.
    mutant_G2 = sp.expand(
        G2_star + sp.Rational(11, 4) * x**12 * F**3 + theta * x**24 * F**6
    )
    mutant_J2 = sp.cancel(
        12 * sp.diff(A0, s) * mutant_G2 - 8 * A0 * sp.diff(mutant_G2, s)
        + 13 * sp.diff(A1, s) * G1 - 7 * A1 * sp.diff(G1, s)
        + 14 * sp.diff(A2_star + 1, s) * G0 - 6 * (A2_star + 1) * sp.diff(G0, s)
        + 4 * B1
    )
    assert mutant_J2 != 0
    print(f"PASS a={a}: R2=J2=0; H rows polynomial; d(G2/B0^2)/dtheta=c/48.")

print("PASS: the exact family preserves the stated finite prefix and tunes R28.")
print("LIMIT: no R21--R27 solution or full-array extension is asserted.")
