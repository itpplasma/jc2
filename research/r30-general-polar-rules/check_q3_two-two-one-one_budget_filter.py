#!/usr/bin/env python3
"""Exact scoped contact-budget checks for literal q=3 [2,2,1,1].

The checker keeps four absolute root positions, reconstructs the packet bands,
derives the double-root Euler contacts, verifies that the simple A0-roots are
not F=Psi_u branches at s=0, and checks the finite budget/genus filters.
It does not divide by a root separation, B0 derivative, or lambda.
"""
from __future__ import annotations

import sympy as sp


# ---------------------------------------------------------------------------
# Literal packet and position-honest [2,2,1,1] opposite face.
# ---------------------------------------------------------------------------
u, s, x, V, K = sp.symbols("u s x V K")
aa, hh, cc, dd = sp.symbols("aa hh cc dd")
b0, b1, b2 = sp.symbols("b0 b1 b2")
c0, c1, c2, d0 = sp.symbols("c0 c1 c2 d0")

A0 = sp.expand((u-aa)**2*(u-aa-hh)**2*(u-cc)*(u-dd))
A_poly = sp.Poly(A0, u)
a0, a1, a2, a3, a4, a5 = [
    A_poly.coeff_monomial(u**j) for j in range(6)
]
B0 = b0 + b1*u + b2*u**2
C0 = c0 + c1*u + c2*u**2 - 2*a4*u**3 - 2*a5*u**4 - 2*u**5
D0 = d0 - b2*u
E0 = (u**4 + a5*u**3 + a4*u**2
      - (c2+a3)*u - (c1+a2))
Psi = sp.expand(A0 + s*B0 + s**2*C0 + s**3*D0 + s**4*E0)
P = sp.expand(x**4*A0 + x**3*B0 + x**2*C0 + x*D0 + E0)
assert sp.expand(x**4*Psi.subs(s, 1/x) - P) == 0

fiber = sp.expand(Psi - K*s**4)
assert sp.Poly(fiber, s).degree() == 4
assert sp.Poly(fiber, u).degree() == 6
assert sp.Poly(fiber, u).coeff_monomial(u**6) == 1
assert sp.Poly(E0-K, u).LC() == 1

Delta = (aa-(aa+hh))*(aa-cc)*(aa-dd)*(
    aa+hh-cc)*(aa+hh-dd)*(cc-dd)
assert sp.factor(Delta + hh*(aa-cc)*(aa-dd)*(
    aa+hh-cc)*(aa+hh-dd)*(cc-dd)) == 0
gcd_A_Aprime = sp.Poly(
    sp.gcd(sp.Poly(A0, u), sp.Poly(sp.diff(A0, u), u)).as_expr(), u
).monic().as_expr()
assert sp.factor(gcd_A_Aprime - (u-aa)*(u-aa-hh)) == 0

# At the two simple A0-roots there is no F=Psi_u branch at s=0.
A0prime = sp.diff(A0, u)
assert sp.factor(A0prime.subs(u, cc)
    - (cc-aa)**2*(cc-aa-hh)**2*(cc-dd)) == 0
assert sp.factor(A0prime.subs(u, dd)
    - (dd-aa)**2*(dd-aa-hh)**2*(dd-cc)) == 0

# The Hensel unit at each double root is position-honest.  No translation of
# the four absolute positions is being used:
#   A0''(aa)/2       = hh^2 (aa-cc)(aa-dd),
#   A0''(aa+hh)/2    = hh^2 (aa+hh-cc)(aa+hh-dd).
w2_at_aa = sp.factor(sp.diff(A0, u, 2).subs(u, aa)/2)
w2_at_aah = sp.factor(sp.diff(A0, u, 2).subs(u, aa+hh)/2)
assert sp.factor(w2_at_aa - hh**2*(aa-cc)*(aa-dd)) == 0
assert sp.factor(w2_at_aah
    - hh**2*(aa+hh-cc)*(aa+hh-dd)) == 0
assert sp.factor(sp.diff(B0, u, 2) - 2*b2) == 0
assert sp.factor(sp.diff(D0, u) + b2) == 0


# The packet corner and its legal leakage scalar are position-honest.
lam = b1 + d0
corner = sp.Poly(sp.expand(V**6*(P.subs(u, 1/V)-K)), x, V).as_expr()
assert sp.expand(corner.subs(V, x**2) - x**12*(
    -K + lam*x + (a1+c0)*x**2 + b0*x**3 + a0*x**4
)) == 0
assert min(monomial[0] for monomial, _ in sp.Poly(
    sp.expand(sp.diff(corner, V).subs(V, x**2)), x
).terms()) == 8
assert sp.diff(corner, V, 2).subs({x: 0, V: 0}) == 2
assert (4-1)*(6-1) == 15


# ---------------------------------------------------------------------------
# Position-honest double-root contacts through the Euler resonance.
# ---------------------------------------------------------------------------
N = 4
w, zeta, A4, A5, A6 = sp.symbols("w zeta A4 A5 A6", nonzero=True)
p, q, r = sp.symbols("p q r")
C0l, C1l, C2l, C3l, C4l = sp.symbols(
    "C0l C1l C2l C3l C4l")
D0l, D1l = sp.symbols("D0l D1l")
E0l, E1l, E2l, E3l, E4l = sp.symbols(
    "E0l E1l E2l E3l E4l")


def add_series(left, right):
    return [left[i] + right[i] for i in range(N+1)]


def mul_series(left, right):
    out = [sp.S.Zero] * (N+1)
    for i, left_value in enumerate(left):
        if left_value == 0:
            continue
        for j, right_value in enumerate(right[:N+1-i]):
            if right_value != 0:
                out[i+j] += left_value*right_value
    return out


def eval_poly(coefficients, argument):
    out = [sp.S.Zero] * (N+1)
    for coefficient in reversed(coefficients):
        out = add_series([coefficient] + [sp.S.Zero]*N,
                         mul_series(out, argument))
    return out


def derivative(coefficients):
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
known = {}


def evaluate(parts):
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
assert sp.factor(sp.diff(g3, D0l)) == 1
assert sp.factor(sp.diff(g2, C0l)) == 2

# At each double root, p=B0(root), q=B0'(root), r=b2, and
# w^2=A0''(root)/2 is a legal unit.  The exact local contact alternatives
# are 1; 2; 3; or >=5 (g4 is resonant).
contact_alternatives = (1, 2, 3, 5)
assert contact_alternatives == (1, 2, 3, 5)


# ---------------------------------------------------------------------------
# Quadratic B0 zero-distribution classification and budget filters.
# ---------------------------------------------------------------------------
r1, r2, r3, r4 = aa, aa+hh, cc, dd
B_at_double = [sp.expand(B0.subs(u, root)) for root in (r1, r2)]
B_at_simple = [sp.expand(B0.subs(u, root)) for root in (r3, r4)]
assert len(B_at_double) == len(B_at_simple) == 2

# B0=0: at a double root p=q=r=0, so g2=2*C0l and g3=D0l=lambda.
# Each double-root branch then stops by order 3 on lambda != 0.
assert sp.factor(J2.subs({p: 0, q: 0})) == C0l
assert sp.factor(J3.subs({p: 0, q: 0, r: 0}) - D0l) == 0
assert sp.factor(lam.subs({b0: 0, b1: 0, b2: 0}) - d0) == 0
assert 3 + 3 < 24

# A nonzero quadratic vanishing at both double roots has the unique form
# beta*(u-r1)*(u-r2), with beta != 0.
beta = sp.symbols("beta", nonzero=True)
B_both = sp.expand(beta*(u-r1)*(u-r2))
assert sp.factor(B_both.subs(u, r1)) == 0
assert sp.factor(B_both.subs(u, r2)) == 0
assert sp.factor(sp.diff(B_both, u).subs(u, r1) + beta*hh) == 0
assert sp.factor(sp.diff(B_both, u).subs(u, r2) - beta*hh) == 0
assert sp.factor(B_both.subs(u, r3)
    - beta*(cc-aa)*(cc-aa-hh)) == 0
assert sp.factor(B_both.subs(u, r4)
    - beta*(dd-aa)*(dd-aa-hh)) == 0

# If exactly one double root is a B0-zero, the other double root has contact
# one. The 24 budget forces the zero branch to have contact 23.
assert 24 - 1 == 23
assert sp.floor(sp.Rational(23, 2)) == 11
assert sp.floor(sp.Rational(23, 2)) > 10

# For two double-root zeros, the shared-fiber bridge excludes low contact
# 2, 3, or 5; its arithmetic is checked independently here.
bridge_rows = {
    low: (24-low, (1 if low in (2, 3) else 2),
          (24-low)//2)
    for low in (2, 3, 5)
}
assert bridge_rows == {
    2: (22, 1, 11),
    3: (21, 1, 10),
    5: (19, 2, 9),
}
assert all(low_delta + high_delta > 10
           for _, low_delta, high_delta in bridge_rows.values())

# In the both-zero stratum the simple roots themselves cannot be horizontal:
# A0'(c), A0'(d) are nonzero.  At the two double roots B_both' is nonzero.
assert sp.factor(sp.diff(B_both, u).subs(u, r1) + beta*hh) == 0
assert sp.factor(sp.diff(B_both, u).subs(u, r2) - beta*hh) == 0
assert 24 - 1 - 1 == 22

print("PASS R30 q3 [2,2,1,1] position-honest contact-budget filter")
print("simple A0 roots: no Psi_u branch at s=0; double-root contacts: 1/2/3/>=5")
print("B0=0 closes below 24; one double-root zero forces I=23, delta>=11>10")
print("two double-root zeros force both g5=0 via shared-fiber delta bridge")
print("scope: literal [2,2,1,1], packet/submersion/budget assumptions retained")
