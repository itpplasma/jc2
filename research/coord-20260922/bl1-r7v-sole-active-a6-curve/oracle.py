# bl1 independent oracle (pure Python, no GAP, no presentations).
# Composition convention: (p*q)(i) = q[p[i]] (apply p then q); results are convention-robust
# because every tested property is closed under inversion/reversal of the triple.
import itertools
P = range(6); I = tuple(P)
def mul(p, q): return tuple(q[p[i]] for i in P)
def inv(p):
    r = [0]*6
    for i in P: r[p[i]] = i
    return tuple(r)
def cyc3(a, b, c):
    p = list(P); p[a], p[b], p[c] = b, c, a; return tuple(p)
C3 = sorted({cyc3(*t) for t in itertools.permutations(P, 3)})
assert len(C3) == 40
supp = lambda p: {i for i in P if p[i] != i}
def ctype(p):
    seen, out = set(), []
    for i in P:
        if i in seen: continue
        n, j = 0, i
        while j not in seen: seen.add(j); j = p[j]; n += 1
        out.append(n)
    return tuple(sorted(out))
def trans(gs):
    seen, st = {0}, [0]
    while st:
        i = st.pop()
        for g in gs:
            if g[i] not in seen: seen.add(g[i]); st.append(g[i])
    return len(seen) == 6
def s1(t): a, b, c = t; return (mul(mul(a, b), inv(a)), a, c)
def s2(t): a, b, c = t; return (a, mul(mul(b, c), inv(b)), b)
def braid_rel(a, b, n):   # sigma^n fixes the adjacent pair (a,b)
    u = (a, b)
    for _ in range(n): u = (mul(mul(u[0], u[1]), inv(u[0])), u[0])
    return u == (a, b)
cusp = lambda a, b: braid_rel(a, b, 3) and len(supp(a) | supp(b)) == 4
disj = lambda a, b: not (supp(a) & supp(b))
stats = {}
for t in itertools.product(C3, repeat=3):
    if not trans(t): continue
    w = mul(mul(t[0], t[1]), t[2]); ct = ctype(w)
    s = stats.setdefault(ct, [0, 0, 0, 0, set()])
    s[0] += 1
    s[1] += (t[0] == t[1]) or (t[1] == t[2])
    s[2] += disj(t[0], t[1]) or disj(t[1], t[2])
    s[3] += cusp(t[0], t[1]) or cusp(t[1], t[2])
    u = t
    for d in range(1, 61):                 # (s1 s2)^d fixes t ?
        u = s2(s1(u))
        if u == t: s[4].add(d)
for ct, s in sorted(stats.items()):
    ds = sorted(s[4])
    print("prod type", ct, "triples", s[0], "adjEqual", s[1], "adjDisjoint", s[2], "adjA2cusp4", s[3],
          "fixing d (first)", ds[:6], "all multiples of", min(ds) if ds else None,
          all(d % min(ds) == 0 for d in ds) if ds else None)
# sigma-periods of adjacent pairs with support 4 (for sigma^(2m+1) cusps)
per = {}
for a in C3:
    for b in C3:
        if len(supp(a) | supp(b)) == 4:
            u, n = (a, b), 0
            while True:
                u = (mul(mul(u[0], u[1]), inv(u[0])), u[0]); n += 1
                if u == (a, b): break
            per[n] = per.get(n, 0) + 1
print("sigma-periods of support-4 pairs:", per)
