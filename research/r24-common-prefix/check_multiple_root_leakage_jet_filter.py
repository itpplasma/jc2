#!/usr/bin/env python3
"""Exact scoped controls for R24/R27 packet 07.

Checks the two weighted primitive chains, the first-jet internal resonance,
the sharp double-root q=3 control, and the stated Bezout arithmetic.
This is not a proof of the universal weighted-kernel reduction and not a JC2
certificate.
"""

import sympy as sp


t, W, X, Y = sp.symbols("t W X Y")
checks = []


def jac(P, Q):
    return sp.expand(sp.diff(P, t) * sp.diff(Q, W) - sp.diff(P, W) * sp.diff(Q, t))


def l0_particular(k, m, q):
    """Particular solution for P0=W^k+t^m, normalized to J=t^(qm-1)."""
    coeffs = [sp.Rational(1, m)]
    for j in range(q - 1):
        coeffs.append(
            sp.simplify(sp.Rational(k * (q - 1 - j), (j + 1) * k + 1) * coeffs[-1])
        )
    Q = sum(
        coeffs[j] * t ** ((q - 1 - j) * m) * W ** (j * k + 1)
        for j in range(q)
    )
    return sp.expand(Q), coeffs


def l1_particular(e, m, q):
    """Particular solution for P0=W^(e+1)+W t^m when no internal resonance occurs."""
    k = e + 1
    coeffs = [-sp.Rational(1, (q - 1) * m)]
    for n in range(1, q):
        denom = n * k - (q - 1)
        if denom == 0:
            return None, None
        coeffs.append(sp.simplify(sp.Rational(k * (q - n), denom) * coeffs[-1]))
    Q = sum(
        coeffs[n] * t ** ((q - 1 - n) * m) * W ** (n * e)
        for n in range(q)
    )
    return sp.expand(Q), coeffs


# Zeroth-jet chain: several independent (k,m,q) controls.
for k, m, q in [(2, 1, 3), (3, 2, 3), (4, 1, 5), (5, 3, 3)]:
    P = W**k + t**m
    Q, coeffs = l0_particular(k, m, q)
    checks.append((f"ell0 exact J k={k},m={m},q={q}", jac(P, Q) == t ** (q * m - 1)))
    checks.append((f"ell0 endpoint exponent k={k},q={q}", sp.Poly(Q.subs(t, 0), W).degree() == (q - 1) * k + 1))
    checks.append((f"ell0 coefficients nonzero k={k},q={q}", all(c != 0 for c in coeffs)))

# First-jet chain: nonresonant controls.
for e, m, q in [(2, 1, 3), (2, 2, 5), (3, 1, 3), (4, 3, 3)]:
    k = e + 1
    P = W**k + W * t**m
    Q, coeffs = l1_particular(e, m, q)
    checks.append((f"ell1 nonresonant exists e={e},m={m},q={q}", Q is not None))
    checks.append((f"ell1 exact J e={e},m={m},q={q}", Q is not None and jac(P, Q) == t ** (q * m - 1)))
    checks.append((f"ell1 endpoint exponent e={e},q={q}", Q is not None and sp.Poly(Q.subs(t, 0), W).degree() == e * (q - 1)))

# Internal resonance: k=e+1 divides q-1, so the forced chain coefficient vanishes.
for e, q in [(2, 7), (3, 5), (4, 11)]:
    Q, coeffs = l1_particular(e, 1, q)
    checks.append((f"ell1 internal resonance e={e},q={q}", Q is None and coeffs is None))

# Sharp double-root q=3 control from packet 07.
m = sp.symbols("m", integer=True, positive=True)
# Verify symbolically after clearing the parameter denominator.
P = W**3 + W * t**m
# SymPy cannot differentiate a symbolic power index robustly as a polynomial,
# so replay several m values and also check the coefficient formula itself.
for mv in [1, 3, 5, 7]:
    Pm = W**3 + W * t**mv
    Qm = -t ** (2 * mv) / sp.Integer(2 * mv) - sp.Rational(3, mv) * t**mv * W**2 - sp.Rational(9, 4 * mv) * W**4
    checks.append((f"sharp double-root J m={mv}", jac(Pm, Qm) == t ** (3 * mv - 1)))

A_X, A_Y = X**3, Y**3
B_X, B_Y = X**4, Y**4
S_A = sp.cancel((A_X - A_Y) / (X - Y))
S_B = sp.cancel((B_X - B_Y) / (X - Y))
checks.append(("double-root divided-difference resultant", sp.factor(sp.resultant(S_A, S_B, Y) - X**6) == 0))

# Arithmetic filters quoted in the packet.
def b0(e, q):
    return e * (e + 1) * (q - 1)


def b1(e, q):
    return e * (e * (q - 1) - 1)

checks.append(("(3,4) ell0 q3 excluded", b0(2, 3) > 6))
checks.append(("(3,4) ell1 q3 saturates", b1(2, 3) == 6))
checks.append(("(3,4) ell1 q5 excluded", b1(2, 5) > 6))
A_23 = W**2
deg_A23_prime = sp.degree(sp.diff(A_23, W), W)
checks.append(
    (
        "(2,3) multiple root impossible by degree",
        deg_A23_prime == 1 and 2 > deg_A23_prime,
    )
)  # deg A'=1, so a multiple root e>=2 cannot occur.

failed = [name for name, ok in checks if not bool(ok)]
print(f"{len(checks)-len(failed)}/{len(checks)} exact checks PASS")
if failed:
    print("FAILED:", failed)
    raise SystemExit(1)
print("scoped verdict: ell=0/1 weighted chains and the sharp (3,4) double-root q=3 control agree")
