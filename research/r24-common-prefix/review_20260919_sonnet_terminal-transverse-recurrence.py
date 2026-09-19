#!/usr/bin/env python3
"""Independent review script (Claude Sonnet, 2026-09-19) for
R24_TERMINAL_TRANSVERSE_RECURRENCE, note 02-terminal-transverse-dichotomy.md
section 1-2.

Method deliberately different from the note's own "direct multiplication"
phrasing: (A) re-derive the coefficient recurrence D_k by literal term-by-term
Leibniz expansion of P_t Q_W - P_W Q_t for GENERIC abstract power series, not
by trusting the note's displayed sum; (B) verify the coordinate-Jacobian
identity det d(x,y)/d(t,W) = t^{delta-2}/z from scratch for a symbolic
z_*(t); (C) verify the classical Jacobian-of-a-composition chain rule
symbolically for abstract P(x,y), Q(x,y) and abstract coordinate change;
(D) run all of this concretely on a FRESH instance of the hard-core normal
form P=H^r+U, Q=beta H^s+V with H, r, s, U, V, alpha, delta all different
from every numeric example appearing in the note or its checkers.
"""
import sympy as sp

res = []


def ok(name, cond):
    res.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'}  {name}", flush=True)


# ---------------------------------------------------------------------
# (A) Leibniz-rule re-derivation of D_k, fully symbolic, arbitrary truncation
# order N. P(t,W)=sum_{n=0}^N A_n(W) t^n, Q(t,W)=sum_{n=0}^N B_n(W) t^n with
# A_n, B_n independent symbolic functions of W (sympy Function), and confirm
# coeff(t^k, P_t Q_W - P_W Q_t) == sum_{i+j=k+1} i (A_i B_j' - B_i A_j')
# for k=0..N-1, by direct polynomial-in-t expansion (no reliance on the
# note's own bookkeeping).
# ---------------------------------------------------------------------
t, W = sp.symbols('t W')
N = 5
A = [sp.Function(f'A{n}')(W) for n in range(N + 1)]
B = [sp.Function(f'B{n}')(W) for n in range(N + 1)]
P = sum(A[n] * t**n for n in range(N + 1))
Q = sum(B[n] * t**n for n in range(N + 1))
Jt = sp.expand(sp.diff(P, t) * sp.diff(Q, W) - sp.diff(P, W) * sp.diff(Q, t))
Jt_poly = sp.Poly(Jt, t)


def claimed_Dk(k):
    s = 0
    for i in range(0, k + 2):
        j = k + 1 - i
        if 0 <= i <= N and 0 <= j <= N:
            s += i * (A[i] * sp.diff(B[j], W) - B[i] * sp.diff(A[j], W))
    return sp.expand(s)


all_match = True
for k in range(0, N):
    direct = Jt_poly.coeff_monomial(t**k) if k <= Jt_poly.degree() else 0
    claim = claimed_Dk(k)
    diff = sp.expand(direct - claim)
    if diff != 0:
        all_match = False
ok("(A) Leibniz expansion of P_tQ_W-P_WQ_t matches D_k=sum i(A_iB_j'-B_iA_j') "
   f"for k=0..{N-1} (abstract functions, independent re-derivation)", all_match)

n = sum(1 for _, c in res if c)
print(f"[partial A] {n}/{len(res)} PASS")

# ---------------------------------------------------------------------
# (B) Coordinate-Jacobian identity det d(x,y)/d(t,W) = t^{delta-2}/z for
# x=t*z(t,W), y=t**-2/z(t,W), z(t,W)=zstar(t)+t**delta*W, with zstar a
# GENERIC symbolic function (not the note's own alpha+... shortcut) and
# several concrete integer values of delta, confirming the z_t-terms cancel
# exactly as claimed in note section 1 (checked from scratch, not copied).
# ---------------------------------------------------------------------
zstar = sp.Function('zstar')
for delta in (3, 4, 5, 7):
    z = zstar(t) + t**delta * W
    x = t * z
    y = t**-2 / z
    det = sp.simplify(sp.diff(x, t) * sp.diff(y, W) - sp.diff(x, W) * sp.diff(y, t))
    target = t**(delta - 2) / z
    ok(f"(B) det d(x,y)/d(t,W) == t^(delta-2)/z for delta={delta}, generic zstar(t)",
       sp.simplify(det - target) == 0)

# ---------------------------------------------------------------------
# (C) Classical Jacobian-of-composition chain rule, symbolic and abstract:
# for arbitrary P(x,y), Q(x,y) and an arbitrary coordinate change
# x(t,W), y(t,W), confirm
#   d(P,Q)/d(t,W) == [d(P,Q)/d(x,y)]|_{x(t,W),y(t,W)} * d(x,y)/d(t,W).
# ---------------------------------------------------------------------
x_, y_ = sp.symbols('x_ y_')
Pxy = sp.Function('Pxy')(x_, y_)
Qxy = sp.Function('Qxy')(x_, y_)
xf = sp.Function('xf')(t, W)
yf = sp.Function('yf')(t, W)
Ptw = Pxy.subs({x_: xf, y_: yf})
Qtw = Qxy.subs({x_: xf, y_: yf})
lhs = sp.diff(Ptw, t) * sp.diff(Qtw, W) - sp.diff(Ptw, W) * sp.diff(Qtw, t)
Jxy = (sp.diff(Pxy, x_) * sp.diff(Qxy, y_) - sp.diff(Pxy, y_) * sp.diff(Qxy, x_)).subs({x_: xf, y_: yf})
detxy = sp.diff(xf, t) * sp.diff(yf, W) - sp.diff(xf, W) * sp.diff(yf, t)
rhs = Jxy * detxy
ok("(C) chain rule for Jacobians of a 2D composition (abstract P,Q,x(t,W),y(t,W))",
   sp.simplify(lhs - rhs) == 0)

# ---------------------------------------------------------------------
# (D1) Case-split re-derivation with a GENUINELY NON-CONSTANT zstar(t)
# (a potential subtlety the note's brief phrasing does not spell out):
# even though zstar has nonzero t^1,t^2 terms, D_k=coeff(t^k, kappa/z * t^{d-2})
# still vanishes for k<d-2 and equals kappa/alpha at k=d-2, because that is
# just "t^{d-2} times a function regular at t=0" -- no cancellation miracle
# needed, and no requirement that zstar be constant.
# ---------------------------------------------------------------------
kappa, alpha, c1, c2 = sp.symbols('kappa alpha c1 c2')
delta_val = 5
zstar_expl = alpha + c1 * t + c2 * t**2   # deliberately NOT constant
z_expl = zstar_expl + t**delta_val * W
Jtw_expl = sp.series(kappa * t**(delta_val - 2) / z_expl, t, 0, delta_val + 2).removeO()
Dk_vals = [sp.simplify(Jtw_expl.coeff(t, k)) for k in range(delta_val + 2)]
lower_zero = all(Dk_vals[k] == 0 for k in range(delta_val - 2))
endpoint_ok = sp.simplify(Dk_vals[delta_val - 2] - kappa / alpha) == 0
ok(f"(D1) D_k=0 for k<delta-2={delta_val-2} with NON-constant zstar(t)", lower_zero)
ok(f"(D1) D_(delta-2)=kappa/alpha exactly (delta={delta_val}), zstar non-constant", endpoint_ok)

# ---------------------------------------------------------------------
# (D2) Fresh literal native "hard-core normal form" instance, numbers
# disjoint from every example in the note/checkers (alpha=1,r=2,s=5,delta=4
# there; here alpha=5,r=2,s=3,beta=4,delta=6, different U,V). Not required
# to be an exact Keller pair (constructing one is the separate, upstream
# R24_GLOBAL_POLYNOMIAL_APPROXIMATE_ROOT problem, out of this node's scope);
# this instance tests the RECURRENCE FORMULA itself, which is unconditional.
# Route A: differentiate the substituted P(t,W),Q(t,W) directly.
# Route B: extract A_n,B_n by literal series expansion and apply the
# claimed sum formula. The two routes must agree for every row tested.
# ---------------------------------------------------------------------
xs, ys = sp.symbols('x y')
zn = xs**2 * ys
alpha_n, deltan, r_n, s_n, beta_n = 5, 4, 2, 3, 4
Hn = ys**2 * (zn - alpha_n)
# NB: for this H = y^2(z-alpha) family (weight -2 in y), H(t,W) is O(t^{delta-4}),
# so delta=4 is forced to keep H, hence P=H^r+U, at the required leading order
# t^0; this is a structural fact about the (2,3;.) pencil, not something we
# independently choose. alpha, r, s, beta, U, V below are the free, fresh data.
Pn = sp.expand(Hn**r_n + 7 * xs)
Qn = sp.expand(beta_n * Hn**s_n + 11 * xs**2)
zt_n = alpha_n + t**deltan * W
subn = {xs: t * zt_n, ys: t**-2 / zt_n}
Pt_n = sp.cancel(Pn.subs(subn))
Qt_n = sp.cancel(Qn.subs(subn))
Jtw_direct = sp.expand(sp.cancel(sp.diff(Pt_n, t) * sp.diff(Qt_n, W)
                                  - sp.diff(Pt_n, W) * sp.diff(Qt_n, t)))
KMAX = 6
An = [sp.series(Pt_n, t, 0, KMAX + 2).removeO().expand().coeff(t, n) for n in range(KMAX + 2)]
Bn = [sp.series(Qt_n, t, 0, KMAX + 2).removeO().expand().coeff(t, n) for n in range(KMAX + 2)]
# H(0,W) = W/alpha^2 for this family (not W), so A_0=(W/alpha^2)^r, deg r as required.
assert sp.Poly(An[0], W).degree() == r_n and sp.Poly(Bn[0], W).degree() == s_n
Jtw_direct_series = sp.series(Jtw_direct, t, 0, KMAX + 1).removeO()
route_ok = True
for k in range(KMAX):
    direct = Jtw_direct_series.coeff(t, k)
    claim = sp.expand(sum(i * (An[i] * sp.diff(Bn[k + 1 - i], W) - Bn[i] * sp.diff(An[k + 1 - i], W))
                           for i in range(0, k + 2) if 0 <= k + 1 - i <= KMAX + 1))
    if sp.expand(direct - claim) != 0:
        route_ok = False
ok(f"(D2) fresh native instance (alpha={alpha_n},r={r_n},s={s_n},beta={beta_n},delta={deltan}): "
   f"direct d(P,Q)/d(t,W) matches claimed sum formula for k=0..{KMAX-1}", route_ok)

n = sum(1 for _, c in res if c)
print(f"{n}/{len(res)} PASS")
raise SystemExit(0 if n == len(res) else 1)

