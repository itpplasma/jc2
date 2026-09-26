# Complete Keller-type scan (no H_1) for the capped cases (d,L)=(3,(9,0,3)) and (4,(6,1,6)); multiprocessing over tau.
# Reports the multiset of orbit types (R,e)/(M,e) and #tau-fixed h-cycles for every Keller t. Own code (oracle.py helpers only).
import sys, itertools, collections, multiprocessing as mp
from oracle import red, order, hcycles, taus, H1V
def work(args):
    L, fx, tr = args
    cyc = hcycles(L); o = len(cyc[0]); hs = lambda p, k: red(L, p[0] + 3 * k, p[1] + 2 * k)
    k1 = next((k for k in range(o) if (3 * k) % o == 1 % o), None)
    if fx and k1 is None: return collections.Counter()
    pts = [(i, j) for i in range(L[0]) for j in range(L[2])]; idx = {p: n for n, p in enumerate(pts)}; N = len(pts)
    XY = [idx[red(L, p[0] + 1, p[1] + 1)] for p in pts]; Hh = [idx[hs(p, 1)] for p in pts]
    res = collections.Counter(); base = {}
    for c in fx:
        for p in cyc[c]: base[p] = hs(p, k1)
    for ch in itertools.product(range(o), repeat=2 * len(tr)):
        t = dict(base)
        for n, (c1, c2, c3) in enumerate(tr):
            p1 = cyc[c1][0]; p2 = hs(cyc[c2][0], ch[2 * n]); p3 = hs(cyc[c3][0], ch[2 * n + 1])
            for k in range(o):
                t[hs(p1, k)] = hs(p2, k); t[hs(p2, k)] = hs(p3, k); t[hs(p3, k)] = hs(p1, k + 1)
        Ti = [0] * N
        for p, q in t.items(): Ti[idx[q]] = idx[p]
        m = [XY[Ti[s]] for s in range(N)]
        seen = [False] * N; types = []; ok = True
        for s in range(N):
            if seen[s]: continue
            orb = {s}; st = [s]
            while st:
                u = st.pop()
                for w in (m[u], Hh[u]):
                    if w not in orb: orb.add(w); st.append(w)
            for u in orb: seen[u] = True
            R = all(m[u] == u for u in orb)
            def m4h(u):
                for _ in range(4): u = m[u]
                return u
            M = all(m4h(u) == Hh[u] for u in orb)   # sigma = h^-1 m^4 trivial  <=>  m^4 = h
            if not (R or M): ok = False; break
            types.append(('R' if R else '') + ('M' if M else '') + str(len(orb)))
        if ok: res[(tuple(sorted(types)), len(fx))] += 1
    return res
if __name__ == '__main__':
    d = int(sys.argv[1]); L = tuple(int(x) for x in sys.argv[2].split(','))
    assert red(L, 18, 27) == (0, 0) and order(L, (2, 3)) == 9
    cyc = hcycles(L); jobs = [(L, fx, tr) for fx, tr in taus(list(range(len(cyc))))]
    tot = collections.Counter()
    with mp.Pool(16) as pool:
        for r in pool.imap_unordered(work, jobs, chunksize=8): tot.update(r)
    print("d=%d L=%s o=%d #tau=%d Keller t found=%d" % (d, L, len(cyc[0]), len(jobs), sum(tot.values())))
    for k, v in sorted(tot.items()): print("  ", k, v)
