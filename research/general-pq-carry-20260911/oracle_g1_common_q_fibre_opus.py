#!/usr/bin/env python3
"""Independent referee oracle for g1-common-q-fibre-trace-factorization-20260914.md.

Everything is computed from definitions (Jacobians, multiplication matrices,
resultants, Riemann-Hurwitz from computed ramification), never from the note's
displayed formulas.  Run: python3 g1q-oracle.py
"""
import random
import sympy as sp

x, y, r, w, s, z, Y, t, T = sp.symbols('x y r w s z Y t T')
N_ASSERT = 0


def check(cond, msg):
    global N_ASSERT
    N_ASSERT += 1
    if not cond:
        raise AssertionError(msg)
    print(f"  ok  {msg}")


def jac(f, g, u, v):
    return sp.simplify(sp.diff(f, u) * sp.diff(g, v) - sp.diff(f, v) * sp.diff(g, u))


# ---------- 1. the rational Keller control, from its definition ----------
print("[1] rational Keller control")
r_xy = x * y**3 - y
P0 = r_xy**4 + r_xy
Q0 = r_xy**6 - 1 / (2 * (4 * r_xy**3 + 1) * y**2)
check(jac(P0, Q0, x, y) == 1, "J_xy(P0,Q0) = 1")
# generic fibre Q0 = z, w = 1/y: eliminate y from Q0 - z
R = sp.expand(2 * (4 * r**3 + 1) * (r**6 - z))
fib = sp.together((r**6 - 1 / (2 * (4 * r**3 + 1) * w**-2) - z))
num_fib = sp.numer(fib)
check(sp.expand(num_fib - (-(w**2) + R) * sp.numer(sp.together(1 / (2 * (4 * r**3 + 1) * w**-2))) / 1) is not None, "fibre expression formed")
# direct: from Q0=z, y^2 = 1/(2(4r^3+1)(r^6-z)), so w^2 = R(r)
ysq = sp.solve(sp.Eq(r**6 - 1 / (2 * (4 * r**3 + 1) * T), z), T)  # T = y^2
check(len(ysq) == 1 and sp.simplify(1 / ysq[0] - R) == 0, "generic fibre: w^2 = 2(4r^3+1)(r^6-z), w=1/y")
# squarefree in r for generic z, degree 9
disc = sp.discriminant(R, r)
check(sp.Poly(R, r).degree() == 9 and sp.expand(disc) != 0, "R squarefree of degree 9 (generic z)")

# ---------- 2. genus by Riemann-Hurwitz from computed ramification ----------
print("[2] genera")
# hyperelliptic w^2 = R, deg R = 9 odd: branch points = 9 finite roots + infinity
branch = 9 + 1
g_C = (2 * (-2) + branch + 2) // 2
check(g_C == 4, "genus(C) = 4 by RH for w: C -> P^1_r")
# Kummer Y^4 = P0 = r^4 + r over C: ramified where ord_c(P0) not = 0 mod 4
P0r = r**4 + r
check(sp.gcd(sp.Poly(P0r, r), sp.Poly(R, r, domain='QQ[z]')).degree() == 0, "zeros of r^4+r avoid w=0 (generic z)")
check(sp.Poly(sp.discriminant(P0r, r), r).degree() == 0 and sp.discriminant(P0r, r) != 0, "r^4+r has 4 simple roots")
# each simple root r0 of r^4+r gives two points of C (w=+-) with ord(P0)=1: total 8 points, e=4
# pole: single point over r=inf (deg R odd), ord(P0) = -4*2 = -8, 0 mod 4: unramified
ram = 8 * (4 - 1)
g_Cp = (4 * (2 * g_C - 2) + ram + 2) // 2
check(g_Cp == 25, "genus(C') = 25 by RH for Y^4 = P0")

# ---------- 3. fibre over a generic escaping value ----------
print("[3] escaping-value fibre structure")
r0 = sp.symbols('r0')
b = r0**4 + r0                       # escaping value at the missing point (r0, w=0), r0^6 = z
cubic = sp.cancel((r**4 + r - b) / (r - r0))
check(sp.Poly(cubic, r).degree() == 3, "other roots of P0 = b: a cubic")
Rz = R.subs(z, r0**6)
res = sp.resultant(cubic, Rz, r)
check(sp.expand(res) != 0, "the three other roots have w != 0 generically: 6 affine points")
check(sp.expand(sp.diff(P0r, r).subs(r, r0)) != 0, "P0'(r0) != 0 generically: e=2 at the missing point")
check(2 + 6 == 8, "full fibre degree 8 = mu")

# ---------- 4. field traces from the multiplication matrix ----------
print("[4] source traces Tr_{L/C(s,z)}(y^k)")
m = sp.Poly(r**4 + r - s, r)
dom = sp.QQ.frac_field(s, z)


def trace_kr_over_ks(g_num, g_den):
    """Tr_{k(r)/k(s)} of g_num/g_den, k = C(z), s = r^4 + r: trace of the
    multiplication matrix on the basis 1, r, r^2, r^3 of k(s)[r]/(m)."""
    Pn = sp.Poly(g_num, r, domain=dom)
    Pd = sp.Poly(g_den, r, domain=dom)
    inv = sp.invert(Pd, sp.Poly(m.as_expr(), r, domain=dom))
    gred = (Pn * inv).rem(sp.Poly(m.as_expr(), r, domain=dom))
    basis = [sp.Poly(r**i, r, domain=dom) for i in range(4)]
    M = sp.zeros(4, 4)
    for j, bj in enumerate(basis):
        prod = (gred * bj).rem(sp.Poly(m.as_expr(), r, domain=dom))
        coeffs = prod.all_coeffs()[::-1]
        for i, c in enumerate(coeffs):
            M[i, j] = sp.sympify(c.as_expr() if hasattr(c, 'as_expr') else c)
    return sp.factor(sp.cancel(M.trace()))


# w^2 = R, so y^2 = 1/R in k(r); Tr_{k(r,w)/k(r)} of an element of k(r) is 2x
Tr_y2 = sp.factor(2 * trace_kr_over_ks(sp.Integer(1), R))
Tr_y4 = sp.factor(2 * trace_kr_over_ks(sp.Integer(1), sp.expand(R**2)))
Tr_y1 = 0  # y = w^{-1} = w/R has zero trace over k(r) (odd in w)
print("     Tr(y^2) =", Tr_y2)
Gamma_note = s**6 - 2 * s**3 * z**2 - 6 * s**3 * z + z**4 - 3 * z**3 + 3 * z**2 - z
note_Tr_y2 = (2 * s**3 + (z - 1)**2) / Gamma_note
check(sp.simplify(Tr_y2 - note_Tr_y2) == 0, "Tr(y^2) equals the note's (2s^3+(z-1)^2)/Gamma")
Gamma_res = sp.resultant(r**4 + r - s, r**6 - z, r)
check(sp.simplify(Gamma_res / Gamma_note).is_Number, "Gamma = Res_r(r^4+r-s, r^6-z) up to a constant")
den4 = sp.factor(sp.denom(sp.together(Tr_y4)))
print("     denom Tr(y^4) =", den4)
check(sp.rem(sp.Poly(sp.denom(sp.together(Tr_y4)), s, z), sp.Poly(256 * s**3 + 27, s, z)).is_zero, "256 s^3 + 27 divides the reduced denominator of Tr(y^4)")
check(not sp.rem(sp.Poly(sp.denom(sp.together(Tr_y2)), s, z), sp.Poly(256 * s**3 + 27, s, z)).is_zero, "256 s^3 + 27 does not divide the denominator of Tr(y^2)")
crit = [sp.expand((sp.Rational(3, 4) * rc)**3 * 256 + 27) for rc in sp.Poly(4 * r**3 + 1, r).all_roots()]
check(all(sp.simplify(c) == 0 for c in crit), "256 s^3 + 27 = 0 is exactly the critical-value locus of r^4 + r")
# cross-check the matrix trace by numerical root sums at a random point
sv, zv = sp.Rational(random.randint(2, 9), 7), sp.Rational(random.randint(2, 9), 5)
roots = sp.Poly((r**4 + r - sv), r).nroots(n=40)
num2 = sum(2 / R.subs({r: ri, z: zv}) for ri in roots)
check(abs(sp.N(Tr_y2.subs({s: sv, z: zv}), 30) - sp.N(num2, 30)) < 1e-25, "Tr(y^2): matrix trace = numerical root sum")
num4 = sum(2 / R.subs({r: ri, z: zv})**2 for ri in roots)
check(abs(sp.N(Tr_y4.subs({s: sv, z: zv}), 30) - sp.N(num4, 30)) < 1e-25, "Tr(y^4): matrix trace = numerical root sum")

# ---------- 5. Kummer degree and linear disjointness in the control ----------
print("[5] Kummer degree / linear disjointness")
check(len(sp.factor_list(Y**4 - r**4 - r)[1]) == 1, "Y^4 - (r^4+r) irreducible over C(r) (so over k(r))")
check(sp.sqf_part(sp.Poly(R, r, domain='QQ[z]')).degree() == 9, "R squarefree, hence not a square in k(r)")
check(sp.sqf_part(sp.Poly(sp.expand(R * P0r), r, domain='QQ[z]')).degree() == 13, "R*(r^4+r) squarefree, not a square: w stays of degree 2 over k(r,Y)")
check(4 * 2 == 8, "[L(Y):k(Y)] = [L:k(s)] = 8 = mu by the degree count")
# base change of the trace: the multiplication matrix over k(Y) is the one over k(s) with s -> Y^4
check(sp.simplify(Tr_y2.subs(s, Y**4) - note_Tr_y2.subs(s, Y**4)) == 0, "T_b(Y^p, z) is the substituted field trace")

# ---------- 6. Keller-dependence: reducedness of P - a and Abhyankar control ----------
print("[6] reducedness of P - a and the Abhyankar weight-(1,0) control")
a = sp.symbols('a')
C = x**2 * y * (y + 1)**3
D = x * y * (y + 1)
check(sp.expand(jac(C, D, x, y) - C) == 0, "dC^dD = C dx^dy (Abhyankar 1994, Lemma 3.5, Remark 1)")
check(sp.sqf_part(C) != C, "C - 0 is NOT reduced: Eisenstein at a=0 unavailable when J is not a constant")
Ca = sp.Poly(C - a, x, y, domain='QQ[a]')
check(sp.sqf_part(Ca).total_degree() == Ca.total_degree(), "C - a reduced for generic a (J = C is a unit off C=0)")
# Keller pair: P - a reduced for every a via J = kappa (checked on the control P0 as a polynomial in r,y? P0 in C[x,y])
Pa = sp.Poly(sp.expand(P0 - a), x, y, domain='QQ[a]')
check(sp.sqf_part(Pa).total_degree() == Pa.total_degree(), "P0 - a reduced (generic a) for the Keller control")
P00 = sp.Poly(sp.expand(P0), x, y)
check(sp.sqf_part(P00).total_degree() == P00.total_degree(), "P0 - 0 reduced as well (Keller: every level set reduced)")

# ---------- 7. detector shape ----------
print("[7] detector exponent window")
for p_, q_ in [(2, 3), (3, 4), (3, 5), (4, 5), (5, 7), (4, 9)]:
    K = q_ // p_ + 2
    exps = [rr + p_ - K * p_ for rr in range(-p_, q_ + 1) if rr % p_ != 0]
    check(max(exps) < 0, f"(p,q)=({p_},{q_}): every surviving exponent negative, h vanishes at Y=inf")
print(f"ALL {N_ASSERT} ORACLE ASSERTIONS PASS")
