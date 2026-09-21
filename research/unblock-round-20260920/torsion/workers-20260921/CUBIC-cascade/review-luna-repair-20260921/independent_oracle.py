"""Clean-room checks for the repaired arbitrary-d Theorem 2 text.

This is a behavioural oracle only: it checks the coefficient formula, the
edge d=1 direct case, several valid coprime weighted members, and the
resultant leading-coefficient conclusion.  It does not certify the universal
induction or source applicability.
"""

from sympy import Poly, Rational, expand, diff, resultant, symbols

Z, u, X, Y = symbols("Z u X Y")


def jacobian(P, Q):
    return expand(diff(P, Z) * diff(Q, u) - diff(P, u) * diff(Q, Z))


def coeff_formula(d, A, B, m):
    """The right side of (2.6.1), with b_k=0 outside 0..N."""
    bp = Poly(B, Z)
    N = bp.degree()

    def b(k):
        return bp.coeff_monomial(Z**k) if 0 <= k <= N else 0

    ap = Poly(A - Z**d, Z)
    value = d * diff(b(m - d + 1), u)
    for i in range(d):
        ai = ap.coeff_monomial(Z**i)
        k = m - i + 1
        value += i * ai * diff(b(k), u) - k * diff(ai, u) * b(k)
    return expand(value)


def zcoeff(P, m):
    return Poly(P, Z).coeff_monomial(Z**m)


checks = []


# (2.6.1), including zero/out-of-range coefficients, for several d,N.
for d, N in [(2, 3), (3, 4), (4, 5), (5, 2)]:
    A = Z**d + sum((u + 2 * i) ** (i + 1) * Z**i for i in range(d - 1))
    B = Z**N + sum((u - i) ** (i + 2) * Z**i for i in range(N))
    J = jacobian(A, B)
    for m in range(0, d + N + 1):
        assert zcoeff(J, m) == coeff_formula(d, A, B, m), (d, N, m)
checks.append("coefficient identity (2.6.1)")


# The omitted d=1 edge is genuinely direct: a_0=0 forces A=Z, and the
# coefficient equations force every positive-Z coefficient of B to be constant.
A1 = Z
B1 = Z**3 + 2 * Z + u**2 + 7
J1 = jacobian(A1, B1)
assert J1 == 2 * u
assert Poly(B1 - Z**3 - 2 * Z - 7, u).LC() == 1
assert expand((B1 - Z**3 - 2 * Z - 7) - u**2) == 0
checks.append("d=1 direct monic equation")


# Valid coprime members from positive parts / the packet's independent d=4
# control.  Their full resultants have constant leading coefficient in u.
members = [
    (2, 3, Z**2 + u, Z**3 + Rational(3, 2) * u * Z, 3, Rational(1, 4)),
    (3, 4, Z**3 + u**2 * Z, Z**4 + Rational(4, 3) * u**2 * Z**2 + Rational(2, 9) * u**4, 12, Rational(2, 729)),
    (4, 5, Z**4 + 3 * u**2 * Z**2 + Rational(9, 8) * u**4,
     Z**5 + Rational(15, 4) * u**2 * Z**3 + Rational(45, 16) * u**4 * Z,
     20, Rational(59049, 524288)),
]
for d, N, A, B, expected_res_degree, expected_lc in members:
    J = jacobian(A, B)
    R = Poly(expand(resultant(A - X, B - Y, Z)), u)
    assert Poly(A, Z).degree() == d and Poly(B, Z).degree() == N
    assert zcoeff(J, 0) != 0 and Poly(J, Z).degree() == 0
    assert R.degree() == expected_res_degree
    assert R.LC() == expected_lc
checks.append("coprime weighted resultant controls")


# The resultant itself vanishes after the literal substitution X=A,Y=B;
# this is the actual integrality relation, not just its leading coefficient.
A, B = members[1][2], members[1][3]
Rfull = expand(resultant(A - X, B - Y, Z))
assert expand(Rfull.subs({X: A, Y: B})) == 0
checks.append("literal common-root resultant substitution")


print("PASS: clean-room repaired Theorem 2 oracle")
print(f"assertion_groups={len(checks)}")
for item in checks:
    print(f"  - {item}")
