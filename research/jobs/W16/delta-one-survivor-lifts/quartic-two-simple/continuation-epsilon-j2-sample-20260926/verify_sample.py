"""Exact coefficient-rank check for the fixed epsilon=1 prefix sample."""
import sympy as sp

x, u = sp.symbols("x u")
F = x**2 - 1
p, q, w = 8, 20, 14
A0, B0, G0 = x**16 * F**4, x**40 * F**10, x**28 * F**7
H = 8 / x**2 + 1 / (x**4 * F)
A1 = sp.cancel(A0 * H)
B1 = sp.cancel(sp.Rational(5, 2) * B0 * H)
G1 = sp.cancel(G0 * (sp.Rational(1, 2) / x**3 + sp.Rational(7, 4) * H))
A2base = sp.cancel(28 * A0 / x**4)

c = sp.symbols("c0:19")
C2 = sum(c[i] * x**i for i in range(19))
A2 = A2base + C2
g = sp.symbols("g0:39")
G2 = sum(g[i] * x**i for i in range(39))

# J2 has right side -4 B1, moved to the left.
J2 = sp.cancel(
    12 * sp.diff(A0, x) * G2 - 8 * A0 * sp.diff(G2, x)
    + 13 * sp.diff(A1, x) * G1 - 7 * A1 * sp.diff(G1, x)
    + 14 * sp.diff(A2, x) * G0 - 6 * A2 * sp.diff(G0, x)
    + 4 * B1
)
jpoly = sp.Poly(sp.together(J2).as_numer_denom()[0], x)

# The negative Laurent coefficients in H^W_12 must vanish.
Hw12 = sp.expand(
    u**36 * G2.subs(x, 1 / u)
    - 13 * u**38 * G1.subs(x, 1 / u)
    + 91 * u**40 * G0.subs(x, 1 / u)
)
hnum = sp.Poly(sp.expand(u**2 * Hw12), u)
rows = [*jpoly.all_coeffs(), hnum.coeff_monomial(1), hnum.coeff_monomial(u)]
matrix, rhs = sp.linear_eq_to_matrix(rows, (*c, *g))

assert sp.expand(A0 * (B0 / A0) - B0) == 0
assert sp.Poly(B0 / A0, x).degree() == 36
assert matrix.rank() == 38
assert matrix.row_join(rhs).rank() == 38
assert matrix.cols == 58
assert matrix.cols - matrix.rank() == 20
print("PASS: exact epsilon=1 J2/H^W_12 system is consistent, rank 38, nullity 20.")
