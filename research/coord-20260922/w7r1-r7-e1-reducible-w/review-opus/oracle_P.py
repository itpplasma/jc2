"""Reviewer oracle for the group part of Theorem P (different code path).
No group enumeration: [<<a>>,<<b>>]=1 in G=<a,b> iff every G-conjugate of a
commutes with every G-conjugate of b; conjugacy classes are computed as orbits
under conjugation by the generators a,b.  n<=7, a = canonical k-cycle, b all of S_n.
Violation: <a,b> transitive, normal closures commute, b != 1 has a fixed point.
Control: b fixed-point-free (hits expected)."""
import sys
from itertools import permutations
def comp(p, q): return tuple(p[q[i]] for i in range(len(q)))  # p after q
def inv(p):
    r = [0]*len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
def conj_orbit(x, gens):
    ginv = [(g, inv(g)) for g in gens]; S = {x}; st = [x]
    while st:
        y = st.pop()
        for g, gi in ginv:
            z = comp(g, comp(y, gi))
            if z not in S: S.add(z); st.append(z)
    return S
def transitive(gens, n):
    seen = {0}; st = [0]
    while st:
        v = st.pop()
        for g in gens:
            if g[v] not in seen: seen.add(g[v]); st.append(g[v])
    return len(seen) == n
def run(n):
    viol = ctrl = tested = 0
    idn = tuple(range(n))
    for k in range(2, n+1):
        a = tuple(list(range(1, k)) + [0] + list(range(k, n)))
        for b in permutations(range(n)):
            if b == idn or not transitive([a, b], n): continue
            ca = conj_orbit(a, [a, b]); cb = conj_orbit(b, [a, b])
            comm = all(comp(x, y) == comp(y, x) for x in ca for y in cb)
            fixed = any(b[i] == i for i in range(n))
            tested += fixed
            if comm and fixed: viol += 1
            if comm and not fixed: ctrl += 1
    return tested, viol, ctrl
for n in range(2, int(sys.argv[1]) + 1):
    print("n=%d tested=%d violations=%d control_hits=%d" % ((n,) + run(n)), flush=True)
# survivor datum mu=6 (0-based): a=(0,1), a'=(1,2), b1=(3,4), b2=(0,5), b3=(2,3)
def tr(i, j, n=6):
    p = list(range(n)); p[i], p[j] = j, i; return tuple(p)
gens = [tr(0,1), tr(1,2), tr(3,4), tr(0,5), tr(2,3)]
G = {tuple(range(6))}; st = list(G)
while st:
    y = st.pop()
    for g in gens:
        z = comp(g, y)
        if z not in G: G.add(z); st.append(z)
ca = conj_orbit(gens[0], gens); cb = conj_orbit(gens[2], gens)
print("survivor |G|=%d transitive=%s |a^G|=%d |b^G|=%d commute=%s b1 in a^G=%s" % (
    len(G), transitive(gens, 6), len(ca), len(cb),
    all(comp(x, y) == comp(y, x) for x in ca for y in cb), gens[2] in ca))
