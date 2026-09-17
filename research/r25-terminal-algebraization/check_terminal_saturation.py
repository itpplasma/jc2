#!/usr/bin/env python3
"""Exact finite regressions for R25 terminal transverse saturation.

Finite checks only. The adjacent note contains the all-index proofs.
"""
from __future__ import annotations
import json
import sympy as sp

W, rho, t = sp.symbols("W rho t")
checks = []


def check(name, cond):
    ok = bool(cond)
    checks.append((name, ok))
    if not ok:
        raise AssertionError(name)


# A nodal, birational terminal curve of coprime degrees (2,3).
A = W**2 - 1
B = W**3 - W
check("terminal-deg-A", sp.degree(A, W) == 2)
check("terminal-deg-B", sp.degree(B, W) == 3)
check("terminal-collision-A", A.subs(W, 1) == A.subs(W, -1))
check("terminal-collision-B", B.subs(W, 1) == B.subs(W, -1))
check("terminal-immersion-gcd", sp.gcd(sp.diff(A, W), sp.diff(B, W)) == 1)
# B/A=W in the fraction field: exact cross-multiplied field generator identity.
check("terminal-birational-generator", sp.expand(B - W*A) == 0)

# Exact all-order symplectic formal thickening in rho.
S = sp.sqrt(1 + 3*rho)
P = A + sp.Rational(2, 3)*(1-S)
Q = B + (1-S)*W
J = sp.simplify(sp.diff(P, rho)*sp.diff(Q, W) - sp.diff(P, W)*sp.diff(Q, rho))
check("rho-jacobian-exact", J == 1)

# Its rho coefficients have uniformly tiny W-degree.
N = 12
Ps = sp.series(P, rho, 0, N+1).removeO().expand()
Qs = sp.series(Q, rho, 0, N+1).removeO().expand()
Js = sp.Poly(sp.expand(
    sp.diff(Ps, rho)*sp.diff(Qs, W) - sp.diff(Ps, W)*sp.diff(Qs, rho) - 1
), rho)
for n in range(N):
    check(f"rho-row-{n}", Js.coeff_monomial(rho**n) == 0)
for n in range(1, N+1):
    an = Ps.coeff(rho, n)
    bn = Qs.coeff(rho, n)
    check(f"rho-P-degree-{n}", sp.degree(an, W) <= 0)
    check(f"rho-Q-degree-{n}", sp.degree(bn, W) <= 1)

# Compose with the exact terminal source Jacobian. For the concrete
# delta=4, kappa=1, z=1+t^4 W control,
# rho_t=t^2/(1+t^4 W). Verify a long exact jet.
delta = 4
m = delta-2
TORDER = 24
rho_t_series = 0
for h in range(20):
    power = m+1+delta*h
    if power <= TORDER+3:
        rho_t_series += (-W)**h * t**power/sp.Integer(power)

sqrt_rho = sp.series(sp.sqrt(1+3*rho), rho, 0, 12).removeO()
St = sp.series(sqrt_rho.subs(rho, rho_t_series), t, 0, TORDER+1).removeO().expand()
Pt = (A + sp.Rational(2, 3)*(1-St)).expand()
Qt = (B + (1-St)*W).expand()
Jt = sp.expand(sp.diff(Pt, t)*sp.diff(Qt, W) - sp.diff(Pt, W)*sp.diff(Qt, t))
rhs = sp.series(t**m/(1+t**delta*W), t, 0, TORDER).removeO().expand()
jet = sp.Poly(sp.series(Jt-rhs, t, 0, TORDER).removeO().expand(), t)
for n in range(TORDER):
    check(f"terminal-exact-rhs-row-{n}", jet.coeff_monomial(t**n) == 0)

# Bounded Bezout saturation: exact matrix-rank samples.
def coeff_vector(expr, maxdeg):
    p = sp.Poly(sp.expand(expr), W)
    return sp.Matrix([p.coeff_monomial(W**i) for i in range(maxdeg+1)])


def map_matrix(AA, BB, k):
    Ap, Bp = sp.diff(AA, W), sp.diff(BB, W)
    r, s = sp.degree(AA, W), sp.degree(BB, W)
    du, dv = r-2+k, s-2+k
    outdeg = r+s-3+k
    cols = []
    for i in range(du+1):
        cols.append(coeff_vector(W**i*Bp, outdeg))
    for j in range(dv+1):
        cols.append(coeff_vector(-Ap*W**j, outdeg))
    return sp.Matrix.hstack(*cols), outdeg+1


samples = [
    (W**2+W, W**3+W+1),
    (W**2-1, W**5+W**2+W),
    (W**3+W, W**4+W**2+1),
    (W**3+W**2+W, W**5+W**2+2*W),
    (W**4+W, W**7+W**2+W+1),
]
for si, (AA, BB) in enumerate(samples):
    check(f"sample-gcd-{si}", sp.gcd(sp.diff(AA, W), sp.diff(BB, W)) == 1)
    for k in range(5):
        M, target_dim = map_matrix(AA, BB, k)
        check(f"bezout-rank-{si}-{k}", M.rank() == target_dim)

result = {
    "status": "PASS",
    "assertions": len(checks),
    "passed": sum(ok for _, ok in checks),
    "terminal_verdict": "OPEN",
    "scope": (
        "Finite exact symbolic regressions only; universal recurrence, "
        "formal-composition, and bounded-saturation statements are AUTHOR-PROOF "
        "in the adjacent note."
    ),
}
print(json.dumps(result, indent=2, sort_keys=True))
