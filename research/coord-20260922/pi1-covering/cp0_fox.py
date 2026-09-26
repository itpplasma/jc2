"""Checkpoint 0, Method B (independent of GAP): brute-force enumeration of
transitive rho: G -> S_mu by backtracking over generator images, canonical
labelling for isomorphism classes, and H_1 of the retained-filled cover by
Fox calculus on the covering 2-complex with integer Smith normal form (sympy).
Compares with cp0_gap.out (Method A: GAP LowIndexSubgroups + Reidemeister-
Schreier). Exit code 0 iff the two methods agree line by line as multisets."""
import itertools, sys, collections
from sympy import Matrix, ZZ, factorint
from sympy.matrices.normalforms import smith_normal_form

def comp(p, q):          # GAP convention: i^(pq) = (i^p)^q
    return tuple(q[i] for i in p)
def inv(p):
    r = [0]*len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def word_img(w, P):      # w = list of (gen, +-1)
    n = len(P[0]); r = tuple(range(n))
    for k, e in w: r = comp(r, P[k] if e > 0 else inv(P[k]))
    return r
def transitive(P):
    n = len(P[0]); seen = {0}; st = [0]
    while st:
        i = st.pop()
        for p in P:
            for j in (p[i], inv(p)[i]):
                if j not in seen: seen.add(j); st.append(j)
    return len(seen) == n
def canon(P):
    n = len(P[0]); best = None
    for s in range(n):
        lab = {s: 0}; order = [s]; q = 0
        while q < len(order):
            i = order[q]; q += 1
            for p in P:
                if p[i] not in lab: lab[p[i]] = len(order); order.append(p[i])
        form = tuple(tuple(lab[p[order[i]]] for i in range(n)) for p in P)
        if best is None or form < best: best = form
    return best
def cycles(p):
    n = len(p); seen = set(); out = []
    for i in range(n):
        if i in seen: continue
        c = 0; j = i
        while j not in seen: seen.add(j); j = p[j]; c += 1
        out.append(c)
    return sorted(out)
def lift(w, s, P, ng, n):
    v = [0]*(ng*n)
    for k, e in w:
        if e > 0: v[k*n + s] += 1; s = P[k][s]
        else: t = inv(P[k])[s]; v[k*n + t] -= 1; s = t
    return v, s
def filled_H1(P, rels, mers):
    ng, n = len(P), len(P[0]); cols = []
    for r in rels:
        for s in range(n):
            v, e = lift(r, s, P, ng, n); assert e == s; cols.append(v)
    for m in mers:
        pm = word_img(m, P)
        for s in range(n):
            if pm[s] == s: v, e = lift(m, s, P, ng, n); assert e == s; cols.append(v)
    d1 = Matrix(n, ng*n, lambda i, j: (1 if P[j//n][j % n] == i else 0) - (1 if j % n == i else 0))
    d2 = Matrix(cols).T if cols else Matrix.zeros(ng*n, 1)
    r1, r2 = d1.rank(), d2.rank()
    free = ng*n - r1 - r2
    snf = smith_normal_form(d2, domain=ZZ)
    tors = [abs(snf[i, i]) for i in range(min(snf.shape)) if abs(snf[i, i]) > 1]
    inv_pp = []
    for t in tors:
        for p, e in factorint(t).items(): inv_pp.append(p**e)
    return sorted([0]*free + inv_pp)

def parse(s):             # "x0*x1^-1" -> [(0,1),(1,-1)]
    out = []
    for t in s.split('*'):
        if '^-1' in t: out.append((int(t[1:t.index('^')]), -1))
        else: out.append((int(t[1:]), 1))
    return out
def class_reps(n):
    reps = {}
    for p in itertools.permutations(range(n)):
        reps.setdefault(tuple(cycles(p)), p)
    return list(reps.values())
def enumerate_reps(ng, rels, n):
    allp = list(itertools.permutations(range(n))); found = {}
    gens_in = [set(k for k, _ in r) for r in rels]
    def ok(P):
        k = len(P)
        for r, g in zip(rels, gens_in):
            if max(g) == k-1 and word_img(r, P) != tuple(range(n)): return False
        return True
    def rec(P):
        if len(P) == ng:
            if transitive(P): found.setdefault(canon(P), P)
            return
        for p in allp:
            Q = P + [p]
            if ok(Q): rec(Q)
    for x0 in class_reps(n): rec([x0])
    return list(found.values())
def main():
    CASES = {
     'cusp': dict(ng=2, rels=['x1*x0*x1*x0^-1*x1^-1*x0^-1'],
                  comps=[['x0', 'x1']], mumax=8),
     'pair': dict(ng=4, rels=['x2^-1*x0*x2*x0^-1', 'x3^-1*x1*x3*x1^-1',
                  'x1*x0*x1^-1*x0^-1', 'x3*x2*x3^-1*x2^-1',
                  'x0^-1*x3^-1*x0^-1*x3*x0*x3', 'x1^-1*x2*x1*x2*x1^-1*x2^-1'],
                  comps=[['x0', 'x3'], ['x1', 'x2']], mumax=6),
    }
    def gap_lines(name, mumax):
        c = collections.Counter()
        for L in open('cp0_gap.out'):
            if not L.startswith(name + ' mu='): continue
            mu = int(L.split('mu=')[1].split()[0])
            if mu > mumax: continue
            K1 = 'K1=true' in L
            h = L.split('H1(filled)=')[1].split(' size')[0].strip()
            h = tuple(int(t) for t in h.strip('[] ').split(',') if t.strip()) if K1 else None
            ty = L.split('types=')[1].split(' K1=')[0].replace(' ', '')
            c[(mu, ty, K1, h)] += 1
        return c
    agree = True
    for name, C in CASES.items():
        rels = [parse(r) for r in C['rels']]
        comps = [[parse(m) for m in comp_] for comp_ in C['comps']]
        mine = collections.Counter()
        for n in range(2, C['mumax']+1):
            for P in enumerate_reps(C['ng'], rels, n):
                ty = [[cycles(word_img(m, P)) for m in cm] for cm in comps]
                K1 = all(any(word_img(m, P)[i] == i for i in range(n)) for cm in comps for m in cm)
                h = tuple(filled_H1(P, rels, [m for cm in comps for m in cm])) if K1 else None
                mine[(n, str(ty).replace(' ', ''), K1, h)] += 1
        theirs = gap_lines(name, C['mumax'])
        same = (mine == theirs); agree &= same
        k1 = sum(v for k, v in mine.items() if k[2])
        sc = sum(v for k, v in mine.items() if k[2] and k[3] == ())
        print(f"{name}: mu<={C['mumax']} transitive rho={sum(mine.values())}"
              f" K1={k1} filled H1 trivial={sc} agree_with_GAP={same}")
        if not same: print(' diff mine-gap', mine - theirs, '\n diff gap-mine', theirs - mine)
    sys.exit(0 if agree else 1)

if __name__ == '__main__':
    main()
