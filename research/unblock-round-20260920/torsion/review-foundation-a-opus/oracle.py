# Independent sympy oracle for the review of Lemma S / Lemma L (notes 25, 26, 28).
# (1) Non-birational member: slice restriction of Res is a square (H_1 image kZ, k=2).
# (2) (r,d)=(3,2): reduced Bif equation on u-lines is u-monic and transverse; generic count = N.
from sympy import symbols, integrate, resultant, discriminant, factor_list, Poly, degree, sqf_part, Rational, expand, diff
xi, a0, a1, a2, v, u, t = symbols('xi a0 a1 a2 v u t')
# (1)
b = 2*xi**2; p = xi**2 + a1*xi + a0
Q = integrate(expand(diff(p, xi)*b).subs(xi, t), (t, 0, xi))
R = expand(resultant(p, Q + v, xi))
print("(1) Res factors over Q:", factor_list(R)[1])
print("(1) slice a1=0,a0=-u:", factor_list(expand(R.subs({a1: 0, a0: -u})))[1])
# (2)
b = xi**2 + Rational(1, 3)*xi - Rational(2, 7)
p = xi**3 + a2*xi**2 + a1*xi - u
Q = integrate(expand(diff(p, xi)*b).subs(xi, t), (t, 0, xi))
R = expand(resultant(p, Q + v, xi))
print("(2) deg_v Res =", degree(R, v), " LC_v =", Poly(R, v).LC())
Phi = discriminant(Poly(R, v))
fl = factor_list(Phi.as_expr())
for f, m in fl[1]:
    P = Poly(f, u)
    print("(2) factor mult", m, "deg_u", P.degree(), "LC_u", P.LC(), "total deg", Poly(f, a1, a2, u).total_degree())
    # transversality: f squarefree in u at a random line
    g = Poly(f.subs({a1: Rational(5, 11), a2: Rational(-3, 13)}), u)
    print("    random line: deg", g.degree(), "squarefree deg", Poly(sqf_part(g.as_expr()), u).degree())
fs = [f.subs({a1: Rational(5, 11), a2: Rational(-3, 13)}) for f, m in fl[1]]
print("(2) resultant of the two factors on the random line:", resultant(fs[0], fs[1], u) != 0)
