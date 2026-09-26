"""Method B for the full-filled end Sigma (independent of GAP's
Reidemeister-Schreier): H_1 of the rho_infty-branched cover of S^3 along a
link, by Fox calculus on the covering presentation complex plus one 2-cell per
cycle of each meridian (the lifted meridian power), integer SNF via sympy.
Also Method C for torus-knot links: the Seifert base genus from orbit counts
(Sigma QHS forces genus 0).  Reads full_end_perms.txt (from full_end_gap.g)
and compares with full_end_gap.out.  Exit 0 iff all methods agree."""
import sys
from cp0_fox import comp, inv, word_img, lift, parse, cycles
from sympy import Matrix, ZZ, factorint
from sympy.matrices.normalforms import smith_normal_form

def branched_H1(P, rels, mers):
    ng, n = len(P), len(P[0]); cols = []
    for r in rels:
        for s in range(n):
            v, e = lift(r, s, P, ng, n); assert e == s; cols.append(v)
    for m in mers:
        pm = word_img(m, P); seen = set()
        for s in range(n):
            if s in seen: continue
            L = 0; j = s
            while j not in seen: seen.add(j); j = pm[j]; L += 1
            v, e = lift(m*L, s, P, ng, n); assert e == s; cols.append(v)
    d1 = Matrix(n, ng*n, lambda i, j: (1 if P[j//n][j % n] == i else 0) - (1 if j % n == i else 0))
    d2 = Matrix(cols).T
    free = ng*n - d1.rank() - d2.rank()
    snf = smith_normal_form(d2, domain=ZZ)
    pp = []
    for i in range(min(snf.shape)):
        t = abs(snf[i, i])
        if t > 1: pp += [p**e for p, e in factorint(t).items()]
    return sorted([0]*free + pp)

def orbits(perms, pts):
    pts = set(pts); out = []
    while pts:
        a = pts.pop(); orb = {a}; st = [a]
        while st:
            i = st.pop()
            for p in perms:
                for j in (p[i], inv(p)[i]):
                    if j not in orb: orb.add(j); st.append(j)
        pts -= orb; out.append(orb)
    return out
def seifert_genus(X, Y, p, q):      # T(p,q): x^p = y^q = fibre class h
    n = len(X); h = word_img([(1, 1)]*q, [X, Y])
    fib = orbits([h], range(n)); idx = {i: k for k, o in enumerate(fib) for i in o}
    D = len(fib)
    def bar(g): return tuple(idx[g[min(fib[k])]] for k in range(D))
    mer = word_img([(1, -1), (0, 1)], [X, Y])
    # induced maps are well defined because h is central
    nx = len(orbits([bar(X)], range(D))); ny = len(orbits([bar(Y)], range(D)))
    nt = len(orbits([bar(mer)], range(D)))
    return (2 - (nx + ny - D + nt)) // 2, D

def main():
    ok = True
    x, y = [(0, 1)], [(1, 1)]
    ctrl = {'hopf2': ([(1, 0), (1, 0)], [parse('x0*x1*x0^-1*x1^-1')], [x, y]),
            'unlink2': ([(1, 0), (1, 0)], [], [x, y]),
            'trefoil2': ([(1, 0), (0, 1)], [parse('x0*x0*x1^-1*x1^-1*x1^-1')], [[(1, -1), (0, 1)]])}
    expect = {'hopf2': [2], 'unlink2': [0], 'trefoil2': [3]}
    for k, (P, rels, mers) in ctrl.items():
        h = branched_H1(P, rels, mers); print('ctrl', k, h, 'expected', expect[k])
        ok &= (h == expect[k])
    # trefoil 3-fold dihedral cover: x = s1 s2 s1, y = s1 s2 with s1=(1,2), s2=(2,3)
    s1, s2 = (1, 0, 2), (0, 2, 1)
    P = [comp(comp(s1, s2), s1), comp(s1, s2)]
    h = branched_H1(P, [parse('x0*x0*x1^-1*x1^-1*x1^-1')], [[(1, -1), (0, 1)]])
    print('ctrl trefoil3', h, 'expected [] (S^3)'); ok &= (h == [])
    gap = {}
    for L in open('full_end_gap.out'):
        if L.startswith('B4 ') and 'H1=' in L:
            n = int(L.split()[1]); gap[n] = sorted(int(t) for t in L.split('H1=')[1].strip().strip('[]').split(',') if t.strip())
    rels = [parse('x0*x0*x0*x1^-1*x1^-1*x1^-1*x1^-1')]; mer = [(1, -1), (0, 1)]
    nqhs = 0; ntot = 0
    for L in open('full_end_perms.txt'):
        t = L.replace('[', ' ').replace(']', ' ').replace(',', ' ').split()
        n, mu = int(t[0]), int(t[1]); X = tuple(int(a)-1 for a in t[2:2+mu]); Y = tuple(int(a)-1 for a in t[2+mu:2+2*mu])
        h = branched_H1([X, Y], rels, [mer]); g, D = seifert_genus(X, Y, 3, 4)
        b1 = h.count(0); agree = (h == gap.get(n)) and (b1 >= 2*g)
        ok &= agree; ntot += 1; nqhs += (b1 == 0)
        print(f"B4 {n} mu={mu} H1={h} gap={gap.get(n)} base_genus={g} agree={agree}")
    print(f"B4 covers: {ntot}, Sigma QHS: {nqhs}, all methods agree: {ok}")
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
