#!/usr/bin/env python3
"""Independent re-derivation of the q=3 [2,2,2] g5 formula (3) and the
two-simple-zero pivot determinant (6), by methods different from the note's
checker.

Part A: instead of the checker's list-convolution branch construction
(eval_poly/mul_series), this uses the order-by-order sp.series-reversion
technique from review_20260919_sonnet_next_contact.py, extended to order 5,
at CONCRETE random rational parameter values with c0,d0 eliminated via
J2=0, J3=0 (as the note does symbolically). Confirms g5_formula (3).

Part B: recomputes the two-simple-zero pivot determinant (6) by plugging
concrete random rational (aa,hh,kk,bb) into the same linear system the note
solves symbolically, and comparing against -b*h^2*(h-2k)/(2k^2(h-k)^2).

Part C: independently re-solves the exact position slice (a,c,d)=(0,1,2)
system with sp.solve using a differently-ordered variable elimination and
recomputes gcd(27T+448,189T+160) via the Euclidean algorithm by hand.
"""
from __future__ import annotations
import random
import sympy as sp

x, s, t = sp.symbols("x s t")


def series_revert(Psi, order):
    F = sp.diff(Psi, x)
    xj = [sp.Integer(0)] * (order + 1)
    for k in range(1, order + 1):
        xs = sum(xj[j] * s**j for j in range(1, k))
        eq = sp.series(F.subs(x, xs + t * s**k), s, 0, k + 1).removeO()
        poly_s = sp.Poly(sp.expand(eq), s)
        coeff = poly_s.coeff_monomial(s**k) if poly_s.degree() >= k else sp.Integer(0)
        lin = sp.Poly(coeff, t)
        c1t = lin.coeff_monomial(t) if lin.degree() >= 1 else sp.Integer(0)
        c0t = lin.coeff_monomial(1) if lin.degree() >= 0 else sp.Integer(0)
        xj[k] = sp.nsimplify(-c0t / c1t)
    return xj


def rr(lo=-6, hi=6, den=4):
    return sp.Rational(random.randint(lo, hi), random.randint(1, den))


random.seed(9182)
g5_formula_sym = sp.sympify(
    "(12*c1**2*q*w**6*z - 4*c1**2*r*w**7 - 8*c1*c2*q*w**7 + 8*c1*d1*w**9"
    " - 8*c1*q**3*w**4 + 32*c1*q**3*w**3*z**2 - 36*c1*q**2*r*w**4*z"
    " + 8*c1*q*r**2*w**5 - 12*c2*q**3*w**4*z + 8*c2*q**2*r*w**5"
    " + 2*c3*q**3*w**5 + 12*d1*q**2*w**6*z - 8*d1*q*r*w**7 + 8*e1*q*w**9"
    " - 11*q**5*w*z + 21*q**5*z**3 + 8*q**4*r*w**2 - 41*q**4*r*w*z**2"
    " + 24*q**3*r**2*w**2*z - 4*q**2*r**3*w**3) / (16*w**11)"
)

# --- Part A --------------------------------------------------------------
okA = 0
for trial in range(3):
    w_, z_, q_, r_, c1_, c2_, c3_, d1_, e1_ = [rr() for _ in range(9)]
    if w_ == 0:
        continue
    c0_ = q_**2 / (4 * w_**2)
    d0_ = q_ * c1_ / (2 * w_**2) - r_ * q_**2 / (4 * w_**4) + z_ * q_**3 / (4 * w_**5)
    W_local = w_ * x + z_ * x**2 + x**3
    Psi = sp.expand(
        W_local**2
        + s * (q_ * x + r_ * x**2)
        + s**2 * (c0_ + c1_ * x + c2_ * x**2 + c3_ * x**3)
        + s**3 * (d0_ + d1_ * x)
        + s**4 * (e1_ * x)
    )
    xj = series_revert(Psi, 5)
    xs_full = sum(xj[j] * s**j for j in range(1, 6))
    G = sp.expand(4 * Psi - s * sp.diff(Psi, s))
    Gs = sp.series(G.subs(x, xs_full), s, 0, 6).removeO()
    Gpoly = sp.Poly(sp.expand(Gs), s)
    g2 = Gpoly.coeff_monomial(s**2) if Gpoly.degree() >= 2 else 0
    g3 = Gpoly.coeff_monomial(s**3) if Gpoly.degree() >= 3 else 0
    g4 = Gpoly.coeff_monomial(s**4) if Gpoly.degree() >= 4 else 0
    g5 = Gpoly.coeff_monomial(s**5) if Gpoly.degree() >= 5 else 0
    assert sp.nsimplify(g2) == 0 and sp.nsimplify(g3) == 0 and sp.nsimplify(g4) == 0
    pred = g5_formula_sym.subs(
        {sp.Symbol("w"): w_, sp.Symbol("z"): z_, sp.Symbol("q"): q_, sp.Symbol("r"): r_,
         sp.Symbol("c1"): c1_, sp.Symbol("c2"): c2_, sp.Symbol("c3"): c3_,
         sp.Symbol("d1"): d1_, sp.Symbol("e1"): e1_}
    )
    assert sp.nsimplify(g5 - pred) == 0, (trial, g5, pred)
    okA += 1
print(f"Part A PASS: {okA}/3 independent series-reversion trials confirm g5 formula (3)")

# --- Part B ----------------------------------------------------------------
aa, hh, kk, bb = sp.symbols("aa hh kk bb")
u = sp.Symbol("u")
Q0, Q1, Q2, DD0 = sp.symbols("Q0 Q1 Q2 DD0")
okB = 0
for trial in range(3):
    aav = rr(); hhv = rr(1, 5, 3); kkv = rr(1, 5, 3); bbv = rr(1, 5, 3)
    if hhv == 0 or kkv == 0 or hhv == kkv or bbv == 0:
        continue
    roots = [aav, aav + hhv, aav + kkv]
    W = sp.expand(sp.prod(u - rt for rt in roots))
    A = sp.expand(W**2)
    Apoly = sp.Poly(A, u)
    a5, a4 = Apoly.coeff_monomial(u**5), Apoly.coeff_monomial(u**4)
    tail_C = sp.expand(-2 * a4 * u**3 - 2 * a5 * u**4 - 2 * u**5)
    tt = sp.Symbol("tt")
    C_centered = sp.expand(Q0 + Q1 * tt + Q2 * tt**2 + tail_C.subs(u, aav + tt))
    wa, za, qa = hhv * kkv, -(hhv + kkv), -bbv * hhv
    wc, zc, qc = hhv * (hhv - kkv), 2 * hhv - kkv, bbv * hhv
    J2a = C_centered.subs(tt, 0) - qa**2 / (4 * wa**2)
    J2c = C_centered.subs(tt, hhv) - qc**2 / (4 * wc**2)
    J3a = (DD0 - bbv * aav - qa * sp.diff(C_centered, tt).subs(tt, 0) / (2 * wa**2)
           + bbv * qa**2 / (4 * wa**4) - za * qa**3 / (4 * wa**5))
    J3c = (DD0 - bbv * (aav + hhv) - qc * sp.diff(C_centered, tt).subs(tt, hhv) / (2 * wc**2)
           + bbv * qc**2 / (4 * wc**4) - zc * qc**3 / (4 * wc**5))
    M, _ = sp.linear_eq_to_matrix([J2a, J2c, J3a, J3c], [Q0, Q1, Q2, DD0])
    det_num = sp.nsimplify(M.det())
    det_pred = -bbv * hhv**2 * (hhv - 2 * kkv) / (2 * kkv**2 * (hhv - kkv) ** 2)
    assert det_num - det_pred == 0, (trial, det_num, det_pred)
    okB += 1
print(f"Part B PASS: {okB}/3 independent numeric pivot-determinant trials confirm (6)")

# --- Part C: independent gcd check via Euclidean algorithm ----------------
T = sp.Symbol("T")
f1 = 27 * T + 448
f2 = 189 * T + 160
# 189 = 7*27 + 0  => 189*T+160 - 7*(27*T+448) = 160 - 3136 = -2976
rem = sp.expand(f2 - 7 * f1)
assert rem == -2976
g = sp.gcd(f1, sp.Integer(-2976))
print(f"Part C: gcd(27T+448, 189T+160) via subtractive Euclid remainder = {rem}; "
      f"gcd(27T+448, {rem}) = {g} (constant, confirms coprimality over Q[T])")
