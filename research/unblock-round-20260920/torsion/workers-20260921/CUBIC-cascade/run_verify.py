"""Runs verify_member on explicit members of every family found (N = 4,5,7,8,10,11), including
compositions with a further polynomial s(u), the exotic (1:1) line family for N=8, the g-constant
family (N even), the f-constant (AD) family (N=7), and mutation controls."""
import sys
from sympy import symbols, sqrt, Rational, expand, S, Poly, diff, factor
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from verify_member import verify, u, Z, build_B
from cascade import cascade, F, G

ok = True


def scale_member(f, g, c, N, lam):
    """weight scaling Z -> lam Z: (f, g, c_k) -> (lam^2 f, lam^3 g, lam^(N-k) c_k); keeps J in C[u] and integrality."""
    f2, g2 = expand(lam**2 * f), expand(lam**3 * g)
    c2 = {k: expand(lam**(N - k) * v) for k, v in c.items()}
    for e in [f2, g2] + list(c2.values()):
        assert all(co.is_Rational for co in Poly(e, u).coeffs()), ("irrational after scaling", e)
    return f2, g2, c2

s = u**2 + u          # a non-monomial reparametrization (two weights) used throughout
# --- N = 4, Theorem 34 case (b): f = s, g = g0, constants c2 = kappa/3 (any), c0 = nu
ok &= verify("N=4 Thm34(b) s=u^2+u", 4, u**2 + u, 5, {2: 7, 0: 2, 3: 3, 1: -Rational(20, 3)})  # c1 = mu/3 = -4 g0/3
# --- N = 5: family f = s^2 + f0, g = s^3/3 + g2 s^2 + g1 s + g0, constants from families.py
def fam5(g2, g1, g0, sv):
    g2, g1, g0 = S(g2), S(g1), S(g0)
    f0 = 2*g1 - 3*g2**2
    c = {4: -Rational(5, 2)*g2, 2: -Rational(5, 3)*(g0 - 2*g1*g2 + 3*g2**3),
         1: Rational(5, 9)*(6*g0*g2 + g1**2 - 12*g1*g2**2 + 9*g2**4), 3: 4}
    return sv**2 + f0, sv**3/3 + g2*sv**2 + g1*sv + g0, c
f, g, c = fam5(0, 0, 0, u);        ok &= verify("N=5 cusp face s=u", 5, f, g, c)
f, g, c = fam5(0, 2, 1, u);        ok &= verify("N=5 nodal (g1=2) s=u", 5, f, g, c)
f, g, c = fam5(3, 2, 1, s);        ok &= verify("N=5 nodal g2=3 s=u^2+u", 5, f, g, c)
# --- N = 7: family 1: f = s^2 + 3 sqrt2 g1/2, g = (sqrt2/6) s^3 + g1 s + g0
def fam7(g1, g0, sv):
    g1, g0 = S(g1), S(g0)
    r2 = sqrt(2)
    c = {5: 7*r2*g1/5, 4: -7*g0/3, 2: -7*r2*g0*g1/3, 1: Rational(7, 18)*(4*g0**2 + 3*r2*g1**3), 6: r2, 3: 2}  # c6, c3 (3|k) are shears; chosen so the lam = sqrt2 scaling is rational
    return sv**2 + 3*r2*g1/2, r2/6*sv**3 + g1*sv + g0, c
# choose g1 = sqrt2 * h, g0 = 0 and scale by lam = sqrt2 so that the member is rational (alpha^3 = 18 beta^2: (2, 2/3))
f, g, c = fam7(sqrt(2), 0, u);     f, g, c = scale_member(f, g, c, 7, sqrt(2)); ok &= verify("N=7 fam1 nodal s=u (scaled)", 7, f, g, c)
f, g, c = fam7(sqrt(2), 0, s);     f, g, c = scale_member(f, g, c, 7, sqrt(2)); ok &= verify("N=7 fam1 nodal s=u^2+u (scaled)", 7, f, g, c)
# N = 7 (AD) control: f constant e, g arbitrary; constraints c5 = -14 e/15, c2 = -2 e c4/3 (from R_7)
e = 3; c4 = 5
ok &= verify("N=7 (AD) f=const g=u^3+u", 7, S(e), u**3 + u, {5: -Rational(14, 15)*e, 4: c4, 2: -Rational(2, 3)*e*c4, 1: 11})
# --- N = 8: g-constant family (c7 = 0, c5 = -8 g0/9, c1 = -4 c4 g0/3), f arbitrary
g0 = 2; c4 = 3
ok &= verify("N=8 g=const f=u^3+u", 8, u**3 + u, S(g0), {7: 0, 5: -Rational(8, 3)*g0, 4: c4, 1: -Rational(4, 3)*c4*g0, 2: 5})
# N = 8 exotic (1:1) line family (exotic_line.py, c7 = 1, e, delta free; here e = 3, delta = 2)
ev, dv = S(3), S(2)
c8 = {7: 1, 1: 7*(-320*dv + 19683*ev**3)/(25920*ev), 2: (-512000*dv + 12597120*ev**3 - 750141*ev**2)/(2073600*ev),
      4: -7*(34560*ev - 343)/51200, 5: -(8640*ev - 343)/1600}
aN, aN1 = Rational(40, 81), Rational(7, 81)
t = u**2 + u; f0 = 1
f = aN*t + f0; g = (ev - aN1*f0)/aN - aN1*t
ok &= verify("N=8 exotic line t=u^2+u", 8, f, g, c8)
# N = 8 family 1 (cubic cofactor of the line, c7 = -16 g2/7 != 0)
def fam8_1(g2, g0, sv):
    g2, g0 = S(g2), S(g0)
    r3 = sqrt(3)
    c = {7: -16*g2/7, 5: -Rational(8, 75)*(25*g0 + 3*g2**3), 4: Rational(16, 15)*g2*(5*g0 - 3*g2**3),
         2: Rational(4, 45)*(25*g0**2 + 6*g0*g2**3 - 15*g2**6), 1: -Rational(32, 1125)*g2*(125*g0**2 - 150*g0*g2**3 + 57*g2**6)}
    return sv**2 - Rational(3, 5)*g2**2, r3/3*sv**3 + g2*sv**2 + 3*r3*g2**2/5*sv + g0, c
# g2 = sqrt3 h, g0 = sqrt3 k, scale by lam = sqrt3 (alpha^3 = 3 beta^2: (3,3)) -> rational member
f, g, c = fam8_1(sqrt(3), 2*sqrt(3), u);  f, g, c = scale_member(f, g, c, 8, sqrt(3)); ok &= verify("N=8 fam1 (c7!=0) s=u (scaled)", 8, f, g, c)
# --- N = 10: weighted face F^3 = 6 G^2 has the rational member (6,6); reparametrized by s = u^2+u
ok &= verify("N=10 WH face s=u", 10, 6*u**2, 6*u**3, {})
ok &= verify("N=10 WH face s=u^2+u", 10, 6*s**2, 6*s**3, {9: 1, 6: 2})
# N = 10 g-constant family: R_10(F, g0) = delta forces c7 = -10 g0/3, c5 = -8 g0 c8/3, c1 = 280 g0^3/81 - 4 g0 c4/3
g0, c8, c4 = S(2), S(3), S(5)
ok &= verify("N=10 g=const f=u^3+u", 10, u**3 + u, g0, {7: -Rational(10, 3)*g0, 8: c8, 5: -Rational(8, 3)*g0*c8, 4: c4,
                                                       1: Rational(280, 81)*g0**3 - Rational(4, 3)*g0*c4, 2: 1})
# --- mutation control: wrong integration constant (b_2 -> b_2 + u) must break J in C[u]
b, R, consts, J = cascade(4, verbose=False)
f, g = u**2 + u, S(5)
subs = {consts[3]: 3, consts[2]: 7, consts[1]: -Rational(20, 3), consts[0]: 2}  # valid Theorem 34(b) member
B = Z**4 + sum(b[k].subs(subs).subs({F: f, G: g}) * Z**k for k in range(4)) + u*Z**2
A = Z**3 + f*Z + g
Jm = expand(diff(A, Z)*diff(B, u) - diff(A, u)*diff(B, Z))
print("[mutation b_2 -> b_2 + u, N=4] J =", factor(Jm), " Z-degree:", Poly(Jm, Z).degree(), "(must be > 0)")
ok &= Poly(Jm, Z).degree() > 0
# --- 3 | N control: (A, A^2 + Z) with f const has J = -g' in C[u]; descent to (3,1)
f, g = S(2), u**3 + u
A = Z**3 + f*Z + g; B = expand(A**2 + Z)
Jd = expand(diff(A, Z)*diff(B, u) - diff(A, u)*diff(B, Z))
print("[N=6 descent control] J(A, A^2+Z) =", Jd, "; B - A^2 = Z, so u is integral over C[A,Z] (g monic in u)")
ok &= Poly(Jd, Z).degree() == 0 and Jd != 0
print("ALL MEMBER CHECKS OK" if ok else "SOME CHECK FAILED")
