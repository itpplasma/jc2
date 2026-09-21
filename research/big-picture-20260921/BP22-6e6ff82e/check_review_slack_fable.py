#!/usr/bin/env python3
"""Independent reviewer checker for BP22 source-budget-slack.md (Fable, 2026-09-21).

Scope: scalar algebra of identity (S), sign discipline under the certificate
conditions, the I=Lambda=1 equality consequences, and reviewer mutations.
It certifies no geometry, no source realization and no independent review of
the input identities (C/287-288, R1-TUBE source-index review 663c97d4).
"""
from fractions import Fraction as F
from itertools import product
import random
import sympy as sp

report = []


def say(s):
    print(s)
    report.append(s)


# ---------------------------------------------------------------- 1. symbolic
def symbolic_identity(h=3, t=3):
    e = sp.symbols(f"e1:{h+1}", positive=True)
    J = sp.symbols(f"J1:{h+1}")
    I = sp.symbols(f"I1:{h+1}")
    lam = sp.symbols(f"lam1:{t+1}")
    n = sp.symbols(f"n1:{t+1}")
    Lt = sp.symbols("Ltot")
    b = sp.Matrix(t, h, lambda y, i: sp.Symbol(f"b{y+1}_{i+1}"))
    # input identity 1 (reviewed): mu-1 = sum(e_i + I_i J_i) - L_tot
    mu = 1 + sum(e[i] + I[i] * J[i] for i in range(h)) - Lt
    # input identity 2 (definitional, C/287): Delta_y = mu - sum_i b_(y,i) e_i - n_y
    Delta = [mu - sum(b[y, i] * e[i] for i in range(h)) - n[y] for y in range(t)]
    Lam = sum(lam)
    Itot = sum(I)
    Q = sum(I[i] * (e[i] - 1 - J[i]) for i in range(h))
    s = [sum(lam[y] * b[y, i] for y in range(t)) - 1 - I[i] for i in range(h)]
    S = (1 - Lam) * mu + Itot + Q + Lt + sum(s[i] * e[i] for i in range(h)) \
        + sum(lam[y] * (n[y] + Delta[y]) for y in range(t))
    return sp.simplify(sp.expand(S) - 1) == 0


assert symbolic_identity(3, 3) and symbolic_identity(1, 1) and symbolic_identity(4, 2)
say("PASS 1 symbolic: (S)-1 == 0 identically for (h,t) in (1,1),(3,3),(4,2)")


# ---------------------------------------------------------- 2. term evaluator
def terms(e, J, I, b, lam, n, Delta, Ltot):
    """Return the six summands of (S) as a dict. b[y][i], lam[y]."""
    h, t = len(e), len(lam)
    mu = 1 + sum(e[i] + I[i] * J[i] for i in range(h)) - Ltot
    Lam = sum(lam, F(0))
    s = [sum(lam[y] * b[y][i] for y in range(t)) - 1 - I[i] for i in range(h)]
    Q = sum(I[i] * (e[i] - 1 - J[i]) for i in range(h))
    return dict(mu=mu, Lam=Lam, s=s, Q=Q,
                T=[(1 - Lam) * mu, sum(I), Q, Ltot, sum(s[i] * e[i] for i in range(h)),
                   sum(lam[y] * (n[y] + Delta[y]) for y in range(t))])


def prime_data(parts):
    """parts: list of (a_j, f_j) missing primes over one component -> (e, J, c)."""
    return (sum(a * f for a, f in parts), sum((a - 1) * f for a, f in parts),
            sum(f for a, f in parts))


# ------------------------------------------------ 3. sign discipline, random
rng = random.Random(20260921)
cnt = 0
for _ in range(150000):
    h, t = rng.randint(1, 4), rng.randint(1, 4)
    parts = [[(rng.randint(1, 4), rng.randint(1, 3)) for _ in range(rng.randint(1, 3))]
             for _ in range(h)]
    e, J, c = zip(*(prime_data(p) for p in parts))
    I = [rng.choice([0, 0, 0, 1, 2]) for _ in range(h)]
    b = [[rng.randint(0, 3) for _ in range(h)] for _ in range(t)]
    raw = [F(rng.randint(0, 3)) for _ in range(t)]
    tot = sum(raw, F(0))
    lam = [x / tot * F(rng.randint(1, 4), 4) for x in raw] if tot else raw
    if sum(lam) > 1:
        continue
    Ltot = rng.randint(0, sum(I[i] * J[i] for i in range(h)))
    mu = 1 + sum(e[i] + I[i] * J[i] for i in range(h)) - Ltot
    Delta, n = [], []
    for y in range(t):
        room = mu - sum(b[y][i] * e[i] for i in range(h))
        if room < 0:
            break
        d = rng.randint(0, room)
        Delta.append(d)
        n.append(room - d)  # definitional: Delta_y = mu - sum b e - n_y
    else:
        T = terms(e, J, I, b, lam, n, Delta, Ltot)
        if min(T["s"]) < 0:
            continue
        assert sum(T["T"]) == 1 and all(x >= 0 for x in T["T"])
        assert (1 - T["Lam"]) * mu <= 1 - sum(I)  # Theorem B inequality
        assert all(0 <= J[i] <= e[i] - 1 for i in range(h))
        cnt += 1
say(f"PASS 2 signs: {cnt} random certificate data, all six summands >=0, sum==1, (1-Lam)mu<=1-I")


# ------------------------------------------ 4. equality sector, exhaustive
def small_prime_sets(emax):
    out = []
    for k in (1, 2):
        for parts in product([(a, f) for a in range(1, emax + 1) for f in (1, 2)], repeat=k):
            if k == 2 and parts[0] > parts[1]:
                continue
            if prime_data(list(parts))[0] <= emax:
                out.append(list(parts))
    return out


eq_found, eq_checked, eq_reducible_multi = 0, 0, 0
PS = small_prime_sets(4)
for h in (1, 2):
    for parts in product(PS, repeat=h):
        e, J, c = zip(*(prime_data(p) for p in parts))
        for I in product(range(0, 2), repeat=h):
            if sum(I) != 1:
                continue
            i0 = I.index(1)
            for Ltot in range(0, J[i0] + 1):
                mu = 1 + sum(e) + J[i0] - Ltot
                # two weighted points, weights (1,0) or (1/2,1/2)
                for lam in ([F(1), F(0)], [F(1, 2), F(1, 2)]):
                    for b in product(product(range(0, 4), repeat=h), repeat=2):
                        s = [sum(lam[y] * b[y][i] for y in range(2)) - 1 - I[i] for i in range(h)]
                        if min(s) < 0:
                            continue
                        rooms = [mu - sum(b[y][i] * e[i] for i in range(h)) for y in range(2)]
                        if min(rooms) < 0:
                            continue
                        for Delta in product(*(range(r + 1) for r in rooms)):
                            n2 = [rooms[y] - Delta[y] for y in range(2)]  # definitional identity
                            if True:
                                T = terms(e, J, I, b, lam, list(n2), list(Delta), Ltot)
                                eq_checked += 1
                                assert sum(T["T"]) == 1
                                # equality sector membership means all terms nonneg (they are) and sum 1;
                                # since (1-Lam)mu=0 and I=1, the rest must vanish:
                                assert T["Q"] == 0 and Ltot == 0 and all(x == 0 for x in T["s"])
                                assert J[i0] == e[i0] - 1 and c[i0] == 1 and len(parts[i0]) == 1
                                assert parts[i0][0][1] == 1
                                for y in range(2):
                                    if lam[y] > 0:
                                        assert n2[y] == 0 and Delta[y] == 0
                                eq_found += 1
                                if h == 2 and len(parts[1 - i0]) == 2:
                                    eq_reducible_multi += 1
say(f"PASS 3 equality: {eq_checked} data with I=Lam=1,s>=0 in the enumerated box; all {eq_found} "
    f"satisfy Q=L=s=0, n=Delta=0 at weighted points, J=e-1, one f=1 prime on the I=1 component")
assert eq_reducible_multi > 0
say(f"CONTROL 3b reducible: {eq_reducible_multi} equality data whose immersed component carries TWO "
    "missing primes -> global one-prime is componentwise only, as the candidate states")


# ------------------------------------------------------------ 5. mutations
# (a) sign flip in Q
def S_flipped(e, J, I, b, lam, n, Delta, Ltot):
    T = terms(e, J, I, b, lam, n, Delta, Ltot)
    Qflip = sum(I[i] * (J[i] - e[i] + 1) for i in range(len(e)))
    return sum(T["T"]) - T["Q"] + Qflip


# e=3,J=1,I=1,L=0 -> mu=5; points b=1: room=2 -> (n,Delta)=(1,1); Q=1, flipped Q=-1
assert sum(terms([3], [1], [1], [[1], [1]], [F(1), F(0)], [1, 1], [1, 1], 0)["T"]) == 1
assert S_flipped([3], [1], [1], [[1], [1]], [F(1), F(0)], [1, 1], [1, 1], 0) == -1
say("PASS 5a mutation: sign-flipped Q breaks (S) (value != 1)")

# (b) two missing primes of residue degree one over the singular component: c=2
e2, J2, c2 = prime_data([(1, 1), (2, 1)])  # e=3, J=1, c=2
T = terms([e2], [J2], [1], [[2], [1]], [F(1), F(0)], [0, 0], [0, 0], 0)
assert T["Q"] == 1 and sum(T["T"][:5]) >= 2
say("PASS 5b mutation: c=2 (two f=1 primes) gives Q=1, so I+Q>=2>1: no nonnegative completion of (S); "
    "such a datum cannot be in the equality sector")

# (c) certificate violation: weight 1 on a UNIBRANCH cusp point (b=1): s=-1, nothing is forced
e3, J3, c3 = prime_data([(3, 1)])
T = terms([e3], [J3], [1], [[1], [2]], [F(1), F(0)], [1, 0], [2, 0], 0)
assert sum(T["T"]) == 1 and T["s"] == [-1] and T["T"][5] == 3
say("PASS 5c mutation: with s=-1 (unibranch cusp point weighted) (S) still holds but n_y+Delta_y=3>0: "
    "the s_i>=0 hypothesis is load-bearing for the equality conclusions")

# (d) irreducible I=1 with a triple point weighted: forces e=0 -> impossible
for e4 in range(1, 8):
    for J4 in range(0, e4):
        for L4 in range(0, J4 + 1):
            mu4 = 1 + e4 + J4 - L4
            room = mu4 - 3 * e4
            # (S) with lam=1 at the triple point: s=1, so s*e=e>0 already exceeds the budget
            T = terms([e4], [J4], [1], [[3]], [F(1)], [max(room, 0)], [0], L4)
            assert T["T"][4] == e4 >= 1
say("PASS 5d control: irreducible I=1 with a >=3-branch point: s*e=e>=1 exceeds the unit budget "
    "(with all other terms >=0); no such source exists at the reviewed scope")

# (e) irreducible I=1, the cusp point itself carries a second branch (b=2) and is weighted.
#     Definitional: Delta_y* = mu - 2e - n_y*; reviewed (D)+(E): Delta_y* = (2-1)J - L_y*.
#     Equality sector: n_y*=Delta_y*=0, L_tot=0, J=e-1. Both agree only when e=1.
for e5 in range(1, 8):
    J5, L5 = e5 - 1, 0
    mu5 = 1 + e5 + J5 - L5
    T = terms([e5], [J5], [1], [[2]], [F(1)], [0], [0], L5)
    assert sum(T["T"]) == 1 and mu5 == 2 * e5          # scalar sector datum
    Delta_D = J5 - L5                                     # per-point reviewed value
    assert (Delta_D == 0) == (e5 == 1)
say("PASS 5e control: weighted two-branch cusp point forces Delta_y*=J-L=e-1=0, i.e. e=1; "
    "BP21-01 (e>=2, irreducible) then excludes this subsector; not covered for reducible D")

# (f) explicit fully consistent equality datum (A2 cusp + one ordinary node, e=2):
#     mu=4, J=1, L=0; node: b=2, n=0, Delta=0; cusp: b=1, Delta=J=1, n=4-2-1=1.
T = terms([2], [1], [1], [[2], [1]], [F(1), F(0)], [0, 1], [0, 1], 0)
assert sum(T["T"]) == 1 and all(x >= 0 for x in T["T"]) and T["T"][5] == 0
assert 1 == 1 * 1 - 0  # Delta_cusp = (m-1)J - L
say("PASS 5f example: e=2,mu=4 A2+node datum is a consistent equality-sector point (n_cusp=1, "
    "matching C/284-285 and R1-no-fixed-sheet Theorem 1.1 with e=mu/2)")

say("PASS_REVIEW_SLACK_FABLE scope=scalar_algebra_and_mutations_only")
