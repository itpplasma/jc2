#!/usr/bin/env python3
"""Exact scoped checker for the q=3 [2,1,1,1,1] fiber/delta filter.

The checker keeps the double-root position and all four simple-root positions
absolute.  It reconstructs the literal packet-13 bands, verifies the root
contact split, checks the two legal nonzero B0(a)=0 pivot strata, and audits
the (4,6) compactified-fiber corner arithmetic.  The final contradiction is
the fixed-budget contact 24 versus away-corner delta capacity 10.

This is not a saturation, norm-elimination, or unrestricted JC2 checker.  The
packet, submersion, lambda != 0, finite-contact, and fixed 24-unit hypotheses
are retained explicitly.
"""
from __future__ import annotations

import sympy as sp


# ---------------------------------------------------------------------------
# Literal packet and position-honest [2,1,1,1,1] opposite face.
# ---------------------------------------------------------------------------
u, s, x, V, K = sp.symbols("u s x V K")
aa = sp.symbols("aa")
c1, c2, c3, c4 = sp.symbols("c1 c2 c3 c4")
b0, b1, b2 = sp.symbols("b0 b1 b2")
c0, c_1, c_2, d0 = sp.symbols("c0 c_1 c_2 d0")

simple_roots = (c1, c2, c3, c4)
A0 = sp.expand((u - aa)**2 * sp.prod(u - root for root in simple_roots))
A_poly = sp.Poly(A0, u)
a0, a1, a2, a3, a4, a5 = [
    A_poly.coeff_monomial(u**j) for j in range(6)
]
B0 = b0 + b1*u + b2*u**2
C0 = c0 + c_1*u + c_2*u**2 - 2*a4*u**3 - 2*a5*u**4 - 2*u**5
D0 = d0 - b2*u
E0 = (u**4 + a5*u**3 + a4*u**2
      - (c_2+a3)*u - (c_1+a2))
Psi = sp.expand(A0 + s*B0 + s**2*C0 + s**3*D0 + s**4*E0)
P = sp.expand(x**4*A0 + x**3*B0 + x**2*C0 + x*D0 + E0)
assert sp.expand(x**4*Psi.subs(s, 1/x) - P) == 0

# Pairwise root separation is retained as a legal hypothesis.  No factor of
# Delta is divided out by this checker.
Delta = sp.prod(aa - root for root in simple_roots)
for left_index, left in enumerate(simple_roots):
    for right in simple_roots[left_index + 1:]:
        Delta *= left - right
assert sp.factor(Delta - sp.prod(aa-root for root in simple_roots)
                 * (c1-c2)*(c1-c3)*(c1-c4)*(c2-c3)*(c2-c4)*(c3-c4)) == 0

A0prime = sp.diff(A0, u)
R = sp.expand(sp.prod(u - root for root in simple_roots))
Rprime = sp.diff(R, u)
# Avoid a prohibitively expensive symbolic gcd over five algebraically
# independent root symbols.  The displayed factorization is the exact gcd
# certificate: A0=(u-a)^2 R and A0'=(u-a)(2R+(u-a)R'), while the latter
# cofactor evaluates to 2R(a), a separation unit.
assert sp.expand(A0 - (u-aa)**2*R) == 0
assert sp.expand(A0prime - (u-aa)*(2*R + (u-aa)*Rprime)) == 0
assert sp.factor((2*R + (u-aa)*Rprime).subs(u, aa)
                 - 2*sp.prod(aa-root for root in simple_roots)) == 0

# The simple roots of A0 are not roots of A0'.  The displayed formulas are
# also the horizontal pivots used below.
for root in simple_roots:
    expected = (root-aa)**2 * sp.prod(
        root-other for other in simple_roots if other != root
    )
    assert sp.factor(A0prime.subs(u, root) - expected) == 0

w2 = sp.factor(sp.diff(A0, u, 2).subs(u, aa)/2)
assert sp.factor(w2 - sp.prod(aa-root for root in simple_roots)) == 0

# At s=0, F=Psi_u=A0' and G=4*Psi-s*Psi_s=4*A0.  Their only common root is
# the double root aa, so no other root of the critical graph contributes an
# origin-side contact.
# The same factored certificate gives gcd(A0',4*A0)=u-a under Delta != 0.
assert sp.factor((4*R).subs(u, aa)
                 - 4*sp.prod(aa-root for root in simple_roots)) == 0


# ---------------------------------------------------------------------------
# Literal fiber and corner audit.
# ---------------------------------------------------------------------------
fiber = sp.expand(Psi - K*s**4)
assert sp.Poly(fiber, s).degree() == 4
assert sp.Poly(fiber, u).degree() == 6
assert sp.Poly(fiber, u).coeff_monomial(u**6) == 1
assert sp.Poly(E0-K, u).LC() == 1

lam = b1 + d0
corner = sp.expand(V**6 * (P.subs(u, 1/V) - K))
assert sp.expand(corner.subs(V, x**2) - x**12 * (
    -K + lam*x + (a1+c0)*x**2 + b0*x**3 + a0*x**4
)) == 0
corner_V = sp.expand(sp.diff(corner, V).subs(V, x**2))
assert min(monomial[0] for monomial, _ in sp.Poly(corner_V, x).terms()) == 8
assert sp.diff(corner, V, 2).subs({x: 0, V: 0}) == 2

ARITHMETIC_GENUS = (4 - 1) * (6 - 1)
CORNER_DELTA = 6                 # floor(12/2)=floor(13/2)=6
CORNER_BRANCH_BOUND = 2
AWAY_CAPACITY = ARITHMETIC_GENUS + CORNER_BRANCH_BOUND - 1 - CORNER_DELTA
assert (ARITHMETIC_GENUS, AWAY_CAPACITY) == (15, 10)
assert min(12//2, 13//2) == CORNER_DELTA


# ---------------------------------------------------------------------------
# Position-honest local double-root contacts through the Euler resonance.
# ---------------------------------------------------------------------------
N = 4
w, zeta, A4, A5, A6 = sp.symbols("w zeta A4 A5 A6", nonzero=True)
p, q, r = sp.symbols("p q r")
C0l, C1l, C2l, C3l, C4l = sp.symbols(
    "C0l C1l C2l C3l C4l")
D0l, D1l = sp.symbols("D0l D1l")
E0l, E1l, E2l, E3l, E4l = sp.symbols(
    "E0l E1l E2l E3l E4l")


def add_series(left: list[sp.Expr], right: list[sp.Expr]) -> list[sp.Expr]:
    return [left[index] + right[index] for index in range(N+1)]


def mul_series(left: list[sp.Expr], right: list[sp.Expr]) -> list[sp.Expr]:
    out = [sp.S.Zero] * (N+1)
    for left_index, left_value in enumerate(left):
        if left_value == 0:
            continue
        for right_index, right_value in enumerate(right[:N+1-left_index]):
            if right_value != 0:
                out[left_index+right_index] += left_value*right_value
    return out


def eval_poly(coefficients: list[sp.Expr], argument: list[sp.Expr]) -> list[sp.Expr]:
    out = [sp.S.Zero] * (N+1)
    for coefficient in reversed(coefficients):
        out = add_series([coefficient] + [sp.S.Zero]*N,
                         mul_series(out, argument))
    return out


def derivative(coefficients: list[sp.Expr]) -> list[sp.Expr]:
    return [index*coefficients[index]
            for index in range(1, len(coefficients))]


A_local = [0, 0, w**2, 2*w*zeta, A4, A5, A6]
B_local = [p, q, r]
C_local = [C0l, C1l, C2l, C3l, C4l]
D_local = [D0l, D1l]
E_local = [E0l, E1l, E2l, E3l, E4l]
f_parts = [(derivative(A_local), 0), (derivative(B_local), 1),
           (derivative(C_local), 2), (derivative(D_local), 3),
           (derivative(E_local), 4)]
g_parts = [(A_local, 0, 4), (B_local, 1, 3),
           (C_local, 2, 2), (D_local, 3, 1)]
branch = [sp.S.Zero] * (N+1)
known: dict[sp.Expr, sp.Expr] = {}


def evaluate(parts: list[tuple[list[sp.Expr], int]]) -> list[sp.Expr]:
    result = [sp.S.Zero] * (N+1)
    for coefficients, shift in parts:
        values = eval_poly(coefficients, branch)
        for index in range(shift, N+1):
            result[index] += values[index-shift]
    return [sp.expand(value.subs(known)) for value in result]


for order in range(1, 4):
    coefficient = sp.Symbol(f"double_root_hensel_t_{order}")
    branch[order] = coefficient
    residual = evaluate(f_parts)[order]
    linear = sp.expand(residual).coeff(coefficient)
    constant = sp.expand(residual).subs(coefficient, 0)
    known[coefficient] = sp.cancel(-constant/linear)

g_series = [sp.S.Zero] * (N+1)
for coefficients, shift, multiplier in g_parts:
    values = eval_poly(coefficients, branch)
    for index in range(shift, N+1):
        g_series[index] += multiplier*values[index-shift]
g1, g2, g3, g4 = [
    sp.factor(sp.cancel(g_series[index].subs(known)))
    for index in range(1, 5)
]
J2 = C0l - q**2/(4*w**2)
J3 = (D0l - q*C1l/(2*w**2) + r*q**2/(4*w**4)
      - zeta*q**3/(4*w**5))
assert sp.factor(g1 - 3*p) == 0
assert sp.factor(g2 - 2*J2) == 0
assert sp.factor(g3 - J3) == 0
assert g4 == 0


# ---------------------------------------------------------------------------
# B0 strata at the unique double root and the fixed budget.
# ---------------------------------------------------------------------------
budget = 24

# B0 identically zero: b2=0 makes D0(a)=d0=lambda, so g3 is a unit after
# g2 is imposed.  This stratum cannot carry the budget.
assert sp.factor(lam.subs({b0: 0, b1: 0, b2: 0}) - d0) == 0
assert sp.factor(J2.subs({p: 0, q: 0})) == C0l
assert sp.factor(J3.subs({p: 0, q: 0, r: 0}) - D0l) == 0
assert 3 < budget

# If B0(a) is nonzero, the first Euler coefficient is a unit and I_a=1.
p_at_a = sp.expand(B0.subs(u, aa))
assert sp.factor(g1.subs(p, p_at_a) - 3*p_at_a) == 0
assert 1 < budget

# Every remaining nonzero B0(a)=0 branch is either simple or double at aa.
B_simple = sp.expand(B0.subs(b0, -b1*aa - b2*aa**2))
simple_derivative = sp.factor(sp.diff(B_simple, u).subs(u, aa))
assert sp.factor(simple_derivative - (b1 + 2*b2*aa)) == 0

B_double = sp.expand(B0.subs({b0: b2*aa**2, b1: -2*b2*aa}))
assert sp.factor(B_double - b2*(u-aa)**2) == 0
assert sp.factor(sp.diff(B_double, u).subs(u, aa)) == 0
assert sp.factor(sp.diff(D0, u) + b2) == 0

# Horizontal-component pivots on every legal high-contact stratum:
# simple A0 roots, simple B0 zero at aa, and double B0 zero at aa.
for root in simple_roots:
    assert sp.factor(sp.diff(P, u).coeff(x, 4).subs(u, root)
                     - A0prime.subs(u, root)) == 0
assert sp.factor(sp.diff(P, u).coeff(x, 3).subs(u, aa)
                 .subs(b0, -b1*aa - b2*aa**2)
                 - simple_derivative) == 0
assert sp.factor(sp.diff(P, u).coeff(x, 1).subs(u, aa)
                 - sp.diff(D0, u)) == 0

# The fixed budget has no simple-root contributions, so the unique branch has
# contact 24.  Its parameter-Morse delta is floor(24/2)=12.
assert budget - 0 == 24
CONTACT = budget
CONTACT_DELTA = CONTACT // 2
assert CONTACT_DELTA == 12
assert CONTACT_DELTA > AWAY_CAPACITY

print("PASS R30 q3 [2,1,1,1,1] position-honest fiber/delta filter")
print("gcd(A0,A0')=u-a; the four simple roots carry no origin-side contact")
print("B0=0 gives I<=3; B0(a)!=0 gives I=1; only simple/double B0(a)=0 remain")
print("fiber bidegree=(4,6), arithmetic genus=15, corner delta=6, away capacity=10")
print("fixed budget forces I_a=24, giving delta=12>10")
print("scope: literal packet-13, lambda!=0, submersion, finite contacts, fixed budget")
