#!/usr/bin/env python3
"""R27/R24 native degenerate-cusp leakage control.

Exact symbolic control for the live R24_FIRST_LEAKAGE_DIVISIBILITY frontier.

The control lives in the literal (u,v;r,s)=(2,3;2,5) RNS rectangles and
realizes the degenerate-cusp leakage class h_1 mod g while satisfying the
terminal Keller jet through several post-endpoint rows.  It is NOT a Keller
pair: the first global defect is computed exactly.

Predictions checked below:
  P1 literal rectangles and terminal normalization A=W^2, B=W^5+W^4;
  P2 g=W, Wr(a,b)(0)=0, h_1=c is nonzero mod g;
  P3 with 15 c^3=1, D_2=1 and D_3=D_4=D_5=0;
  P4 J_xy(P,Q)=15 c^3 z(3z-2), so the first Keller defect is
     (z-1)(3z+1), appearing only at terminal row 6;
  P5 the allowed correction +(2/7)x^7 to Q cancels that first row and raises
     the defect to order (z-1)^2, postponing the terminal mismatch to row 10.
"""
import sympy as sp

x, y, t, W, c = sp.symbols("x y t W c")
z = x**2 * y
H = y**2 * (z - 1)

P = sp.expand(H**2 + 2*c*x)
Q = sp.expand(
    H**5 + H**4
    + c*x*(5*H**3 + 4*H**2)
    + c**2*x**2*(4 + sp.Rational(15, 2)*H)
)


def jac(F, G):
    return sp.expand(sp.diff(F, x)*sp.diff(G, y) - sp.diff(F, y)*sp.diff(G, x))


def reduce_c3(expr):
    poly = sp.Poly(sp.expand(expr), c, domain=sp.QQ[x, y])
    mod = sp.Poly(15*c**3 - 1, c, domain=sp.QQ[x, y])
    return sp.expand(sp.rem(poly, mod).as_expr())


for expr, imax, jmax in ((P, 4, 6), (Q, 10, 15)):
    poly = sp.Poly(expr, x, y)
    for (i, j), coeff in poly.terms():
        assert coeff != 0
        assert 0 <= i <= imax and 0 <= j <= jmax
assert sp.Poly(P, x, y).coeff_monomial(x**4*y**6) == 1
assert sp.Poly(Q, x, y).coeff_monomial(x**10*y**15) == 1

zt = 1 + t**4*W
subs = {x: t*zt, y: t**-2/zt}
Ptw = sp.cancel(P.subs(subs))
Qtw = sp.cancel(Q.subs(subs))

Pser = sp.series(Ptw, t, 0, 7).removeO().expand()
Qser = sp.series(Qtw, t, 0, 7).removeO().expand()
assert sp.expand(Pser - (W**2 + 2*c*t - 4*W**3*t**4 + 2*c*W*t**5)) == 0
assert sp.expand(Qser - (
    W**5 + W**4
    + c*(5*W**3 + 4*W**2)*t
    + c**2*(4 + sp.Rational(15, 2)*W)*t**2
    + (-10*W**6 - 8*W**5)*t**4
    + c*(-25*W**4 - 12*W**3)*t**5
    + 8*c**2*W*t**6
)) == 0

A = W**2
B = W**5 + W**4
g = sp.gcd(sp.diff(A, W), sp.diff(B, W))
a = sp.quo(sp.diff(A, W), g)
b = sp.quo(sp.diff(B, W), g)
wr = sp.expand(a*sp.diff(b, W) - sp.diff(a, W)*b)
assert g == W
assert sp.expand(a - 2) == 0
assert sp.expand(b - (5*W**3 + 4*W**2)) == 0
assert wr.subs(W, 0) == 0
h1 = c
assert sp.rem(sp.Poly(h1, W), sp.Poly(g, W)).as_expr() == c

assert sp.cancel(B/A**2 - (W+1)) == 0

J = sp.factor(jac(P, Q))
assert sp.expand(J - 15*c**3*z*(3*z-2)) == 0
Junit = reduce_c3(J)
assert sp.expand(Junit - z*(3*z-2)) == 0
assert sp.factor(Junit - 1) == (z - 1)*(3*z + 1)

Jtw_unit = sp.cancel(Junit.subs(subs) * t**2 / zt)
expected = sp.series(t**2/zt, t, 0, 11).removeO().expand()
actual = sp.series(Jtw_unit, t, 0, 11).removeO().expand()
assert sp.expand(actual.coeff(t,2) - 1) == 0
for k in (3,4,5):
    assert sp.expand(actual.coeff(t,k)) == 0
assert sp.expand(actual.coeff(t,6) - 3*W) == 0
assert sp.expand(expected.coeff(t,6) + W) == 0
assert sp.expand((actual-expected).coeff(t,6) - 4*W) == 0

Qplus = sp.expand(Q + sp.Rational(2,7)*x**7)
poly = sp.Poly(Qplus, x, y)
for (i,j), coeff in poly.terms():
    assert coeff != 0
    assert 0 <= i <= 10 and 0 <= j <= 15

Jplus = reduce_c3(jac(P, Qplus))
residual = sp.factor(Jplus - 1)
target_residual = -(z-1)**2*(12*z**3 + 4*z**2 + 4*z + 1)
assert sp.expand(residual - target_residual) == 0

Jtw_plus = sp.cancel(Jplus.subs(subs) * t**2 / zt)
diff_plus = sp.series(Jtw_plus - t**2/zt, t, 0, 15).removeO().expand()
for k in range(0,10):
    assert sp.expand(diff_plus.coeff(t,k)) == 0
assert sp.expand(diff_plus.coeff(t,10) + 21*W**2) == 0

print("PASS native degenerate-cusp leakage control")
print("J(P,Q)|15c^3=1 =", sp.factor(Junit))
print("first terminal mismatch before x^7 correction: 4*W at row k=6")
print("after +(2/7)x^7: J-1 =", residual)
print("first terminal mismatch after correction: -21*W^2 at row k=10")
