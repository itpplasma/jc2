#!/usr/bin/env python3
"""Independent Sonnet review of R30_POLAR_BRANCH_EULER_IDENTITY.

Independent method: closed-form exact branch parametrizations built by
construction (so no Puiseux/Hensel truncation is involved at all), plus a
handful of genuinely random polynomials solved by an independently coded
order-by-order Newton coefficient recursion. This is a different code path
from research/r30-general-polar-rules/check_general_polar_rules.py, which
only replays the two fourfold witnesses via resultant valuations and checks
the abstract Euler-resonance coefficient on a made-up formal series.

Here we verify the literal substitution identity

    G(s(tau), v(tau)) == M*phi(tau) - (tau/n)*phi'(tau),   phi=Psi(s(tau),v(tau))

directly by substitution (not assumed), for exact ramification n=1,2,3,4 on
random coefficients, and confirm the first-band local-intersection rules

    B(0)!=0            , h>=2  => I(F,G) = h-1
    B(0)=0, B'(0)!=0   , h>=3  => I(F,G) = h

by an elementary alternative to resultant elimination: since one curve is
regular (nonzero gradient) at the origin, its local intersection number with
the other curve equals the order of vanishing of the other curve restricted
to that curve's own smooth branch parametrization (order-of-restriction
method), computed by an independently written Newton solver.
Deterministic, no network. No sorry/JC2 claim.
"""
from __future__ import annotations
import random
import sympy as S

s, v, tau = S.symbols('s v tau')
random.seed(20260919)

# ---------------------------------------------------------------------
# Part A: exact closed-form branches for ramification n = 1,2,3,4.
# Construct F = v^n - c*s exactly (so v(tau)=tau, s(tau)=tau^n/c is exact,
# no truncation), then Psi with Psi_v = F by direct integration, i.e.
# Psi = v^(n+1)/(n+1) - c*s*v + h(s) for an arbitrary h(s).
# ---------------------------------------------------------------------
n_checks = 0
for n in (1, 2, 3, 4):
    for _ in range(4):
        c = S.Rational(random.randint(1, 9), random.randint(1, 3))
        M = random.randint(2, 7)
        h_coeffs = [S.Rational(random.randint(-4, 4)) for _ in range(4)]
        hs = sum(a * s**k for k, a in enumerate(h_coeffs))
        Psi = v**(n + 1) / (n + 1) - c * s * v + hs
        F = S.diff(Psi, v)
        assert S.expand(F - (v**n - c * s)) == 0
        s_of_tau = tau**n / c
        v_of_tau = tau
        Psi_s = S.diff(Psi, s)
        G = S.expand(M * Psi - s * Psi_s)
        lhs = S.expand(G.subs({s: s_of_tau, v: v_of_tau}))
        phi = S.expand(Psi.subs({s: s_of_tau, v: v_of_tau}))
        rhs = S.expand(M * phi - (tau / n) * S.diff(phi, tau))
        assert S.expand(lhs - rhs) == 0, (n, c, M, h_coeffs)
        # Euler-resonant coefficient at k = M*n must vanish identically.
        phi_poly = S.Poly(phi, tau)
        resonant = phi_poly.coeff_monomial(tau**(M * n)) if phi_poly.degree() >= M * n else 0
        rhs_poly = S.Poly(S.expand(rhs), tau)
        coeff_at_Mn = rhs_poly.coeff_monomial(tau**(M * n)) if rhs_poly.degree() >= M * n else 0
        assert coeff_at_Mn == 0
        n_checks += 1
print('Part A (exact ramified branches, closed form): identity confirmed on',
      n_checks, 'instances, n in {1,2,3,4}')

# ---------------------------------------------------------------------
# Part B: fully random Psi(s,v), no imposed structure, unramified branch
# (n=1) obtained by an independently coded Newton coefficient recursion,
# truncated to a working order well beyond M*n.
# ---------------------------------------------------------------------
def newton_branch_v_of_s(F_expr, v0, order):
    """Solve F(s,v(s))=0 for v(s)=v0+v1 s+... via own coefficient recursion.
    Requires F_v(0,v0) != 0 (unramified, n=1)."""
    dFdv0 = S.diff(F_expr, v).subs({s: 0, v: v0})
    if dFdv0 == 0:
        return None
    vser = S.sympify(v0)
    for k in range(1, order + 1):
        cur = S.expand(F_expr.subs(v, vser))
        cur_ser = S.series(cur, s, 0, k + 1).removeO()
        ck = S.Poly(S.expand(cur_ser), s).coeff_monomial(s**k) if S.expand(cur_ser) != 0 else 0
        vk = -ck / dFdv0
        vser = S.expand(vser + vk * s**k)
    return vser

random_checks = 0
attempts = 0
while random_checks < 6 and attempts < 60:
    attempts += 1
    degv = random.randint(2, 4)
    A = sum(S.Rational(random.randint(-3, 3)) * v**k for k in range(degv + 1))
    Bp = sum(S.Rational(random.randint(-3, 3)) * v**k for k in range(3))
    Cp = sum(S.Rational(random.randint(-3, 3)) * v**k for k in range(2))
    Psi = A + s * Bp + s**2 * Cp
    F = S.diff(Psi, v)
    F0 = S.Poly(F.subs(s, 0), v)
    roots = S.solve(F0, v)
    roots = [r for r in roots if r.is_rational]
    if not roots:
        continue
    v0 = roots[0]
    order = 8
    vser = newton_branch_v_of_s(F, v0, order)
    if vser is None:
        continue
    M = random.randint(2, 5)
    Psi_s = S.diff(Psi, s)
    G = S.expand(M * Psi - s * Psi_s)
    phi = S.series(Psi.subs(v, vser), s, 0, order + 1).removeO()
    lhs = S.series(G.subs(v, vser), s, 0, order + 1).removeO()
    # tau = s, n = 1 here
    rhs = S.expand(M * phi - s * S.diff(phi, s))
    diff_ser = S.series(S.expand(lhs - rhs), s, 0, order - 1)
    assert diff_ser.removeO() == 0, (A, Bp, Cp, M, v0)
    random_checks += 1
print('Part B (random Psi, Newton-solved unramified branch): confirmed on',
      random_checks, 'random instances out of', attempts, 'attempts')
assert random_checks >= 5

# ---------------------------------------------------------------------
# Part C: first-band rules via order-of-restriction on the OTHER curve's
# smooth branch (elementary alternative to resultant elimination).
# ---------------------------------------------------------------------
def order_of(expr_in_v):
    e = S.expand(expr_in_v)
    if e == 0:
        return None
    p = S.Poly(e, v)
    return min(m[0] for m, c in p.terms() if c != 0)

def newton_s_of_v(H_expr, order):
    """Solve H(s,v)=0 for s(v)=s1*v+s2*v^2+... (s(0)=0) via own recursion.
    Requires H_s(0,0) != 0."""
    dHds0 = S.diff(H_expr, s).subs({s: 0, v: 0})
    assert dHds0 != 0
    sser = S.Integer(0)
    for k in range(1, order + 1):
        cur = S.expand(H_expr.subs(s, sser))
        cur_ser = S.series(cur, v, 0, k + 1).removeO()
        ck = S.Poly(S.expand(cur_ser), v).coeff_monomial(v**k) if S.expand(cur_ser) != 0 else 0
        sk = -ck / dHds0
        sser = S.expand(sser + sk * v**k)
    return sser

rule_checks = 0
for M in (2, 3, 4, 5, 6):
    for h in (2, 3, 4, 5):
        alpha = S.Rational(random.randint(1, 4))
        A = alpha * v**h + S.Rational(random.randint(-3, 3)) * v**(h + 1)
        # Rule 1: B(0) != 0, any h >= 2. Parametrize the SMOOTH curve G=0
        # as s=s(v) (valid since G_s(0,0)=(M-1)B(0)!=0) and take ord_v(F).
        B1 = S.Rational(random.randint(1, 4)) + v + 2 * v**2
        C1 = S.Rational(2) + 3 * v + v**2
        Psi1 = A + s * B1 + s**2 * C1
        F1 = S.diff(Psi1, v)
        G1 = S.expand(M * Psi1 - s * S.diff(Psi1, s))
        s_of_v = newton_s_of_v(G1, order=h + 6)
        F1_restricted = S.series(F1.subs(s, s_of_v), v, 0, h + 4).removeO()
        assert order_of(F1_restricted) == h - 1, ('rule1', M, h)
        rule_checks += 1

        if h >= 3:
            # Rule 2: B(0)=0, B'(0)!=0. Parametrize the SMOOTH curve F=0 as
            # s=s(v) (valid since F_s(0,0)=B'(0)!=0) and take ord_v(G).
            B2 = v + 2 * v**2
            C2 = S.Rational(2) + 3 * v + v**2
            Psi2 = A + s * B2 + s**2 * C2
            F2 = S.diff(Psi2, v)
            G2 = S.expand(M * Psi2 - s * S.diff(Psi2, s))
            s_of_v2 = newton_s_of_v(F2, order=h + 6)
            G2_restricted = S.series(G2.subs(s, s_of_v2), v, 0, h + 4).removeO()
            assert order_of(G2_restricted) == h, ('rule2', M, h)
            rule_checks += 1
print('Part C (order-of-restriction, own Newton solver): first-band rules confirmed on',
      rule_checks, 'instances')

print('ALL PASS: review_20260919_sonnet_polar-branch-euler-identity')
