"""Exact boundary principal-part control for prefix-lift-boundary.

This is deliberately a hostile control, not a Keller source. It checks the
common-root class from the complete finite arrays and records the conditions
that the control misses.
"""
import sympy as S

s, t, u, c = S.symbols("s t u c")


def chart(f):
    return S.expand(S.cancel(f.subs({s: 1 / u, t: u**3 * c - u**2}, simultaneous=True)))


def coeff(f, j):
    return S.Poly(f, t).coeff_monomial(t**j)


# One common root H fixes both coefficient arrays; there are no per-root
# constants. The repeated finite root and the boundary multiplicity are both
# part of the divisor of r.
d, h, k = 3, 2, 3
H = s**6 * t**3 + t**2
E = s**2 * t * (s**3 * t + s)**3
P = S.expand(H**2 + E)
Q = S.expand(H**3 + S.Rational(3, 2) * H * E)
r = s**6

# Literal membership in I=C[t,st,s^2*t,c], c=s^3*t+s, is checked in the
# unchanged source chart. These are the complete (not truncated) arrays.
S.Poly(chart(P), u, c)
S.Poly(chart(Q), u, c)
assert S.Poly(P, t).degree() == d * h
assert S.Poly(Q, t).degree() == d * k
assert coeff(P, 6) == r**h and coeff(Q, 9) == r**k

# First-face divisibility: A1=2 r U, B1=3 r^2 U for the same U=1.
U = S.cancel(coeff(P, 5) / (h * r ** (h - 1)))
assert U == 1
assert coeff(Q, 8) == k * r ** (k - 1) * U

# The divisor on P^1_s has r=s^6 at s=0 and r_inf=u^3 at infinity.
# The common second-root coefficient is computed from the complete P array.
V = S.cancel((coeff(P, 4) - S.binomial(h, 2) * r ** (h - 2) * U**2)
             / (h * r ** (h - 1)))
assert V == s**5 / 2
V_inf = S.cancel(u ** (3 * d - 6) * V.subs(s, 1 / u))
assert V_inf == 1 / (2 * u**2)
# Thus the finite s=0 principal part is zero; the boundary component is the
# nonzero order-2 pole 1/(2u^2), at the full allowed m_inf-1=2. Total dimension is
# (6-1)+(3-1)=7, with both support points counted.
assert V == S.Poly(V, s).as_expr() and S.limit(u**2 * V_inf, u, 0) == S.Rational(1, 2)

# The actual full power residual shows the exact missing prime: expected
# degree w=d(hk-h-k)+2=5, but the complete residual has degree 14 (R_4).
W = S.expand(Q**h - P**k)
assert S.Poly(W, t).degree() == 14
assert all(coeff(W, j) == 0 for j in range(15, 19))
assert coeff(W, 14) == -S.Rational(3, 4) * s**34

# Exact Jacobian and low-t endpoint are also retained and fail the source
# hypotheses: J is nonzero but nonconstant, and the endpoint determinant is 0.
J = S.expand(S.diff(P, s) * S.diff(Q, t) - S.diff(P, t) * S.diff(Q, s))
assert J != 0 and S.Poly(J, t).degree() == 10 and len(S.Poly(J, s, t).terms()) > 1
a0, a1 = coeff(P, 0), coeff(P, 1)
b0, b1 = coeff(Q, 0), coeff(Q, 1)
endpoint = S.expand(S.diff(a0, s) * b1 - a1 * S.diff(b0, s))
assert endpoint == 0

print("PASS: complete I-pair, shared first face, and common-root class")
print("finite root s=0 (multiplicity 6): no principal part")
print("boundary u=0 (multiplicity 3): V_inf=1/(2u^2), full allowed component")
print("ambient principal-part dimension: 7")
print("missing full-power condition: R_4, since deg_t(Q^2-P^3)=14 > 5")
print("source conditions failed by this control: J is nonconstant; endpoint=0")
