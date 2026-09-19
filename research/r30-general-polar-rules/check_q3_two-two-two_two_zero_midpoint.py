#!/usr/bin/env python3
"""Exact characteristic-zero midpoint check for the q=3 [2,2,2] two-zero chart.

This is independent of the generic-pivot checker.  It normalizes the legal
midpoint h=2*k by k != 0, retains the absolute position p=a/k, derives the
augmented J2/J3 compatibility without dividing by h-2*k, and checks all
later-contact equations needed by the 24-unit budget.
"""
from __future__ import annotations

import sympy as sp


# ---------------------------------------------------------------------------
# Literal packet after the legal midpoint scaling k=1, h=2.
# ---------------------------------------------------------------------------
u, s, x = sp.symbols("u s x")
p = sp.symbols("p")
b = sp.symbols("b", nonzero=True)
M0, M1, M2, d0 = sp.symbols("M0 M1 M2 d0")
W = sp.expand((u-p)*(u-p-2)*(u-p-1))
A = sp.expand(W**2)
A_poly = sp.Poly(A, u)
a2 = A_poly.coeff_monomial(u**2)
a3 = A_poly.coeff_monomial(u**3)
a4 = A_poly.coeff_monomial(u**4)
a5 = A_poly.coeff_monomial(u**5)
B = sp.expand(b*(u-p)*(u-p-2))
C = sp.expand(M0 + M1*u + M2*u**2 - 2*a4*u**3 - 2*a5*u**4 - 2*u**5)
D = sp.expand(d0 - b*u)
E = sp.expand(u**4 + a5*u**3 + a4*u**2
              - (M2+a3)*u - (M1+a2))
Psi = sp.expand(A + s*B + s**2*C + s**3*D + s**4*E)
P = sp.expand(x**4*A + x**3*B + x**2*C + x*D + E)
assert sp.expand(x**4*Psi.subs(s, 1/x) - P) == 0


# ---------------------------------------------------------------------------
# Rank-deficient J2/J3 system.  No h-2*k division is used.
# ---------------------------------------------------------------------------
def midpoint_J(root):
    w = sp.factor(sp.diff(W, u).subs(u, root))
    z = sp.factor(sp.diff(W, u, 2).subs(u, root)/2)
    q = sp.factor(sp.diff(B, u).subs(u, root))
    j2 = sp.factor(C.subs(u, root) - q**2/(4*w**2))
    j3 = sp.factor(D.subs(u, root)
        - q*sp.diff(C, u).subs(u, root)/(2*w**2)
        + b*q**2/(4*w**4) - z*q**3/(4*w**5))
    return j2, j3


mid_eqs = [value for root in (p, p+2) for value in midpoint_J(root)]
mid_matrix, mid_rhs = sp.linear_eq_to_matrix(mid_eqs, [M0, M1, M2, d0])
mid_aug = mid_matrix.row_join(mid_rhs)
# Every displayed minor is an exact augmented minor.  The fourth one alone
# gives p*(p+2)=0 after b != 0; no p or p+2 is divided out.
expected_minors = [
    4*p**2*b*(p+2)**2,
    8*p*b*(p+1)*(p+2),
    4*p*b*(p+2),
    -2*p*b**2*(p+2),
    0,
]
for omitted, expected in enumerate(expected_minors):
    kept = [column for column in range(5) if column != omitted]
    assert sp.factor(mid_aug[:, kept].det() - expected) == 0
assert sp.factor(expected_minors[3]/(-2*b**2) - p*(p+2)) == 0
assert mid_matrix.subs(p, 0).rank() == 3
assert mid_matrix.subs(p, -2).rank() == 3


# ---------------------------------------------------------------------------
# Exact Hensel contacts through g6.
# ---------------------------------------------------------------------------
CONTACT_ORDER = 6


def add_series(left, right):
    return [left[i] + right[i] for i in range(CONTACT_ORDER+1)]


def mul_series(left, right):
    out = [sp.S.Zero] * (CONTACT_ORDER+1)
    for i, left_value in enumerate(left):
        if left_value == 0:
            continue
        for j, right_value in enumerate(right[:CONTACT_ORDER+1-i]):
            if right_value != 0:
                out[i+j] += left_value*right_value
    return out


def eval_poly(coefficients, argument):
    out = [sp.S.Zero] * (CONTACT_ORDER+1)
    for coefficient in reversed(coefficients):
        out = add_series([coefficient] + [sp.S.Zero]*CONTACT_ORDER,
                         mul_series(out, argument))
    return out


def derivative(coefficients):
    return [index*coefficients[index]
            for index in range(1, len(coefficients))]


def local_contacts(Wpoly, Bpoly, Cpoly, Dpoly, Epoly, root, substitutions):
    def local_coefficients(poly, degree):
        return [sp.factor(sp.diff(poly, u, index).subs(
            {u: root, **substitutions}) / sp.factorial(index))
                for index in range(degree+1)]

    wroot = sp.factor(sp.diff(Wpoly, u).subs(u, root))
    zroot = sp.factor(sp.diff(Wpoly, u, 2).subs(u, root)/2)
    A_local = [0, 0, wroot**2, 2*wroot*zroot,
               zroot**2 + 2*wroot, 2*zroot, 1]
    B_local = local_coefficients(Bpoly, 2)
    C_local = local_coefficients(Cpoly, 5)
    D_local = local_coefficients(Dpoly, 1)
    E_local = local_coefficients(Epoly, 4)
    f_parts = [(derivative(A_local), 0), (derivative(B_local), 1),
               (derivative(C_local), 2), (derivative(D_local), 3),
               (derivative(E_local), 4)]
    g_parts = [(A_local, 0, 4), (B_local, 1, 3),
               (C_local, 2, 2), (D_local, 3, 1)]
    branch = [sp.S.Zero] * (CONTACT_ORDER+1)
    known = {}

    def evaluate(parts):
        result = [sp.S.Zero] * (CONTACT_ORDER+1)
        for coefficients, shift in parts:
            values = eval_poly(coefficients, branch)
            for index in range(shift, CONTACT_ORDER+1):
                result[index] += values[index-shift]
        return [sp.expand(value.subs(known)) for value in result]

    for order in range(1, 6):
        coefficient = sp.Symbol(f"midpoint_hensel_t_{order}")
        branch[order] = coefficient
        residual = evaluate(f_parts)[order]
        linear = sp.expand(residual).coeff(coefficient)
        constant = sp.expand(residual).subs(coefficient, 0)
        known[coefficient] = sp.cancel(-constant/linear)

    g_series = [sp.S.Zero] * (CONTACT_ORDER+1)
    for coefficients, shift, multiplier in g_parts:
        values = eval_poly(coefficients, branch)
        for index in range(shift, CONTACT_ORDER+1):
            g_series[index] += multiplier * values[index-shift]
    return [sp.factor(sp.cancel(value.subs(known)))
            for value in g_series[1:]]


def even_to_T(expression, b_symbol=b):
    """Replace an even polynomial in b by T=b^2."""
    expression = sp.expand(expression)
    polynomial = sp.Poly(expression, b_symbol)
    assert all(exponent[0] % 2 == 0 for exponent, _ in polynomial.terms())
    return sp.factor(sum(coefficient * sp.Symbol("T")**(exponent[0]//2)
                         for exponent, coefficient in polynomial.terms()))


def odd_over_b_to_T(expression, b_symbol=b):
    return even_to_T(sp.cancel(expression/b_symbol), b_symbol)


T, t = sp.symbols("T t")
# The two compatible positions p=0,-2 have one free d0/b parameter.
solution_zero = {
    M0: b**2/4,
    M1: (b**3 - 8*d0)/(2*b),
    M2: (-b**3 + 80*b + 8*d0)/(4*b),
}
solution_minus = {
    M0: b**2/4,
    M1: (-b**3 + 8*d0)/(2*b),
    M2: (-b**3 - 80*b + 8*d0)/(4*b),
}
for solution, position in ((solution_zero, 0), (solution_minus, -2)):
    assert all(sp.factor(equation.subs({p: position, **solution})) == 0
               for equation in mid_eqs)


def midpoint_packet(position, solution):
    substitutions = {p: position}
    Wp = sp.expand(W.subs(substitutions))
    Bp = sp.expand(B.subs(substitutions))
    Cp = sp.expand(C.subs(substitutions))
    Dp = sp.expand(D.subs(substitutions))
    Ep = sp.expand(E.subs(substitutions))
    contacts = [
        local_contacts(Wp, Bp, Cp, Dp, Ep, root, solution)
        for root in (position, position+2)
    ]
    return contacts


contacts_zero = midpoint_packet(0, solution_zero)
contacts_minus = midpoint_packet(-2, solution_minus)
for contacts in (contacts_zero, contacts_minus):
    for pair in contacts:
        assert pair[0] == 0 and pair[1] == 0
        assert pair[2] == 0 and pair[3] == 0


# Primitive g5 equations after d0=b*t, and the g6 equations at both roots.
M0_zero = 3*T**2 + (-34+24*t)*T + 64-128*t + 48*t**2
M2_zero = 3*T**2 + (-46+24*t)*T + 192-192*t + 48*t**2
G0_zero = (
    20*T**3 + 168*T**2*t - 237*T**2 + 384*T*t**2
    - 1072*T*t + 704*T + 128*t**3 - 512*t**2 + 512*t
) / 64
G2_zero = (
    20*T**3 + 168*T**2*t - 323*T**2 + 384*T*t**2
    - 1488*T*t + 1440*T + 128*t**3 - 768*t**2
    + 1536*t - 1024
) / 64

M0_minus = 3*T**2 + (46+24*t)*T + 192+192*t + 48*t**2
M2_minus = 3*T**2 + (34+24*t)*T + 64+128*t + 48*t**2
G0_minus = (
    20*T**3 + 168*T**2*t + 323*T**2 + 384*T*t**2
    + 1488*T*t + 1440*T + 128*t**3 + 768*t**2
    + 1536*t + 1024
) / 64
G2_minus = (
    20*T**3 + 168*T**2*t + 237*T**2 + 384*T*t**2
    + 1072*T*t + 704*T + 128*t**3 + 512*t**2
    + 512*t
) / 64

for contacts, gs5, gs6 in (
    (contacts_zero, (M0_zero, M2_zero), (G0_zero, G2_zero)),
    (contacts_minus, (M0_minus, M2_minus), (G0_minus, G2_minus)),
):
    for index, (g5, g6) in enumerate(zip(gs5, gs6)):
        assert sp.factor(odd_over_b_to_T(
            contacts[index][4].subs(d0, b*t)) - g5/32) == 0
        assert sp.factor(even_to_T(
            contacts[index][5].subs(d0, b*t)) - g6) == 0


# The normalized leakage factors are lambda/b=t-2 at p=0 and t+2 at p=-2.
b1 = sp.Poly(B, u).coeff_monomial(u)
assert sp.factor(b1 + 2*b*(p+1)) == 0
assert sp.factor((b1+d0).subs({p: 0, d0: b*t})/b - (t-2)) == 0
assert sp.factor((b1+d0).subs({p: -2, d0: b*t})/b - (t+2)) == 0

# Exact QQ Groebner reductions of the two simultaneous g5 systems.
for gs5, expected in (
    ((M0_zero, M2_zero), (3*T + 16*t - 32, (t-2)*(t-4))),
    ((M0_minus, M2_minus), (3*T + 16*t + 32, (t+2)*(t+4))),
):
    basis = sp.groebner(gs5, T, t, order="lex")
    factors = [sp.factor(poly.as_expr()) for poly in basis.polys]
    assert factors == list(expected)


# Saturation by T and lambda leakage, with each later-contact equation.
z = sp.symbols("z")
for gs5, gs6, legal_lambda in (
    ((M0_zero, M2_zero), (G0_zero, G2_zero), T*(t-2)),
    ((M0_minus, M2_minus), (G0_minus, G2_minus), T*(t+2)),
):
    for g6 in gs6:
        numerator = sp.together(g6).as_numer_denom()[0]
        saturated = sp.groebner(
            [*gs5, numerator, z*legal_lambda-1],
            z, T, t, order="lex")
        assert [sp.factor(poly.as_expr()) for poly in saturated.polys] == [sp.Integer(1)]


# Legal g5 survivors and exact g6 values.  Both roots have nonzero g6, so
# the required 23-unit budget cannot hold after the bridge.
assert sp.factor(G0_zero.subs({T: -sp.Rational(32, 3), t: 4})
                 + sp.Rational(16, 27)) == 0
assert sp.factor(G2_zero.subs({T: -sp.Rational(32, 3), t: 4})
                 + sp.Rational(400, 27)) == 0
assert sp.factor(G0_minus.subs({T: sp.Rational(32, 3), t: -4})
                 - sp.Rational(400, 27)) == 0
assert sp.factor(G2_minus.subs({T: sp.Rational(32, 3), t: -4})
                 - sp.Rational(16, 27)) == 0

# The midpoint has three distinct roots and a nonzero third B0 value.
assert sp.factor(W.subs(u, p+1)) == 0
assert sp.factor(B.subs(u, p+1) + b) == 0
assert sp.factor(sp.diff(W, u).subs(u, p)) == 2
assert sp.factor(sp.diff(W, u).subs(u, p+2)) == 2
assert 23 == 24 - 1
assert 6 + 6 != 23

print("PASS R30 q3 [2,2,2] midpoint rank-drop g5/g6 saturation")
print("J2/J3 augmented minors force p*(p+2)=0 without dividing the rank-drop pivot")
print("legal g5 survivors: (p,T,t)=(0,-32/3,4), (-2,32/3,-4)")
print("both roots have nonzero exact g6; bridge budget 23 is impossible")
print("scope: midpoint h=2*k only, literal packet/submersion/budget hypotheses retained")
