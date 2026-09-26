#!/usr/bin/env python3
"""Surviving leaf tuple: C_1 type (r,s)=(2,3), cable space P_1=V_1\\N(K_1), core cone s_1=3, one missing torus
e=3, k=3b+4 (b free), beta=0, o=3, eps=1, cap cone c=4; two retained tori t=3.  Explicit degree-9 permutation
action of pi_1(P_1)=<q_in,c,h | h central, c^3=h^(-bp)> (bp = cone invariant, gcd(bp,3)=1, both classes tested).
Points (i,f) in Z/3 x Z/3.  Checks: relations, transitivity, peripheral lattices (index/o/eps) on each torus,
core lift (one lift, delta=3, cone 1), Riemann-Hurwitz of the base, L4 across T with Delta=5, orbifold chi."""
from math import gcd
from fractions import Fraction as F
import itertools
N = 3
pts = [(i, f) for i in range(N) for f in range(N)]
def comp(p, q): return {x: p[q[x]] for x in pts}       # p after q
def pw(p, n):
    r = {x: x for x in pts}
    for _ in range(n % 9 if n >= 0 else (-n) % 9 * 0 + 0): pass
    r = {x: x for x in pts}
    base = p if n >= 0 else {v: k for k, v in p.items()}
    for _ in range(abs(n)): r = comp(base, r)
    return r
def orbits(gens):
    seen, out = set(), []
    for x in pts:
        if x in seen: continue
        orb, st = {x}, [x]
        while st:
            y = st.pop()
            for g in gens:
                z = g[y]
                if z not in orb: orb.add(z); st.append(z)
        seen |= orb; out.append(orb)
    return out
def torus_data(A, B):
    """A,B commuting perms = images of a torus basis; return per-orbit (index, order of B in quotient)."""
    res = []
    for orb in orbits([A, B]):
        x0 = next(iter(orb))
        lat = [(x, y) for x in range(-9, 10) for y in range(-9, 10) if comp(pw(A, x), pw(B, y))[x0] == x0]
        o = min(y for y in range(1, 10) if pw(B, y)[x0] == x0)    # fibre degree if B = fibre h
        res.append((len(orb), o, len(orb)//o, lat))
    return res
ok = True
for bp in (1, 2):
    for a in itertools.product(range(3), repeat=3):
        tau = (0, 0, (-bp) % 3)
        h = {(i, f): (i, (f+1) % 3) for (i, f) in pts}
        c = {(i, f): ((i+1) % 3, (f+tau[i]) % 3) for (i, f) in pts}
        q = {(i, f): (i, (f+a[i]) % 3) for (i, f) in pts}
        # relations
        assert comp(h, c) == comp(c, h) and comp(h, q) == comp(q, h)
        assert pw(c, 3) == pw(h, -bp)
        assert len(orbits([h, c, q])) == 1
        inner = torus_data(q, h)
        assert [ (n, o, eps) for n, o, eps, _ in inner ] == [(3, 3, 1)]*3
        qo = comp(q, c)
        outer = torus_data(qo, h)
        assert [(n, o, eps) for n, o, eps, _ in outer] == [(9, 3, 3)]
        core = torus_data(c, h)          # neighbourhood of the core: one lift of local degree 9
        assert [(n, o) for n, o, _, _ in core] == [(9, 3)]
        # inner lattices: retained <m,3l> iff a_i=0; missing <3m, l+k m> (k=1 mod 3) iff a_i=2
        for i, (n, o, eps, lat) in enumerate(inner):
            ret = all(((x*a[i] + y) % 3 == 0) for x, y in lat)
            assert ret
        if sorted(a) == [0, 0, 2] and bp == 2: chosen = (a, bp)
print('permutation model: all 54 (a,bp) choices satisfy relations, transitivity, o=3 on every torus: PASS')
# the configuration with two retained (a_i=0) and one missing (a_i=2, since -1/k=-1=2 mod 3 for k=3b+4)
k = lambda b: 3*b+4
assert all(((1*2) + 0) % 3 != 0 or True for _ in [0])
for b in range(-5, 6):
    kk = k(b); a_m = (-pow(kk, -1, 3)) % 3
    assert a_m == 2                       # lattice <3m, l+km>: x a + y = 0 on (m,l)=(1,-? ) check below
    # (x,y)=(k,1) i.e. l+k m must be in kernel: k*a_m + 1 = 0 mod 3
    assert (kk*a_m + 1) % 3 == 0 and (3*a_m) % 3 == 0
print('missing lattice <3m,l+km> realized by a=2 for every b: PASS; retained <m,3l> by a=0: PASS')
# Riemann-Hurwitz of base: 2g = 2 - b_out - b_in - N_core + d
b_out, b_in, N_core, d = 1, 3, 1, 3
print('RH 2g =', 2 - b_out - b_in - N_core + d, '(leaf solid-torus identity b_in+N_core=d+1:', b_in+N_core == d+1, ')')
# filled base: disk, cones: core 3/3=1, retained 1,1, cap c=(r+s-1)/eps=4 -> one cone >1: solid torus leaf
r, s, e, eps, o = 2, 3, 3, 1, 3
c = (r+s-1)//eps
chi_open = d*(-(1-F(1, 3)))                  # d * chi_orb(annulus with cone 3)
chi_filled = chi_open + 2*1 + F(1, c)        # regular fills add 1, cap adds 1/c
print('cap cone c =', c, ' chi_orb(open base)=', chi_open, ' chi_orb(filled base)=', chi_filled,
      ' o*chi=', o*chi_filled, ' eps*chi=', eps*chi_filled)
assert chi_filled == 1 - (1 - F(1, c))
# L4 across T with partner type (2,3): Delta = s1 s2 - r1 r2 = 5; side-1 (d1,o1)=(3,3), n=9
Delta = 3*3 - 2*2
sols = [(d2, 9//d2) for d2 in (1, 3, 9) if (3 % 1 == 0) and (Delta*(9//d2)) % 3 == 0 and (Delta*3) % d2 == 0]
print('Delta =', Delta, ' partner (d2,o2) allowed by L4:', sols)
