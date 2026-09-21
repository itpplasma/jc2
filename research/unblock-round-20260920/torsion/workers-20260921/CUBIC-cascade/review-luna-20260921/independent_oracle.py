"""Clean-room exact checks for the CUBIC-cascade proof audit.

This script does not import the worker's cascade or verification code.  It
checks the coefficient identities, two valid cubic members (one with lower
weight terms), the weighted resultant leading coefficient, the coprime
(4,5) member, the 3|N target descent, and the two residual mutations that the
author packet explicitly leaves outside its theorem.
"""

from sympy import (Poly, Rational, expand, factor, diff, resultant, symbols)


Z, u, X, Y = symbols("Z u X Y")


def jacobian(P, Q):
    return expand(diff(P, Z) * diff(Q, u) - diff(P, u) * diff(Q, Z))


def zdeg(P):
    return Poly(P, Z).degree() if P != 0 else -1


def assert_true(condition, label):
    if not condition:
        raise AssertionError(label)


checks = []


# Fact 0 / leading-coefficient identity, checked for d=3 and d=4.
f3 = u**3 + 2
g3 = u**4 + u
bn3 = u**5 + 2 * u
lower3 = sum((u + k) * Z**k for k in range(5))
A3_generic = Z**3 + f3 * Z + g3
B3_generic = bn3 * Z**5 + lower3
J3_generic = jacobian(A3_generic, B3_generic)
assert_true(
    Poly(J3_generic, Z).coeff_monomial(Z**7) == 3 * diff(bn3, u),
    "Fact 0 d=3,N=5",
)
f4 = u**2 + 1
a0 = u**3 + u
bn4 = u**4 + 3
A4_generic = Z**4 + f4 * Z**2 + a0
B4_generic = bn4 * Z**5 + sum((u + 2 * k) * Z**k for k in range(5))
J4_generic = jacobian(A4_generic, B4_generic)
assert_true(
    Poly(J4_generic, Z).coeff_monomial(Z**8) == 4 * diff(bn4, u),
    "Fact 0 d=4,N=5",
)
checks.append("Fact 0 leading coefficient rows")


# Two cubic members satisfying the full Jacobian condition.  The first is
# weighted homogeneous; the second has genuine lower-weight terms f=u^2+u.
A3_4 = Z**3 + u**2 * Z + 1
B3_4 = Z**4 + Rational(4, 3) * u**2 * Z**2 + Rational(2, 9) * u**4
A3_5 = Z**3 + u**2 * Z + u**3 / 3
B3_5 = (
    Z**5
    + Rational(5, 3) * u**2 * Z**3
    + Rational(5, 9) * u**3 * Z**2
    + Rational(5, 9) * u**4 * Z
    + Rational(10, 27) * u**5
)
# The N=5 formula uses G=u^3/3, hence 5G/3=5u^3/9 and 10FG/9=10u^5/27.
for name, A, B, N, W, expected_deg, expected_lc in [
    ("cubic N=4", A3_4, B3_4, 4, 6, 12, Rational(2, 729)),
    ("cubic N=5", A3_5, B3_5, 5, 6, 15, Rational(-49, 19683)),
]:
    J = jacobian(A, B)
    R = Poly(expand(resultant(A - X, B - Y, Z)), u)
    assert_true(zdeg(J) == 0 and J != 0, f"{name}: J in C[u] nonzero")
    assert_true(R.degree() == expected_deg, f"{name}: resultant degree")
    assert_true(R.LC() == expected_lc, f"{name}: constant resultant leading coefficient")
checks.append("cubic Jacobian and resultant controls")


# Degree-bound instances, including a lower-weight term.  For d=3 the bound
# is deg b_k <= (N-k)w.  Here w=1 in both examples.
for name, B, N in [("degree bound N=4", B3_4, 4), ("degree bound N=5", B3_5, 5)]:
    for k in range(N):
        bk = Poly(B, Z).coeff_monomial(Z**k)
        deg = Poly(bk, u).degree() if bk != 0 else -1
        assert_true(deg <= (N - k), f"{name}, k={k}")
checks.append("degree-bound controls")


# Lemma A's UFD/depression mutations.  The common-power pair is exactly the
# gcd>=2 obstruction; the translated power pair shows why depression matters.
H = Z**2 + u**2
A_bad = expand(H**2)
B_bad = expand(H**3)
assert_true(jacobian(A_bad, B_bad) == 0, "gcd>=2 common-power Jacobian")
assert_true(expand(B_bad**2 - A_bad**3) == 0, "gcd>=2 common-power relation")
assert_true(Poly(A_bad, Z, u).factor_list()[1][0][1] == 2, "A_bad is not a cube")
A_shift = expand((Z + u) ** 3)
B_shift = expand((Z + u) ** 5)
assert_true(jacobian(A_shift, B_shift) == 0, "non-depressed common-power Jacobian")
assert_true(Poly(A_shift, Z).coeff_monomial(Z**2) != 0, "shifted cube has nonzero Z^2 term")
checks.append("Lemma A coprimality/depression mutations")


# The d=4,N=5 coprime control is built directly from the formal 5/4 positive
# part, not imported from check_d4.py.
A4_5 = Z**4 + 3 * u**2 * Z**2 + Rational(9, 8) * u**4
B4_5 = Z**5 + Rational(15, 4) * u**2 * Z**3 + Rational(45, 16) * u**4 * Z
J4_5 = jacobian(A4_5, B4_5)
R4_5 = Poly(expand(resultant(A4_5 - X, B4_5 - Y, Z)), u)
assert_true(zdeg(J4_5) == 0 and J4_5 != 0, "coprime (4,5) J in C[u]")
assert_true(R4_5.degree() == 20, "coprime (4,5) resultant degree")
assert_true(R4_5.LC() == Rational(59049, 524288), "coprime (4,5) constant LC")
checks.append("coprime (4,5) resultant control")


# In-class descent for 3|N.  The exact target shear B -> B-A^m leaves a
# degree-one component and preserves the Jacobian.  The displayed monic
# cubic equation then proves u integral over C[A,Z].
A_desc = Z**3 + 2 * Z + u**3 + u
for m in (2, 3):
    B_desc = expand(A_desc**m + Z)
    J_desc = jacobian(A_desc, B_desc)
    assert_true(J_desc == -(3 * u**2 + 1), f"3|N descent J, m={m}")
    assert_true(expand(B_desc - A_desc**m) == Z, f"3|N descent shear, m={m}")
checks.append("3|N descent controls for N=6,9")


# Nonconstant-leading residual: the same weighted pair after T=uZ has
# leading coefficients u^3 and u^4.  Its Jacobian is still in C[u], but no
# monic component is present; this is deliberately outside Theorem 2 and
# outside the RL handoff claimed by the packet.
T = u * Z
A_nonmonic = expand(T**3 + 3 * T * u**2)
B_nonmonic = expand(T**4 + 4 * T**2 * u**2 + 2 * u**4)
J_nonmonic = jacobian(A_nonmonic, B_nonmonic)
R_nonmonic = Poly(expand(resultant(A_nonmonic - X, B_nonmonic - Y, Z)), u)
assert_true(J_nonmonic == 24 * u**6, "nonconstant-leading Jacobian control")
assert_true(Poly(A_nonmonic, Z).LC() == u**3, "nonconstant-leading A")
assert_true(Poly(B_nonmonic, Z).LC() == u**4, "nonconstant-leading B")
assert_true(R_nonmonic.LC() == 2, "nonconstant-leading resultant control")
checks.append("nonconstant-leading residual control")


# Literal retained-source ring sanity check for RL at q0=2,n=1,beta=0:
# theta(C[x,y]) = C[u^-2, u*c].  A c-free monomial has u-degree -2a,
# so u^2 cannot lie in this image although u^2 is in its fraction field.
# This is the exact q>1 normality boundary used by the reviewed RL packet.
assert_true(
    all(-2 * a != 2 for a in range(0, 8)),
    "q0=2 retained-source image excludes u^2",
)
checks.append("RL q0>1 source-ring boundary")


print("PASS: clean-room CUBIC-cascade exact oracle")
print(f"assertion_groups={len(checks)}")
for item in checks:
    print(f"  - {item}")
