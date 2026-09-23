# Oracle 1 (Python) for stage (a): cusp pairs of 4-cycles in S_8.
# A (2,n) cusp, n=2k+1, with local meridians a,b needs the T(2,n) relation
# (ab)^k a = b (ab)^k.  a=(0123) fixed; b runs over all 4-cycles with
# |supp a u supp b| = U in {5,6}.  Output: per U, the number of b and the set
# of residues n mod 2*ord(ab) for which the relation holds; plus the local
# group order and the union-orbit structure.
from itertools import permutations, combinations
N = 8
def mul(p, q):  # apply p first, then q  (x -> q[p[x]])
    return tuple(q[p[x]] for x in range(N))
def inv(p):
    r = [0]*N
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
ID = tuple(range(N))
def cyc(c):
    p = list(range(N))
    for i in range(len(c)): p[c[i]] = c[(i+1) % len(c)]
    return tuple(p)
def order(p):
    q, k = p, 1
    while q != ID: q, k = mul(q, p), k+1
    return k
def supp(p): return {i for i in range(N) if p[i] != i}
def fourcycles():
    out = set()
    for S in combinations(range(N), 4):
        s0 = S[0]
        for rest in permutations(S[1:]):
            out.add(cyc((s0,)+rest))
    return sorted(out)
def gen_group(gens):
    G = {ID}; frontier = [ID]
    while frontier:
        nf = []
        for g in frontier:
            for h in gens:
                x = mul(g, h)
                if x not in G: G.add(x); nf.append(x)
        frontier = nf
    return G
def cusp_residues(a, b):
    c = mul(a, b); o = order(c); res = []
    ck = ID
    for k in range(o):
        if mul(ck, a) == mul(b, ck): res.append(2*k+1)
        ck = mul(ck, c)
    return o, res
if __name__ == "__main__":
    C4 = fourcycles(); assert len(C4) == 420
    a = cyc((0, 1, 2, 3))
    for U in (5, 6):
        bs = [b for b in C4 if len(supp(a) | supp(b)) == U]
        tally = {}
        for b in bs:
            o, res = cusp_residues(a, b)
            if res:
                Gl = gen_group([a, b])
                key = (o, tuple(res), len(Gl))
                tally[key] = tally.get(key, 0) + 1
        good = sum(tally.values())
        print(f"U={U}: #b={len(bs)}, #b with some T(2,n) relation={good}")
        for key, v in sorted(tally.items()):
            print(f"   ord(ab)={key[0]} n mod {2*key[0]} in {list(key[1])} |<a,b>|={key[2]} : {v}")
