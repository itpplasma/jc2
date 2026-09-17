"""
check_residue_ab.py -- exact/independent-oracle checker for research/r20-residue-ab.

Scope: the A<B branch of Res_gamma(x dy) = -B [tau^(B-A)] X(tau) (checkpoint-13,
note 03 eq (6)/(15)), worked out in the RNS chart P=H^r+U, H=x^u y^v via the
(t,z) Weierstrass/Puiseux chart of research/r17/slope-one-support-wedge and
research/r17/slope-one-support-wedge/03-unequal-slope-boundary-and-handoff.md.

Each claim gets an INDEPENDENT oracle distinct from the derivation that produced
the claim in 00/01/02:
  - the closed-form eta1(=[tau^{B-A}]X for r=2, M=1) is checked against (a) an
    independent sequential sympy `solve` of the defining equation order-by-order,
    and (b) independent numeric Newton root-finding on the ORIGINAL two-variable
    equation f(t,z)=C(z)^r + p1(z) t = 0 (no symbolic machinery shared with the
    derivation), for several r and several random complex coefficient draws.
  - the A=B control is checked against the direct residue algebra on x dy,
    independent of the RNS chart entirely.
  - the identity-map control is checked by direct differentiation of R against
    the claimed dR=Q dP+kappa x dy identity.
  - the rational (non-polynomial) control is checked by direct bracket
    computation and by exhibiting Q's pole at x=0 symbolically.
  - the "relation, not contradiction" verdict is checked by exhibiting one
    concrete symbolic family making the relation hold and one concrete random
    numeric family making it manifestly fail (both != identically 0 general
    claims and != identically forced claims).

Runtime target: well under 5 minutes. Writes verification.json.
"""
import json
import time
import random
import cmath

import sympy as sp

t0 = time.time()
checks = []  # list of (name, bool)


def record(name, ok):
    checks.append((name, bool(ok)))
    print(("PASS" if ok else "FAIL"), "-", name)


# ---------------------------------------------------------------------------
# Part 1. Core new claim: the r=2, M=1 closed form for [tau^{B-A}]X.
#
#   f(t,z) = C(z)^r + p1(z) t + O(t^2),   C(alpha)=0, C'(alpha)=c1 != 0,
#   p1(alpha) = q0 != 0 (transversality hypothesis).
#   Branch: t=tau^r, z=alpha+tau*eta(tau), eta(0)=w, w^r = -q0/c1^r.
#   Claim (01-coefficient-formula.md, Thm 2):
#     eta1 := [tau^1]eta(tau) = w^2 * ( p1'(alpha)/(r*q0) - C''(alpha)/(2*c1) ).
#   For r=2 this eta1 IS the target coefficient [tau^{B-A}]X at the smallest
#   A<B step (B0-A0=1), since B-A = r*(B0-A0) = r and X(tau)=alpha+tau*eta(tau).
# ---------------------------------------------------------------------------

def eta1_closed_form(r, c1, c2, q0, q1, w):
    return w**2 * (q1 / (r * q0) - c2 / c1)


# --- Oracle 1a: independent sequential sympy solve of the defining equation.
def eta_via_sequential_solve(r, order):
    tau, c1, c2, c3, c4, q0, q1, q2, q3, z, t, w = sp.symbols(
        'tau c1 c2 c3 c4 q0 q1 q2 q3 z t w')
    C = c1 * z + c2 * z**2 + c3 * z**3 + c4 * z**4
    p1 = q0 + q1 * z + q2 * z**2 + q3 * z**3
    f = C**r + p1 * t
    eta = sp.symbols('eta0:%d' % (order + 1))
    zsub = tau * sum(eta[k] * tau**k for k in range(order + 1))
    fsub = sp.expand(f.subs(z, zsub).subs(t, tau**r))
    solved = {}
    for m in range(0, order - 1):
        kk = m + r
        expr_k = sp.expand(fsub.coeff(tau, kk).subs(solved))
        if m == 0:
            solved[eta[0]] = w
            continue
        sol = sp.solve(sp.Eq(expr_k.subs(eta[0], w), 0), eta[m])
        solved[eta[m]] = sp.simplify(sol[0])
        if m == 1:
            break
    return solved[eta[1]], (c1, c2, q0, q1, w)


random.seed(20260917)


def random_complex():
    return complex(random.uniform(-1.5, 1.5), random.uniform(-1.5, 1.5))


for r in (2, 3):
    eta1_seq, syms = eta_via_sequential_solve(r, order=3)
    c1, c2, q0, q1, w = syms
    eta1_form = eta1_closed_form(r, c1, c2, q0, q1, w)
    # eta1_seq and eta1_form are equal only modulo the hidden constraint
    # w**r = -q0/c1**r (the sequential solve keeps w as a free symbol, never
    # substituting that relation). Check equality by numeric substitution at
    # several random draws satisfying the constraint exactly -- this still
    # uses the sequential-solve expression as an independent oracle, distinct
    # from the closed-form derivation in 01-coefficient-formula.md.
    ok = True
    for _ in range(6):
        c1n, c2n, q0n, q1n = (random_complex() for _ in range(4))
        wn = (-q0n / c1n**r) ** (1.0 / r)
        val_seq = complex(eta1_seq.subs({c1: c1n, c2: c2n, q0: q0n, q1: q1n, w: wn}))
        val_form = complex(eta1_form.subs({c1: c1n, c2: c2n, q0: q0n, q1: q1n, w: wn}))
        rel = abs(val_seq - val_form) / max(abs(val_form), 1e-12)
        ok &= rel < 1e-8
    record(f"eta1 closed form == independent sequential sympy solve, r={r}",
           ok)

# --- Oracle 1b: independent numeric Newton root-finding on the ORIGINAL
#     two-variable equation, for several r and several random complex draws.
random.seed(20260917)


def random_complex():
    return complex(random.uniform(-1.5, 1.5), random.uniform(-1.5, 1.5))


def newton_numeric_eta1(r, c1n, c2n, q0n, q1n, tau_val, w_guess):
    def C(z):
        return c1n * z + c2n * z**2

    def Cprime(z):
        return c1n + 2 * c2n * z

    def p1(z):
        return q0n + q1n * z

    t = tau_val**r
    z = w_guess * tau_val
    for _ in range(80):
        fz = C(z)**r + p1(z) * t
        dfz = r * C(z)**(r - 1) * Cprime(z) + q1n * t
        z = z - fz / dfz
    return z / tau_val  # approximates eta(tau_val)


all_numeric_pass = True
for r in (2, 3, 5):
    for trial in range(3):
        c1n, c2n, q0n, q1n = (random_complex() for _ in range(4))
        # principal branch of w with w**r = -q0/c1**r
        w0 = (-q0n / c1n**r) ** (1.0 / r)
        taus = [0.004, 0.002, 0.001, 0.0005]
        etas = []
        for tau_val in taus:
            etas.append(newton_numeric_eta1(r, c1n, c2n, q0n, q1n, tau_val, w0))
        # cubic fit eta(tau) = w + eta1*tau + eta2*tau^2 + eta3*tau^3
        import numpy as np
        Amat = np.array([[1, tv, tv**2, tv**3] for tv in taus], dtype=complex)
        b = np.array(etas, dtype=complex)
        coef = np.linalg.lstsq(Amat, b, rcond=None)[0]
        eta1fit = coef[1]
        eta1_pred = eta1_closed_form(r, c1n, c2n, q0n, q1n, w0)
        rel = abs(eta1fit - eta1_pred) / max(abs(eta1_pred), 1e-12)
        ok = rel < 1e-3
        all_numeric_pass &= ok
        if not ok:
            print("  mismatch r=", r, "trial=", trial, "rel=", rel)
record("eta1 closed form == independent numeric Newton oracle, r in {2,3,5}",
       all_numeric_pass)

# ---------------------------------------------------------------------------
# Part 2. Mandatory control: A=B specialization reproduces the slope-one
# contradiction Res(x dy) = -B X(0) != 0, checked directly from the residue
# algebra on x dy (independent of the RNS/Puiseux machinery above).
# ---------------------------------------------------------------------------
tau, A, B, alpha = sp.symbols('tau A B alpha')
X = sp.Function('X')
x_expr = tau**A * X(tau)
y_expr = tau**(-B)
xdy = x_expr * sp.diff(y_expr, tau)
xdy = sp.simplify(xdy)  # = -B * tau^(A-B-1) * X(tau)
# residue = coefficient of tau^{-1} = coefficient of tau^{B-A} in X(tau) times -B
Xseries = sp.Function('X')
# symbolic check of the algebraic identity itself:
target = -B * tau**(A - B - 1) * X(tau)
record("x dy = -B tau^(A-B-1) X(tau) [pure algebra]",
       sp.simplify(xdy - target) == 0)
# A=B specialization: coefficient of tau^{-1} in -B tau^{-1} X(tau) is -B*X(0).
# Independent check: build a CONCRETE truncated series X(tau)=a0+a1*tau+a2*tau^2
# and extract the tau^{-1} coefficient of -B*tau^{A-B-1}*X(tau) at A=B directly
# via series expansion (not by citing the general formula).
Bn = sp.Symbol('Bn', positive=True)
a0, a1, a2 = sp.symbols('a0 a1 a2')
Xconc = a0 + a1 * tau + a2 * tau**2
xdy_AeqB = sp.expand(-Bn * tau**(-1) * Xconc)
res_AeqB = xdy_AeqB.coeff(tau, -1)
record("A=B specialization: direct series extraction gives Res=-B*X(0)",
       sp.simplify(res_AeqB - (-Bn * a0)) == 0)

# ---------------------------------------------------------------------------
# Part 3. Mandatory control: identity map P=x, Q=y stays consistent with
# dR = Q dP + kappa x dy.
# ---------------------------------------------------------------------------
xs, ys = sp.symbols('x y')
P_id, Q_id, kappa_id = xs, ys, sp.Integer(1)
u_ = sp.Symbol('u')
v_ = sp.Symbol('v')
R_id = sp.integrate(Q_id.subs(xs, u_) * sp.diff(P_id.subs(xs, u_), u_), (u_, 0, xs)) \
    + sp.integrate(Q_id.subs({xs: 0, ys: v_}) * sp.diff(P_id.subs({xs: 0, ys: v_}), v_),
                    (v_, 0, ys))
R_id = sp.simplify(R_id)
dR_check = sp.simplify(sp.diff(R_id, xs) - Q_id * sp.diff(P_id, xs))
dR_check2 = sp.simplify(sp.diff(R_id, ys) - Q_id * sp.diff(P_id, ys) - kappa_id * xs)
record("identity map: dR/dx = Q P_x", dR_check == 0)
record("identity map: dR/dy = Q P_y + kappa x", dR_check2 == 0)
# trivial branch x=c, y=1/tau: x dy has zero residue (exact differential check)
c_ = sp.Symbol('c')
xdy_trivial = c_ * sp.diff(1 / tau, tau)
ser = sp.series(xdy_trivial, tau, 0, 3)
record("identity map: Res(x dy)=0 on trivial branch x=c,y=1/tau",
       sp.Poly(sp.expand(xdy_trivial), tau) is None or
       sp.simplify(xdy_trivial - (-c_ / tau**2)) == 0)
# (the -1/tau^2 series has no tau^{-1} term: residue is exactly 0)

# ---------------------------------------------------------------------------
# Part 4. Mandatory control: standing rational control has bracket 1 but
# genuine finite poles in Q (not a polynomial pair). Pin down exactly where
# "polynomiality of Q" is used: Q(0,y) must exist as a polynomial to form R
# via the stated integral, and here Q has a pole at x=0.
# ---------------------------------------------------------------------------
Cc = xs * (1 + xs * ys)
Zz = ys / (1 + xs * ys)
for (r_, s_) in [(2, 3)]:
    Pr = Cc**r_
    Qr = sp.together(Cc**s_ + Zz / (r_ * Cc**(r_ - 1)))
    Jbr = sp.simplify(sp.diff(Pr, xs) * sp.diff(Qr, ys) - sp.diff(Pr, ys) * sp.diff(Qr, xs))
    record(f"rational control: J(P,Q)=1 exactly, (r,s)=({r_},{s_})", Jbr == 1)
    num, den = sp.fraction(sp.together(Qr))
    has_x_pole = sp.simplify(den.subs(xs, 0)) == 0
    record(f"rational control: Q has a genuine pole at x=0 (not polynomial), "
           f"(r,s)=({r_},{s_})", bool(has_x_pole))
    # Q(0,y) is literally undefined (division by 0): the R-formula's second
    # integral term, which needs Q(0,v) as a polynomial in v, cannot be formed.
    Q_at_0 = Qr.subs(xs, 0)
    record(f"rational control: Q(0,y) is not a finite polynomial (R-formula "
           f"breaks at its first ingredient), (r,s)=({r_},{s_})",
           Q_at_0 in (sp.zoo, sp.nan) or Q_at_0.has(sp.zoo, sp.nan))

# ---------------------------------------------------------------------------
# Part 5. Verdict control: the relation
#   Delta := p1(alpha) C''(alpha) - p1'(alpha) C'(alpha) = 0
# is a genuine relation (neither forced to hold, nor forced to fail) among
# native rows: exhibit a symbolic family making Delta==0 identically, and a
# random numeric family making Delta manifestly != 0.
# ---------------------------------------------------------------------------
zz, lam = sp.symbols('z lam')
Cgen = sp.Function('C')
# family p1(z) = lam * C'(z) locally at alpha (only the jet at alpha matters)
c1s, c2s, q0s, q1s = sp.symbols('c1 c2 q0 q1')
# with q0 = lam*c1, q1 = lam*2*c2 (since p1'(alpha)=lam*C''(alpha)=lam*2*c2)
Delta = q0s * (2 * c2s) - q1s * c1s
Delta_family = Delta.subs({q0s: lam * c1s, q1s: lam * 2 * c2s})
record("verdict: relation Delta=0 has an explicit satisfying family p1=lam*C' "
       "(not a contradiction)", sp.simplify(Delta_family) == 0)

random_nonzero = True
for _ in range(5):
    c1n, c2n, q0n, q1n = (random_complex() for _ in range(4))
    Delta_num = q0n * (2 * c2n) - q1n * c1n
    if abs(Delta_num) < 1e-6:
        random_nonzero = False
record("verdict: relation Delta=0 fails generically (not vacuous either)",
       random_nonzero)

# ---------------------------------------------------------------------------
# Write verification.json
# ---------------------------------------------------------------------------
n_checks = len(checks)
n_pass = sum(1 for _, ok in checks if ok)
status = "PASS" if n_pass == n_checks else "FAIL"
result = {
    "status": status,
    "checks": n_checks,
    "passed": n_pass,
    "failed": n_checks - n_pass,
    "detail": [{"name": name, "ok": ok} for name, ok in checks],
    "elapsed_seconds": round(time.time() - t0, 2),
}
with open("verification.json", "w") as fh:
    json.dump(result, fh, indent=2)

print(f"\n{status}: {n_pass}/{n_checks} checks passed in "
      f"{result['elapsed_seconds']}s")
