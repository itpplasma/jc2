#!/usr/bin/env python3
"""Cross-model (Claude-side) exact checks for the reducible-union budget chain.

Independent of check_forest_local_core_20260921.py: sets are Python frozensets
built from explicit branch lists, not bitmasks; the forest alignment and the
per-occurrence (cycle) transports are modelled explicitly.

Part A: symbolic replay of ledger (B) from the C31 stratification.
Part B: set-theoretic shared-sheet bound with forest alignment (exhaustive,
        general branch data), and three deliberate mutations:
        M1 ledger off by one, M2 cycle holonomy (the C/300 S5 control and a
        random search), M3 intrinsic node collapsed to one component vertex.
Standard library plus sympy (Part A only).
"""
import itertools
import random
import sys


# ---------- Part A: ledger identity (B) -------------------------------------
def part_a():
    import sympy as sp
    mu = sp.Symbol('mu')
    h, npts = 3, 4
    d = sp.symbols('d0:%d' % h)
    e = [mu - di for di in d]
    n = sp.symbols('n0:%d' % npts)
    # generic nonnegative branch counts b[i][y] as symbols
    b = [[sp.Symbol('b%d_%d' % (i, y)) for y in range(npts)] for i in range(h)]
    b_y = [sum(b[i][y] for i in range(h)) for y in range(npts)]
    # C31 stratification with A1-normalized components, S = these points
    chi_comp = mu * (1 - h + sum(by - 1 for by in b_y))
    lhs = chi_comp + sum(d[i] * (1 - sum(b[i])) for i in range(h)) + sum(n)
    delta = [mu - sum(b[i][y] * e[i] for i in range(h)) - n[y]
             for y in range(npts)]
    # claim: lhs == 1  <=>  sum e + sum delta == mu - 1
    assert sp.expand(lhs - 1 - (mu - 1 - sum(e) - sum(delta))) == 0
    # C/273 nodal specialization: |cap R| at a node = sum_j d_{i(j)} - mu
    dd = [mu - sum(b[i][y] * e[i] for i in range(h)) for y in range(npts)]
    assert sp.expand(dd[0].subs({b[0][0]: 2, b[1][0]: 0, b[2][0]: 0})
                     - (2 * d[0] - mu)) == 0
    assert sp.expand(dd[0].subs({b[0][0]: 1, b[1][0]: 1, b[2][0]: 0})
                     - (d[0] + d[1] - mu)) == 0
    print("A PASS: sum e_i + sum Delta_y = mu-1 is equivalent to chi(X)=1;"
          " nodal counts 2d_i-mu and d_i+d_j-mu reproduced")


# ---------- Part B: shared-sheet bound ---------------------------------------
def forest(edges, comps, pts):
    par = {}

    def find(v):
        par.setdefault(v, v)
        while par[v] != v:
            v = par[v]
        return v
    for i, y in edges:
        a, c = find(('c', i)), find(('p', y))
        if a == c:
            return False
        par[a] = c
    return True


def shared_bound_instances(mu, h, T_incidence, unselected_delta):
    """Exhaustive: all aligned E_i (nonempty, disjoint where co-incident),
    all defect sets V_y inside the retained intersection, ledger exact."""
    omega = frozenset(range(mu))
    subsets = [frozenset(s) for r in range(1, mu + 1)
               for s in itertools.combinations(range(mu), r)]
    count = 0
    for E in itertools.product(subsets, repeat=h):
        tot_e = sum(len(x) for x in E)
        if tot_e + unselected_delta > mu - 1:
            continue
        ok = all(not (E[i] & E[j]) for I in T_incidence
                 for i in I for j in I if i < j)
        if not ok:
            continue
        budget = mu - 1 - tot_e - unselected_delta
        rets = [omega - frozenset().union(*(E[i] for i in I))
                for I in T_incidence]
        # enumerate V_y by exact size compositions of the budget
        def comps(k, parts):
            if parts == 1:
                yield (k,)
                return
            for a in range(k + 1):
                for rest in comps(k - a, parts - 1):
                    yield (a,) + rest
        for sizes in comps(budget, len(rets)):
            if any(sz > len(R) for sz, R in zip(sizes, rets)):
                continue
            pools = [[frozenset(c) for c in itertools.combinations(sorted(R), sz)]
                     for sz, R in zip(sizes, rets)]
            for V in itertools.product(*pools):
                A = [R - v for R, v in zip(rets, V)]
                common = frozenset.intersection(*A)
                assert len(common) >= 1 + unselected_delta, (mu, E, V)
                count += 1
    return count


def part_b():
    total = 0
    shapes = {  # component-simple incidence lists; all forests
        'chain': lambda h: [(i,) for i in range(h)] + [(i, i + 1) for i in range(h - 1)],
        'star': lambda h: [tuple(range(h))] + [(0,), (0,)],
        'leaves': lambda h: [(i,) for i in range(h)] + [(0,), (h - 1,)],
    }
    for mu in range(2, 7):
        for h in range(1, 4):
            if h > mu - 1 or (mu == 6 and h == 3):
                continue
            for name, mk in shapes.items():
                inc = mk(h)
                assert forest([(i, y) for y, I in enumerate(inc) for i in I],
                              h, len(inc))
                for ud in range(0, mu - 1 - h + 1):
                    total += shared_bound_instances(mu, h, inc, ud)
    print(f"B PASS: {total} exact aligned-forest instances (2<=mu<=6, h<=3, mu=6 only h<=2,"
          " chain/star/leaves, unselected reserve 0..)")


def part_m1():
    # Ledger off by one (sum e + sum Delta = mu): bound must FAIL somewhere.
    mu, omega = 3, frozenset(range(3))
    E = (frozenset({0}), frozenset({1}))           # e1+e2 = 2 = mu-1
    inc = [(0,), (1,), (0, 1)]
    rets = [omega - frozenset().union(*(E[i] for i in I)) for I in inc]
    V = (frozenset(), frozenset(), frozenset({2}))  # extra Delta=1 -> total mu
    A = [R - v for R, v in zip(rets, V)]
    assert frozenset.intersection(*A) == frozenset()
    print("M1 PASS (mutation detected): ledger = mu instead of mu-1 -> empty"
          " common sheet set exists")


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def gen_group(gens, n):
    seen, front = {tuple(range(n))}, [tuple(range(n))]
    while front:
        x = front.pop()
        for g in gens:
            y = compose(g, x)
            if y not in seen:
                seen.add(y)
                front.append(y)
    return seen


def part_m2():
    # C/300 S5 four-cycle control, rebuilt from scratch in 0-based labels.
    def tr(a, b, n=5):
        p = list(range(n)); p[a], p[b] = p[b], p[a]; return tuple(p)
    K0 = [tr(0, 1), tr(1, 0), tr(2, 3)]
    K1 = [tr(1, 2), tr(3, 4)]
    E10, E20, A0 = {0, 1}, {2, 3}, {4}
    E11, E21, A1 = {1, 2}, {3, 4}, {0}
    assert all(g[a] == a for g in K0 for a in A0)
    assert all(g[a] == a for g in K1 for a in A1)
    assert 2 + 2 == 5 - 1 and A0 & A1 == set()
    assert len(gen_group(K0 + K1, 5)) == 120
    # per-component transports exist, but the cycle holonomy is nontrivial
    t1 = (1, 2, 0, 3, 4)  # 0->1->2->0
    t2 = (0, 1, 3, 4, 2)  # 2->3->4->2
    assert {t1[x] for x in E10} == E11 and {t2[x] for x in E20} == E21
    # cycle mutation search: with per-occurrence sets related by transports
    # (no forest alignment), the aligned-count bound is violated.
    rng = random.Random(20260921)
    violations = 0
    for _ in range(2000):
        mu = rng.choice([3, 4, 5])
        om = set(range(mu))
        e1 = rng.randint(1, mu - 2); e2 = mu - 1 - e1
        E1a = set(rng.sample(sorted(om), e1))
        E2a = set(rng.sample(sorted(om - E1a), e2))
        g1 = list(range(mu)); rng.shuffle(g1)
        g2 = list(range(mu)); rng.shuffle(g2)
        E1b = {g1[x] for x in E1a}; E2b = {g2[x] for x in E2a}
        if E1b & E2b:
            continue
        Aa = om - E1a - E2a; Ab = om - E1b - E2b
        if not (Aa & Ab):
            violations += 1
    assert violations > 0
    print(f"M2 PASS (mutation detected): S5 four-cycle control replayed;"
          f" {violations} random cycle-holonomy instances with empty common"
          " set")


def part_m3():
    # Intrinsic node collapsed to a single component vertex (b=2 -> 1).
    # One component, e=2, mu=5, two selected intrinsic nodes with Delta=0,
    # unselected reserve 2 (ledger 2+0+0+2 = mu-1). Branch-faithful data:
    # the two branch missing sets at each node are disjoint but the two nodes
    # carry different transports, so the source sets are disjoint. The
    # collapsed forest inference would claim |common| >= 1 + 2 = 3.
    mu, om = 5, set(range(5))
    A1 = om - {0, 1} - {2, 3}   # node 1: branches miss {0,1}, {2,3}
    A2 = om - {1, 2} - {3, 4}   # node 2: transported branch sets
    assert len(A1) == len(A2) == 1 and 2 + 0 + 0 + 2 == mu - 1
    assert not (A1 & A2)
    print("M3 PASS (mutation detected): intrinsic node collapsed to one"
          " component vertex gives a false shared-sheet claim (0 < 3)")


if __name__ == '__main__':
    part_a(); part_b(); part_m1(); part_m2(); part_m3()
    print("SCOPE: finite-set/symbolic controls only; geometric tube transport,"
          " C126 (L) and actual generation are not certified here")
    sys.exit(0)
