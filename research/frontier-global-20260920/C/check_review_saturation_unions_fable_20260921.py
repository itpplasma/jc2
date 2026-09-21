#!/usr/bin/env python3
"""Reviewer replay for one-fibre-source-saturation-unions-20260921.md.

Exact controls only (SymPy over Q). Nothing here certifies the actual-source,
boundary or topology hypotheses; it replays the candidate's explicit example
p=t^3,q=t, the (E)/(U1) identity, and reviewer countercontrols showing which
hypothesis each universal step needs.
"""
import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup

t, u = sp.symbols("t u")
checks = 0


def ok(cond, msg):
    global checks
    assert cond, msg
    checks += 1
    print("PASS", msg)


def reduced_denominator_mechanism(p, q, f, dpoly, apoly, bpoly):
    """Check d(p)*f = a(p)+b(p)*q, then evaluate at all roots of p-c."""
    lhs = sp.expand(dpoly.subs(u, p) * f - apoly.subs(u, p) - bpoly.subs(u, p) * q)
    ok(lhs == 0, f"identity d(p)f=a(p)+b(p)q for p={p}, q={q}, f={f}")
    for c in sp.Poly(dpoly, u).all_roots():
        ok(bpoly.subs(u, c) != 0, f"b(c)!=0 at denominator root c={c}")
        val = -apoly.subs(u, c) / bpoly.subs(u, c)
        rem = sp.rem(sp.expand(q - val), sp.expand(p - c), t)
        ok(rem == 0, f"q == {val} on the whole fibre p={c} (collapsed fibre)")


# 1. (S) fails for the cusp (t^2,t^3) and for (t^2,t^3+t): witness f=t.
reduced_denominator_mechanism(t**2, t**3, t, u, sp.Integer(0), sp.Integer(1))
reduced_denominator_mechanism(t**2, t**3 + t, t, u + 1, sp.Integer(0), sp.Integer(1))
# f=t is not in C[p]+C[p]q for (t^2,t^3+t): odd part of U(t^2)+V(t^2)(t^3+t)
# is V(t^2)(t^2+1)t, so t needs V(u)(u+1)=1, impossible for polynomial V.
V = sp.Function("V")
ok(sp.Poly(u + 1, u).degree() == 1, "(u+1) is not a unit: t not in R+Rq for (t^2,t^3+t)")

# 2. Candidate's example p=t^3, q=t: basis coordinates and gcd-one but collapsed.
p, q = t**3, t
coords = sp.Poly(q, t).all_coeffs()[::-1]  # q = a_0 + a_1 t + a_2 t^2 with a_i in C[p]
ok(coords == [0, 1], "p=t^3,q=t: a_0=0, a_1=1, a_2=0 (gcd of a_1,a_2 is a unit)")
ok(sp.Poly(p, t).all_roots() == [0, 0, 0] and q.subs(t, 0) == 0,
   "p=t^3,q=t: fibre p=0 is the single point t=0 with q=0 (collapsed fibre)")

# 3. (E) and (U1) as exact identities, k=2 components, |S|=3 points.
mu = sp.Symbol("mu")
k, npts = 2, 3
m = sp.symbols("m1:3")
b = [[sp.Symbol(f"b_{i}_{z}") for z in range(npts)] for i in range(k)]
Delta = sp.symbols("Delta0:3")
d = [mu - m[i] for i in range(k)]
bz = [sum(b[i][z] for i in range(k)) for z in range(npts)]
n = [mu - sum(b[i][z] * m[i] for i in range(k)) - Delta[z] for z in range(npts)]
euler = mu * (1 - k + sum(bz[z] - 1 for z in range(npts))) \
    + sum(d[i] * (1 - sum(b[i][z] for z in range(npts))) for i in range(k)) \
    + sum(n)
ok(sp.expand(euler - (mu - sum(m) - sum(Delta))) == 0,
   "(E): source Euler sum equals mu - sum m_i - sum Delta_z identically")
# (U1): point z=0 has one total branch, on component 1 (index 0).
sub = {b[0][0]: 1, b[1][0]: 0}
D0 = sp.solve(sp.Eq(1, (mu - sum(m) - sum(Delta)).subs(sub)), Delta[0])[0]
n0 = n[0].subs(sub).subs(Delta[0], D0)
ok(sp.expand(n0 - (1 + m[1] + Delta[1] + Delta[2])) == 0,
   "(U1): n_y = 1 + sum_{i!=j} m_i + sum_{z!=y} Delta_z")

# 4. Disjoint-but-not-orbitwise control (mu=4, two branches): chosen meridians
# (3 4) and (1 2) have fixed sets R_1={1,2}, R_2={3,4} with disjoint
# complements, yet adding one conjugate meridian (2 3) of branch 1 gives S_4.
s1, s2, s1c = Permutation([[2, 3]], size=4), Permutation([[0, 1]], size=4), Permutation([[1, 2]], size=4)
ok(not PermutationGroup([s1, s2]).is_transitive(),
   "control: the two chosen meridians alone are intransitive")
ok(PermutationGroup([s1, s2, s1c]).is_transitive() and PermutationGroup([s1, s2, s1c]).order() == 24,
   "control: with a conjugate meridian the local action is transitive (S_4) although complements are disjoint")

# 5. Completeness control for section 3: two cusps collapsed at different v.
eps = sp.Rational(1, 100)
r1 = sp.Poly((u**3 - t**2).subs(u, eps), t).all_roots()   # D_1: v^2=u^3, punctures v
r2 = sp.Poly((u**3 - (t - 1)**2).subs(u, eps), t).all_roots()  # D_2: (v-1)^2=u^3
ok(max(abs(x) for x in r1) < sp.Rational(1, 10) and min(abs(x - 1) for x in r2) < sp.Rational(1, 10),
   "control: over u=1/100 punctures of D_1 sit near v=0 and of D_2 near v=1, not one local ball")
inter = sp.solve([t**2 - u**3, (t - 1)**2 - u**3], [u, t], dict=True)
ok(all(sol[t] == sp.Rational(1, 2) and sp.simplify(sol[u]**3 - sp.Rational(1, 4)) == 0 for sol in inter),
   "control: D_1 and D_2 meet exactly where u^3=1/4, v=1/2 (C/287's example)")

# 6. (T) family with a common B: every root a of B collapses every component.
A, B = u - 1, u * (u - 1)
comps = [(t**2, t), (t**3 + t, t**2 + 2)]
for pi, hi in comps:
    qi = sp.expand(A.subs(u, pi) + B.subs(u, pi) * hi)
    for a in sp.Poly(B, u).all_roots():
        ok(sp.rem(sp.expand(qi - A.subs(u, a)), sp.expand(pi - a), t) == 0,
           f"(T): component p={pi} collapses to (a,b)=({a},{A.subs(u, a)}) on fibre p={a}")

print(f"ALL PASS: {checks} assertions")
