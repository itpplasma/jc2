#!/usr/bin/env python3
"""Exact finite replay of the overlap-credit identity with closing edges.

Theorem 1 of 02-result.md.  Data: sheets Omega={0..mu-1}; components i with
missing sets E_i (|E_i|=e_i>0); selected points y with incident components
I_y; a spanning forest Phi of the incidence graph; for a closing edge (i,y)
a holonomy g_iy in Sym(Omega); defect sets V_y (|V_y|=Delta_y); an
unselected reserve r.  Local separation at y: the transported missing sets
E_i^(y) (i in I_y) and V_y are pairwise disjoint.  Ledger (B):
sum e_i + sum_T Delta_y + r = mu-1.

Checks (a) pure inclusion-exclusion (no hypothesis), (b) sum |B_y| =
sum c_i e_i + sum_T Delta, (c) |cap A| = 1 + r + sum_{c_i=0} e_i + Ovl_Phi - L, (d) Ovl =
sum_inc (c_i-1) e_i + Ovl_Phi - L (ledger-free), (e) L <= sum l_iy, l_iy <= e_i, (f) the
bound |cap A| >= 1 + r - sum l_iy, (g) forest => C/300 bound.
Controls: W6b Control I sets, W3 actions #14/#15, C/300 S5 datum, ledger
mutation, non-tube mutation.  Evidence only.
"""
import itertools, random, sys

def evaluate(mu, E, points, forest, hol, V, r):
    """points: dict y -> list of components; forest: set of (i,y) tree edges;
    hol: dict (i,y) -> permutation (tuple) for closing edges; V: dict y->set."""
    Omega = set(range(mu))
    B, Ey = {}, {}
    for y, comps in points.items():
        parts = []
        for i in comps:
            if (i, y) in forest:
                s = set(E[i])
            else:
                g = hol[(i, y)]
                s = {g[w] for w in E[i]}
            Ey[(i, y)] = s
            parts.append(s)
        parts.append(set(V[y]))
        # local separation hypothesis
        for a, b in itertools.combinations(parts, 2):
            if a & b:
                return None
        B[y] = set().union(*parts)
    A = {y: Omega - B[y] for y in points}
    capA = set.intersection(*A.values())
    c = {}
    for y in points:
        for w in B[y]:
            c[w] = c.get(w, 0) + 1
    Ovl = sum(max(k - 1, 0) for k in c.values())
    # forest multiplicity and leak
    inc = {i for y in points for i in points[y]}          # incident components
    nonin = sum(len(E[i]) for i in E if i not in inc)     # C/287 (1) term
    U = set().union(*[set(E[i]) for i in inc]) | set().union(*[set(V[y]) for y in V])
    cPhi = {}
    for i in inc:
        for w in E[i]:
            cPhi[w] = cPhi.get(w, 0) + 1
    for y in V:
        for w in V[y]:
            cPhi[w] = cPhi.get(w, 0) + 1
    OvlPhi = sum(max(k - 1, 0) for k in cPhi.values())
    closing = [(i, y) for y, comps in points.items() for i in comps if (i, y) not in forest]
    leaks = {edge: len(Ey[edge] - U) for edge in closing}
    L = len(set().union(*[Ey[edge] - U for edge in closing])) if closing else 0
    cnt = {i: sum(1 for y in points if i in points[y]) for i in E}
    e = {i: len(E[i]) for i in E}
    DeltaT = sum(len(V[y]) for y in points)
    res = dict(capA=len(capA), Ovl=Ovl, OvlPhi=OvlPhi, L=L, leaks=leaks,
               sumB=sum(len(B[y]) for y in B), cnt=cnt, e=e, DeltaT=DeltaT)
    res['a'] = len(capA) == mu - res['sumB'] + Ovl
    res['b'] = res['sumB'] == sum(cnt[i] * e[i] for i in E) + DeltaT
    ledger = sum(e.values()) + DeltaT + r == mu - 1
    res['ledger'] = ledger
    res['c'] = len(capA) == 1 + r + nonin + OvlPhi - L
    res['d'] = Ovl == sum((cnt[i] - 1) * e[i] for i in inc) + OvlPhi - L
    res['e'] = L <= sum(leaks.values()) and all(leaks[k] <= e[k[0]] for k in leaks)
    res['f'] = len(capA) >= 1 + r + nonin - sum(leaks.values())
    res['g'] = (len(closing) > 0) or len(capA) >= 1 + r + nonin
    res['nonin'] = nonin
    return res

def random_instance(rng, mu):
    h = rng.choice([2, 2, 3])
    if h > mu - 1:
        h = 2
    npts = rng.choice([2, 3, 3, 4])
    # e_i >= 1 with sum <= mu-1
    while True:
        e = [rng.randint(1, max(1, mu // 2)) for _ in range(h)]
        if sum(e) <= mu - 1:
            break
    sheets = list(range(mu))
    E = {i: set(rng.sample(sheets, e[i])) for i in range(h)}
    points = {}
    for y in range(npts):
        k = rng.randint(1, h)
        points[y] = sorted(rng.sample(range(h), k))
    # spanning forest by BFS over the bipartite graph
    adj = {}
    for y, comps in points.items():
        for i in comps:
            adj.setdefault(('c', i), []).append(('p', y))
            adj.setdefault(('p', y), []).append(('c', i))
    seen, forest = set(), set()
    for v in list(adj):
        if v in seen:
            continue
        seen.add(v); stack = [v]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w not in seen:
                    seen.add(w); stack.append(w)
                    ci, py = (u, w) if u[0] == 'c' else (w, u)
                    forest.add((ci[1], py[1]))
    hol = {}
    for y, comps in points.items():
        for i in comps:
            if (i, y) not in forest:
                p = sheets[:]; rng.shuffle(p); hol[(i, y)] = tuple(p)
    budget = mu - 1 - sum(e)
    V, DeltaT = {}, 0
    for y in points:
        d = rng.randint(0, budget - DeltaT) if budget - DeltaT > 0 else 0
        V[y] = set(rng.sample(sheets, d)); DeltaT += d
    r = budget - DeltaT
    return mu, E, points, forest, hol, V, r

def main():
    rng = random.Random(20260921)
    stats = dict(valid=0, tried=0, fails=dict(a=0, b=0, c=0, d=0, e=0, f=0, g=0))
    for _ in range(30000):
        inst = random_instance(rng, rng.randint(3, 9))
        stats['tried'] += 1
        res = evaluate(*inst)
        if res is None:
            continue
        stats['valid'] += 1
        for k in 'abcdefg':
            if not res[k]:
                stats['fails'][k] += 1
    print('random instances tried/valid:', stats['tried'], stats['valid'])
    print('failures per check:', stats['fails'])
    # exhaustive two-point four-cycle, mu<=7: all E_1, E_2 and every image set g E_2
    # (evaluate depends on g only through g E_2, so this is exhaustive for the data)
    ex = dict(valid=0, fails=0, leak_hist={})
    for mu in range(3, 8):
        sheets = list(range(mu))
        for e1 in range(1, mu - 1):
            for e2 in range(1, mu - e1):
                for E1 in itertools.combinations(sheets, e1):
                    rest = [s for s in sheets if s not in E1]
                    for E2 in itertools.combinations(rest, e2):
                        r = mu - 1 - e1 - e2
                        for img in itertools.combinations(sheets, e2):
                            g = list(range(mu))
                            src, dst = list(E2), list(img)
                            others_src = [s for s in sheets if s not in E2]
                            others_dst = [s for s in sheets if s not in img]
                            for a_, b_ in zip(src + others_src, dst + others_dst):
                                g[a_] = b_
                            inst = (mu, {0: set(E1), 1: set(E2)}, {0: [0, 1], 1: [0, 1]},
                                    {(0, 0), (1, 0), (0, 1)}, {(1, 1): tuple(g)},
                                    {0: set(), 1: set()}, r)
                            res = evaluate(*inst)
                            if res is None:
                                continue
                            ex['valid'] += 1
                            if not all(res[k] for k in 'abcdef'):
                                ex['fails'] += 1
                            ex['leak_hist'][res['L']] = ex['leak_hist'].get(res['L'], 0) + 1
    print('exhaustive 4-cycle mu<=7 (V=0): valid', ex['valid'], 'fails', ex['fails'],
          'leak histogram', dict(sorted(ex['leak_hist'].items())))
    # Control I (W6b): mu=4, Omega={sB,sA,z1,z2}=0..3; C1-tube frame from y1.
    ctrl = evaluate(4, {0: {2, 3}, 1: {1}}, {0: [0, 1], 1: [0, 1]},
                    {(0, 0), (1, 0), (0, 1)}, {(1, 1): (1, 0, 2, 3)},
                    {0: set(), 1: set()}, 0)
    print('Control I: capA', ctrl['capA'], 'Ovl', ctrl['Ovl'], 'L', ctrl['L'],
          'identity a,c,d', ctrl['a'], ctrl['c'], ctrl['d'], 'bound f', ctrl['f'],
          'C/300 bound', ctrl['capA'] >= 1)
    # W3 action #14 sets (E1, E2, A_y1={1}, E'_2={1,6}, A'_y2={8}); ledger fails (r=3)
    # relabel W3 sheets s -> s-1: E1={1,2,3,4,6,8}, E2={5,7}, A_y1={0}, E'_2={0,5}, A'_y2={7}
    g14 = list(range(9)); g14[5], g14[7], g14[0] = 0, 5, 7
    a14 = evaluate(9, {0: {1, 2, 3, 4, 6, 8}, 1: {5, 7}}, {0: [0, 1], 1: [0, 1]},
                   {(0, 0), (1, 0), (0, 1)}, {(1, 1): tuple(g14)}, {0: set(), 1: set()}, 3)
    print('#14: capA', a14['capA'], 'Ovl', a14['Ovl'], 'L', a14['L'], 'pure identity a',
          a14['a'], 'ledger holds', a14['ledger'], 'ledger-form c', a14['c'],
          'ledger-free form capA = n_y1 - L:', a14['capA'] == 1 - a14['L'])
    # C/300 S5 datum: E1,0={1,2},E2,0={3,4},A0={5}; E1,1={2,3},E2,1={4,5},A1={1}
    s5 = evaluate(5, {0: {0, 1}, 1: {2, 3}}, {0: [0, 1], 1: [0, 1]},
                  {(0, 0), (1, 0), (0, 1)}, {(1, 1): (0, 1, 3, 4, 2)}, {0: set(), 1: set()}, 0)
    # closing edge (2,y1): E2 -> {3,4}; but E1 at y1 must be {2,3} => not a tube frame
    print('S5 datum in C1-tube frame (E1 aligned): valid', s5 is not None,
          'capA', None if s5 is None else s5['capA'], 'L', None if s5 is None else s5['L'])
    # ledger mutation: same Control I data with r=1 (sum e + r = mu)
    mut = evaluate(4, {0: {2, 3}, 1: {1}}, {0: [0, 1], 1: [0, 1]},
                   {(0, 0), (1, 0), (0, 1)}, {(1, 1): (1, 0, 2, 3)}, {0: set(), 1: set()}, 1)
    print('ledger mutation (r=1, sum e + r = mu): a', mut['a'], 'c', mut['c'], 'd', mut['d'])
    # non-tube mutation: transported C2 set at y2 = {2} (inside E1), violates separation
    nt = evaluate(4, {0: {2, 3}, 1: {1}}, {0: [0, 1], 1: [0, 1]},
                  {(0, 0), (1, 0), (0, 1)}, {(1, 1): (0, 2, 1, 3)}, {0: set(), 1: set()}, 0)
    print('non-tube mutation (C2 set lands in E1): rejected by separation:', nt is None)
    return 0

if __name__ == '__main__':
    sys.exit(main())
