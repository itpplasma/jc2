# Pure-Python check (no GAP) that the GAP witness perms satisfy every relator of y_CASE.g and
# that the normal closures of C- and D-meridian images do not commute; also Lemma F sanity:
# 4 transpositions never generate a transitive group on 6 points (exhaustive over transpositions).
import re, sys, itertools
def mul(p, q): return tuple(q[p[i]] for i in range(len(p)))   # p then q (GAP right action)
def inv(p):
    r = [0]*len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def cyc(s, n):
    p = list(range(n))
    for c in re.findall(r'\(([^)]*)\)', s):
        e = [int(t)-1 for t in c.split(',')]
        for i in range(len(e)): p[e[i]] = e[(i+1) % len(e)]
    return tuple(p)
def closure(gens, n):
    idn = tuple(range(n)); S = {idn}; fr = [idn]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = mul(x, g)
                if y not in S: S.add(y); nf.append(y)
        fr = nf
    return S
def ncl(sub, allg, n):
    gens = set(sub)
    while True:
        new = {mul(mul(inv(g), s), g) for s in gens for g in allg} | gens
        if new == gens: return closure(list(gens), n)
        gens = new
for case, n, wit in [("V", 4, "(3,4) (2,4) (2,4) (1,2) (2,4) (1,3)"), ("L", 6, "(5,6) (3,5)(4,6) (1,2) (1,3)(2,4) (3,5)(4,6) (3,4)")]:
    txt = open("y_%s.g" % case).read()
    perms = [cyc(s, n) for s in re.findall(r'(?:\(\d[\d,]*\))+', wit)]
    rels = re.search(r'G:=F/\[(.*)\];;', txt).group(1).split(',')
    ok = True
    for r in rels:
        p = tuple(range(n))
        for tok in r.split('*'):
            m = re.match(r'g(\d+)(\^-1)?', tok); g = perms[int(m.group(1))-1]
            p = mul(p, inv(g) if m.group(2) else g)
        ok &= p == tuple(range(n))
    mC = [int(i)-1 for i in re.findall(r'g(\d+)', re.search(r'mC:=\[(.*?)\]', txt).group(1))]
    mD = [int(i)-1 for i in re.findall(r'g(\d+)', re.search(r'mD:=\[(.*?)\]', txt).group(1))]
    A = ncl([perms[i] for i in mC], perms, n); B = ncl([perms[i] for i in mD], perms, n)
    comm = all(mul(a, b) == mul(b, a) for a in A for b in B)
    orb = {0}
    for _ in range(n):
        orb |= {p[i] for p in perms for i in orb}
    print(case, "relators hold:", ok, "transitive:", len(orb) == n, "|N_C|", len(A), "|N_D|", len(B), "closures commute:", comm)
T = [p for p in itertools.combinations(range(6), 2)]
bad = 0
for four in itertools.product(T, repeat=4):
    par = list(range(6))
    def f(i):
        while par[i] != i: i = par[i]
        return i
    for a, b in four: par[f(a)] = f(b)
    bad += len({f(i) for i in range(6)}) == 1
print("transitive 4-tuples of transpositions on 6 points:", bad)
