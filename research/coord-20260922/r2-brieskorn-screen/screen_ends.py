"""Screen K* on split end constellations (unions Theorem E + splitting lemma, N = 1, D = mu).
Enumerate h=1 base data (xb, yb, w=(xb*yb)^-1): xb^r = yb^s = 1, transitive, genus 0,
short-cycle orders pairwise coprime (E2), supp(w) <= mu-1 (E3). Only the cycle type of w
matters for the screen. Distribute cycles of w over h nonempty parts (split constellations).
Screen: part j with supp > mu/2 forces Gamma_j unibranch (branch rule), hence one Brieskorn
point of type (r,s) (Lemma C / LZ); its k_j Z-points have m = cycle lengths; excess
E = mu-1-supp(w). KILL iff #{cycles of part j with BAD(m)} > E for some such j.
BAD table from all_gap.log / compare.log (m <= 6 all actions; m >= 7 unknown -> treated PASS)."""
import itertools, math, sys
from collections import Counter
BAD = {(2,3): {3, 6}, (3,4): {3, 4, 6}, (2,5): {5}, (3,5): {3, 5, 6}}
KNOWN_UPTO = 6
def perms_of_type(n, lens):
    out = []
    def rec(rem, lens, p):
        if not lens: out.append(tuple(p)); return
        L = lens[0]; first = rem[0]
        for rest in itertools.permutations(rem[1:], L-1):
            c = (first,) + rest
            q = list(p)
            for i in range(L): q[c[i]] = c[(i+1) % L]
            rec([x for x in rem if x not in c], lens[1:], q)
    rec(list(range(n)), sorted(lens, reverse=True), list(range(n)))
    return out
def ctype(p):
    n = len(p); seen = [0]*n; t = []
    for i in range(n):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]: seen[j] = 1; j = p[j]; l += 1
            t.append(l)
    return sorted(t, reverse=True)
def transitive(ps, n):
    par = list(range(n))
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for p in ps:
        for i in range(n): par[f(i)] = f(p[i])
    return len({f(i) for i in range(n)}) == 1
def types(n, r):  # cycle types with cycles dividing r
    ds = [d for d in range(1, r+1) if r % d == 0]
    res = []
    def rec(rem, mx, acc):
        if rem == 0: res.append(acc); return
        for d in ds:
            if d <= min(rem, mx): rec(rem-d, d, acc+[d])
    rec(n, r, []); return res
def short_orders(t, r): return [r // l for l in t if l < r]
def ok_E2(orders): return all(math.gcd(a, b) == 1 for a, b in itertools.combinations(orders, 2))
def base_wtypes(r, s, mu):
    W = Counter()
    for xt in types(mu, r):
        if not ok_E2(short_orders(xt, r)): continue
        xb = perms_of_type(mu, xt)[0]
        for yt in types(mu, s):
            if not ok_E2(short_orders(xt, r) + short_orders(yt, s)): continue
            for yb in perms_of_type(mu, yt):
                w = [0]*mu
                for i in range(mu): w[yb[xb[i]]] = i   # w = (xb*yb)^-1, left-to-right
                wt = [l for l in ctype(w) if l > 1]
                if sum(wt) > mu-1: continue
                if (mu-len(ctype(xb))) + (mu-len(ctype(yb))) + (mu-len(ctype(w))) != 2*mu-2: continue
                if not transitive([xb, yb], mu): continue
                W[tuple(wt)] += 1
    return W
def partitions_into(cyc, h):  # set partitions of cycle list into h nonempty blocks, as multisets
    out = set(); idx = list(range(len(cyc)))
    for lab in itertools.product(range(h), repeat=len(cyc)):
        if len(set(lab)) < h: continue
        out.add(tuple(sorted(tuple(sorted((cyc[i] for i in idx if lab[i] == j), reverse=True)) for j in range(h))))
    return out
def screen(r, s, mu, wt, parts):
    E = mu - 1 - sum(wt); unk = False
    for P in parts:
        if sum(P) * 2 > mu:
            nbad = sum(1 for m in P if m in BAD[(r, s)])
            if nbad > E: return "KILL", E
            if any(m > KNOWN_UPTO for m in P): unk = True
    return ("PASS?" if unk else "PASS"), E
if __name__ == "__main__":
    for (r, s, mus, hs) in [(2,3,range(4,13),(1,2,3)), (3,4,range(4,11),(1,2,3)), (2,5,range(4,11),(2,)), (3,5,range(4,10),(2,))]:
        for mu in mus:
            W = base_wtypes(r, s, mu)
            for h in hs:
                tot = kill = 0; surv = []; killed = []
                for wt in W:
                    for parts in partitions_into(list(wt), h):
                        tot += 1; v, E = screen(r, s, mu, wt, parts)
                        if v == "KILL": kill += 1; killed.append((parts, E))
                        else: surv.append((parts, E, v))
                if tot: print(f"(r,s)=({r},{s}) mu={mu} h={h}: split types {tot}, killed {kill}, survive {len(surv)}: " + "; ".join(f"{p} E={E} {v}" for p, E, v in surv) + " || KILLED: " + "; ".join(f"{p} E={E}" for p, E in killed), flush=True)
