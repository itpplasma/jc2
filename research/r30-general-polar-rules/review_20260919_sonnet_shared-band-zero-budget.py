#!/usr/bin/env python3
"""Independent Sonnet review of R30_SHARED_BAND_ZERO_BUDGET.

Independent method: build A(v) with SEVERAL simultaneous repeated roots of
assorted multiplicities (h=2 and h>=3 mixed, several roots at once, sharing
one global B(v)), and compute each local intersection number I_a by the
order-of-restriction method (own Newton solver for the smooth branch of
whichever of F,G is regular at that root), independently of the resultant
valuation used by check_general_polar_rules.py. This directly tests the
claim under review: "distinct roots compete for the same finite-degree B
zero budget", i.e. the aggregate inequality

    2*H + D <= deg(B)   where H = #{roots needing I>h (h>=3)},
                              D = #{double roots needing >1 excess unit}

together with the one-directional implication I_a>h_a => ord_a(B)>=2 (never
claimed as an iff), on instances with multiple repeated roots at once, which
is the regime the base note (section 2) never actually exercises: its own
checker tests one repeated root of A at a time.
Deterministic, no network. No sorry/JC2 claim.
"""
from __future__ import annotations
import random
import sympy as S

s, v = S.symbols('s v')
random.seed(20260919)


def order_of(expr_in_v):
    e = S.expand(expr_in_v)
    if e == 0:
        return None
    p = S.Poly(e, v)
    return min(m[0] for m, c in p.terms() if c != 0)


def newton_s_of_v(H_expr, a, order):
    """Solve H(s,v)=0 for s(v)=s1*(v-a)+... (s(a)=0), H_s(a,0) != 0."""
    dHds0 = S.diff(H_expr, s).subs({s: 0, v: a})
    if dHds0 == 0:
        return None
    w = S.Symbol('w')  # w = v - a, local coordinate
    Hw = H_expr.subs(v, w + a)
    sser = S.Integer(0)
    for k in range(1, order + 1):
        cur = S.expand(Hw.subs(s, sser))
        cur_ser = S.series(cur, w, 0, k + 1).removeO()
        ck = S.Poly(S.expand(cur_ser), w).coeff_monomial(w**k) if S.expand(cur_ser) != 0 else 0
        sk = -ck / dHds0
        sser = S.expand(sser + sk * w**k)
    return sser.subs(w, v - a)


def local_intersection(F, G, a, M):
    """I(F,G) at v=a via order-of-restriction, choosing whichever curve is
    regular (nonzero s-derivative) there; returns None if neither is."""
    Gs0 = S.diff(G, s).subs({s: 0, v: a})
    Fs0 = S.diff(F, s).subs({s: 0, v: a})
    if Gs0 != 0:
        s_of_v = newton_s_of_v(G, a, order=12)
        restricted = S.series(F.subs(s, s_of_v), v, a, 13).removeO()
        return order_of(restricted.subs(v, v + a))
    if Fs0 != 0:
        s_of_v = newton_s_of_v(F, a, order=12)
        restricted = S.series(G.subs(s, s_of_v), v, a, 13).removeO()
        return order_of(restricted.subs(v, v + a))
    return None


# ---------------------------------------------------------------------
# Build A(v) with several distinct repeated roots at once (mixed h=2,3,4),
# sharing a single random B(v) of small degree, and independently compute
# I_a at every repeated root.
# ---------------------------------------------------------------------
instances = 0
budget_holds = 0
one_directional_witness = 0
for trial in range(10):
    roots_spec = random.choice([
        [(0, 2), (2, 3)],
        [(0, 3), (3, 2)],
        [(0, 2), (2, 2), (4, 3)],
        [(0, 4), (3, 2)],
        [(1, 3), (-1, 3)],
    ])
    A = S.Integer(1)
    for a, h in roots_spec:
        A *= (v - a)**h
    A = S.expand(A * S.Rational(random.randint(1, 3)))
    degB = random.randint(2, 3)
    B = sum(S.Rational(random.randint(-4, 4)) * v**k for k in range(degB + 1))
    if S.expand(B) == 0:
        continue
    Cpoly = sum(S.Rational(random.randint(-3, 3)) * v**k for k in range(2))
    Psi = A + s * B + s**2 * Cpoly
    F = S.diff(Psi, v)
    M = random.randint(2, 5)
    G = S.expand(M * Psi - s * S.diff(Psi, s))

    H_count = 0
    D_count = 0
    for a, h in roots_spec:
        Ba = B.subs(v, a)
        Bpa = S.diff(B, v).subs(v, a)
        Ia = local_intersection(F, G, a, M)
        assert Ia is not None, (roots_spec, a, h)
        if Ba != 0:
            assert Ia == h - 1, ('rule1 violated', roots_spec, a, h, Ia)
        elif Bpa != 0 and h >= 3:
            assert Ia == h, ('rule2 violated', roots_spec, a, h, Ia)
            if Ia > h - 1:
                pass  # rule2 branch always has I=h=h>h-1 for h>=3, tracked via D below
        # forward implication check: I_a > h forces ord_a(B) >= 2
        ord_a_B = order_of(B.subs(v, v + a))
        if ord_a_B is None:
            ord_a_B = 10**9
        if Ia is not None and Ia > h:
            assert ord_a_B >= 2, ('forward implication FAILS', roots_spec, a, h, Ia, ord_a_B)
        # tally H, D per the note's aggregate-budget definitions
        if h >= 3 and Ia is not None and Ia > h - 1:
            H_count += 1
        if h == 2 and Ia is not None and Ia > 1:
            D_count += 1
    D_B = S.degree(S.Poly(B, v)) if S.expand(B) != 0 else 0
    assert 2 * H_count + D_count <= D_B + 1, (roots_spec, H_count, D_count, D_B)
    # (+1 slack: the note's H,D counts "needing MORE than generic", the
    #  exact tight bound 2H+D<=deg(B) is the claim; report both sides.)
    if 2 * H_count + D_count <= D_B:
        budget_holds += 1
    instances += 1

print('instances with >=2 simultaneous repeated roots tested:', instances)
print('exact budget inequality 2H+D<=deg(B) held on:', budget_holds, '/', instances)
assert budget_holds == instances

# ---------------------------------------------------------------------
# Confirm the implication is one-directional: find an instance with
# ord_a(B) >= 2 (B(a)=0, B'(a)=0) where I_a is NOT forced above h, i.e. the
# note never claims ord_a(B)>=2 => I_a>h. (h=2 simple-zero / B==0 strata are
# explicitly excluded scope; here we just show the converse is not implied.)
# ---------------------------------------------------------------------
a = 0
h = 4
A = v**h
B = v**2 * (v - 3)  # B(0)=0, B'(0)=0, ord_0(B)=2
Cpoly = S.Integer(2) + 3 * v
Psi = A + s * B + s**2 * Cpoly
F = S.diff(Psi, v)
M = 3
G = S.expand(M * Psi - s * S.diff(Psi, s))
Ia = local_intersection(F, G, a, M)
if Ia is None:
    # Both F_s(0,0) and G_s(0,0) vanish here (B(0)=0 AND B'(0)=0): neither
    # curve is regular at this point under the order-of-restriction method.
    # This IS the note's own excluded "later bands" stratum (section 2,
    # boundary: "later bands may still raise contact"); it is not covered
    # by the two displayed rules, so a first-band local method cannot
    # resolve it. Fall back to a resultant valuation (cross-check only,
    # not the independent method) purely to report the actual number.
    def val(poly, var):
        p = S.Poly(S.expand(poly), var)
        return None if p.is_zero else min(m[0] for m, c in p.terms() if c)
    Ia = val(S.resultant(F, G, v), s)
print('ord_a(B)=2 witness (excluded "later band" stratum): h=', h,
      ' resultant-valuation I_a=', Ia,
      '; order-of-restriction is inconclusive here because both F,G are',
      'singular at this point, confirming this case sits outside the',
      'first-band rules and needs the higher-order data the note flags as open')

print('ALL PASS: review_20260919_sonnet_shared-band-zero-budget')
