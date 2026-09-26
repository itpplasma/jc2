"""Local cusp at the M-point x over the (2,2e-1) cusp: transitive actions of
pi_1(S^3 - T(2,n)) = <a,b | (ab)^(e-1) a = b (ab)^(e-1)>, n=2e-1, on n = d_x sheets, a of type e 1^(e-1).
Report w_x with lambda|supp(a) = a^w_x, lambda = (ab)^n a^(-2n) the Seifert longitude."""
import itertools, sys
def comp(p, q): return tuple(p[i] for i in q)        # p o q (q first), as in the ledger
def inv(p):
    r = [0]*len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def pw(p, k):
    r = tuple(range(len(p)))
    if k < 0: p, k = inv(p), -k
    for _ in range(k): r = comp(p, r)
    return r
def orbit(gens, n):
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for g in gens:
            if g[x] not in seen: seen.add(g[x]); st.append(g[x])
    return len(seen) == n
e = int(sys.argv[1]); n = 2*e - 1
a = tuple(list(range(1, e)) + [0] + list(range(e, n)))   # e-cycle 0->1->..->e-1->0
res = {}
for b in itertools.permutations(range(n)):
    if sorted(len(c) for c in []) : pass
    # cycle type of b must be e 1^(e-1)
    seen = set(); typ = []
    for i in range(n):
        if i in seen: continue
        j, L = i, 0
        while j not in seen: seen.add(j); j = b[j]; L += 1
        typ.append(L)
    if sorted(typ) != [1]*(e-1) + [e]: continue
    ab = comp(a, b)
    if comp(pw(ab, e-1), a) != comp(b, pw(ab, e-1)): continue
    if not orbit([a, b], n): continue
    lam = comp(pw(ab, n), pw(a, -2*n))
    w = [k for k in range(e) if all(lam[i] == pw(a, k)[i] for i in range(e))]
    key = tuple(w)
    res[key] = res.get(key, 0) + 1
print(f"e={e} n={n}: actions (b choices, a fixed) by w_x:", res)
