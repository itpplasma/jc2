#!/usr/bin/env python3
"""Local verification of the a_E ledger (02-result.md, Theorem A).

Setting: (s,t) local coordinates on a smooth compactification near a generic
point of a boundary component E = {t = 0}.  Write P~ = t^alpha u1, Q~ = t^beta u2
(P~, Q~ the shifted functions P - a0 / Q - v0 when constant on E, or P, Q
themselves).  Claim: ord_E(dP ^ dQ) = alpha + beta - 1 + rho with rho >= 0, and
rho = 0 iff (u1^beta / u2^alpha)|_E is nonconstant  ((alpha,beta) != (0,0)).
For (alpha,beta) = (0,0) (both nonconstant on E): ord_E >= 0.

Fibre dictionary at a point p of a P-dicritical E where P|_E is unramified:
  pole type  (Q = t^-n u): ord_E(dP^dQ) = -n-1, fibre pole order n.
  D type     (Q - v0 = f, f_t = t^(a-1) unit): ord_E = a-1, fibre zero order a.

Exit code 0 iff all checks pass.  Prints one line per check.
"""
import sys
import sympy as sp

s, t = sp.symbols('s t')
fails = 0


def ord_t(expr):
    """t-adic order of a Laurent polynomial in t with coefficients in Q[s]
    (order of the lowest t-power whose coefficient is not identically 0)."""
    expr = sp.expand(expr)
    if expr == 0:
        return sp.oo
    pw = sp.Poly(sp.expand(expr * t**200), t)  # shift to make a polynomial
    orders = [m[0] for m in pw.monoms()]
    return min(orders) - 200


def wedge_coeff(P, Q):
    """coefficient of ds ^ dt in dP ^ dQ."""
    return sp.simplify(sp.diff(P, s) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, s))


def check(name, cond):
    global fails
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails += 1


# --- (i) pole-type P-dicritical: P = a + s (P|_E unramified), Q = t^-n u
for n in (1, 2, 3, 5):
    u = 1 + s + 2 * t + s * t + t**2
    P = 7 + s
    Q = t**(-n) * u
    w = wedge_coeff(P, Q)
    check(f'pole-type n={n}: ord_E(dP^dQ) = -n-1', ord_t(w) == -n - 1)
    # fibre s = 0: pole order of Q
    Qf = sp.expand(Q.subs(s, 0) * t**(n))
    check(f'pole-type n={n}: fibre pole order n', Qf.subs(t, 0) != 0)

# --- (ii) D-type P-dicritical: valid Keller local model f_t = t^(a-1) * unit
for a in (1, 2, 3, 4):
    U = 1 + s + t
    f = s + s**2 + sp.integrate(t**(a - 1) * U, (t, 0, t))
    P = 3 + s
    Q = 5 + f
    w = wedge_coeff(P, Q)
    check(f'D-type a={a}: ord_E(dP^dQ) = a-1', ord_t(w) == a - 1)
    for s0 in (0, sp.Rational(1, 3), 2):
        g = sp.expand(f.subs(s, s0) - f.subs({s: s0, t: 0}))
        check(f'D-type a={a}: fibre s={s0} zero order = a', ord_t(g) == a)

# --- (ii') MUTATION: non-Keller local model (interior zero curve of dP^dQ)
j = 2
f_bad = s * (1 + t) + t**(j + 1) * (1 + s)
w = wedge_coeff(3 + s, 5 + f_bad)
# w = s + (j+1) t^j (1+s): vanishes on an interior curve, ord_E = 0 but the
# fibre s=0 has zero order j+1 != a_E = 1.  Shows why the dictionary needs the
# Keller confinement div(dP^dQ) subset boundary.
check('mutation: interior zero curve gives ord_E = 0', ord_t(w) == 0)
check('mutation: fibre order (j+1) != a_E (=1)',
      ord_t(sp.expand(f_bad.subs(s, 0))) == j + 1)
check('mutation: coefficient vanishes at an interior point', w.subs({s: 0, t: 0}) == 0)

# --- (iii) general alpha, beta with resonance criterion
cases = [
    # (alpha, beta, u1, u2, expected rho)
    (-2, -3, 1 + s + t, 1 + 2 * s + t, 0),          # corner, nonresonant
    (-1, -1, 1 + s + t, 2 * (1 + s + t) + 3 * t * s**2, 1),  # resonant: Q/P|_E = 2, rho = 1
    (-1, -1, 1 + s + t, 2 * (1 + s + t) + 3 * t**2 * s**2, 2),  # resonant, rho = 2
    (-2, -1, (1 + s)**2 + t, (1 + s) + t * s, 1),   # Q^2/P|_E = 1 const -> resonant
    (1, -2, 1 + s + t, 1 + s**2 + t, 0),            # finite-vertical P, Q pole
    (2, 3, 1 + s + t, 1 + 3 * s + t, 0),            # contracted to finite point
    (0, -2, s + 1 + t, 1 + s + t, 0),               # P dicritical, Q pole  (a=-2)
    (0, 1, s + 1 + t, 1 + s + t, 0),                # P dicritical, Q const finite
]
for alpha, beta, u1, u2, rho_exp in cases:
    P = t**alpha * u1
    Q = t**beta * u2
    w = wedge_coeff(P, Q)
    o = ord_t(w)
    rho = o - (alpha + beta - 1)
    ratio = sp.simplify((u1**beta / u2**alpha).subs(t, 0))
    nonconst = sp.diff(ratio, s) != 0
    check(f'(alpha,beta)=({alpha},{beta}): rho={rho} >= 0', rho >= 0)
    check(f'(alpha,beta)=({alpha},{beta}): rho==0 iff ratio nonconstant',
          (rho == 0) == nonconst)
    if rho_exp is not None:
        check(f'(alpha,beta)=({alpha},{beta}): rho == {rho_exp}', rho == rho_exp)

# --- (iv) line at infinity of P^2 for a pair of degrees (dP,dQ): resonance
# at L is exactly the classical common-power relation of the leading forms.
x, y = sp.symbols('x y')
# a Keller pair (automorphism): P = x + y^2, Q = y ; chart at [0:1:0]: x = s/t, y = 1/t
P = x + y**2
Q = y
Pl = P.subs({x: s / t, y: 1 / t})
Ql = Q.subs({x: s / t, y: 1 / t})
w = wedge_coeff(Pl, Ql)
check('P^2 chart: ord_L(dP^dQ) = -3 for automorphism (x+y^2, y)', ord_t(sp.expand(w)) == -3)
# non-Keller pair with nonconstant ratio of leading forms: P = x^2 + y^2, Q = x y + y
P = x**2 + y**2
Q = x * y + y
Pl = P.subs({x: s / t, y: 1 / t})
Ql = Q.subs({x: s / t, y: 1 / t})
w = wedge_coeff(Pl, Ql)
check('P^2 chart: generic pair nonresonant at L: ord = -(2+2)-1 = -5', ord_t(sp.expand(w)) == -5)

print('FAILS =', fails)
sys.exit(1 if fails else 0)
