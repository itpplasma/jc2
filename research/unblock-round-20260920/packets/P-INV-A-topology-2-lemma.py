#!/usr/bin/env python3
"""Verification of the permutation lemma behind INV-A-topology-2.

Lemma (GEN). Let g_1,...,g_n in Sym(M), |M| = mu, generate a transitive
subgroup. With kappa(g) := sum over the cycles of g of (length - 1)
            = mu - c(g),  c(g) = number of cycles INCLUDING fixed points,
one has  sum_a kappa(g_a) >= mu - 1.

Controls:
  P1 random positive control (transitive samples: inequality must hold);
  N1 mutation control (non-transitive samples: the sum may drop below mu-1,
     so the inequality really consumes transitivity and is not vacuous);
  S1 saturation control S_(2e) of route-ledger.md:236 (equality, e = 3..8);
  M1 mutation of the saturating family (shorten one cycle -> transitivity dies);
  K1 identity kappa(g) = mu - c(g) = sum_j (e_j - 1) f_j on cycle types.
"""
import random
from sympy.combinatorics import Permutation, PermutationGroup

def kappa(p):
    """p: list, p[i] = image of i. Returns mu - (number of cycles)."""
    n = len(p); seen = [False]*n; c = 0
    for i in range(n):
        if not seen[i]:
            c += 1; j = i
            while not seen[j]:
                seen[j] = True; j = p[j]
    return n - c

def n_orbits(gens, n):
    par = list(range(n))
    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for g in gens:
        for i in range(n):
            ra, rb = find(i), find(g[i])
            if ra != rb: par[ra] = rb
    return len({find(i) for i in range(n)})

def rand_perm(n, rng):
    p = list(range(n)); rng.shuffle(p); return p

def cyc_to_list(cycles, n):
    p = list(range(n))
    for cy in cycles:
        for t in range(len(cy)):
            p[cy[t]] = cy[(t+1) % len(cy)]
    return p

def main():
    rng = random.Random(20260920)

    # ---------- P1 / N1 : 10^5 random generating sets ----------
    NS = 100000
    tr = 0; ntr = 0; viol = 0
    ntr_below = 0; eq = 0
    minslack = {}
    for _ in range(NS):
        mu = rng.randint(2, 9)
        ngen = rng.randint(1, 4)
        gens = [rand_perm(mu, rng) for _ in range(ngen)]
        s = sum(kappa(g) for g in gens)
        if n_orbits(gens, mu) == 1:
            tr += 1
            if s < mu - 1:
                viol += 1
            if s == mu - 1:
                eq += 1
            sl = s - (mu - 1)
            minslack[mu] = min(minslack.get(mu, 10**9), sl)
        else:
            ntr += 1
            if s < mu - 1:
                ntr_below += 1
    print("[P1] random samples            :", NS, "(mu in 2..9, 1..4 generators, seed 20260920)")
    print("[P1] transitive samples        :", tr)
    print("[P1] transitive VIOLATIONS     :", viol, "  (must be 0)")
    print("[P1] transitive with equality  :", eq)
    print("[P1] min slack per mu          :", dict(sorted(minslack.items())))
    print("[N1] non-transitive samples    :", ntr)
    print("[N1] non-transitive with sum<mu-1:", ntr_below,
          " (must be > 0: the lemma is not vacuous)")

    # ---------- N1b : forced sparse transitive sets, equality expected ----------
    bad = 0; chk = 0
    for mu in range(2, 10):
        for _ in range(2000):
            # random spanning tree of transpositions: sum kappa = mu-1 exactly
            perm_order = list(range(mu)); rng.shuffle(perm_order)
            gens = []
            for t in range(1, mu):
                a = perm_order[t]; b = perm_order[rng.randrange(t)]
                gens.append(cyc_to_list([[a, b]], mu))
            s = sum(kappa(g) for g in gens); chk += 1
            if n_orbits(gens, mu) != 1 or s != mu-1:
                bad += 1
    print("[P1b] spanning-tree transposition sets tested:", chk,
          " failures:", bad, " (equality case; must be 0)")

    # ---------- S1 : the S_(2e) control, route-ledger.md:236 ----------
    print("[S1] S_(2e) saturation control (a=(1..e), c=(e+1..2e), b=(e,e+1)):")
    for e in range(3, 9):
        mu = 2*e
        a = cyc_to_list([list(range(0, e))], mu)
        c = cyc_to_list([list(range(e, 2*e))], mu)
        b = cyc_to_list([[e-1, e]], mu)
        G = PermutationGroup([Permutation(a), Permutation(b), Permutation(c)])
        s = kappa(a) + kappa(b) + kappa(c)
        import math
        full = (G.order() == math.factorial(mu))
        print("     e=%d mu=%2d kappa=(%d,%d,%d) sum=%2d  mu-1=%2d  equality=%s  <a,b,c>=S_mu: %s"
              % (e, mu, kappa(a), kappa(b), kappa(c), s, mu-1, s == mu-1, full))

    # ---------- M1 : mutation of the saturating family ----------
    print("[M1] mutation control: shorten a to an (e-1)-cycle (kappa drops by 1):")
    for e in range(3, 9):
        mu = 2*e
        a2 = cyc_to_list([list(range(0, e-1))], mu)
        c = cyc_to_list([list(range(e, 2*e))], mu)
        b = cyc_to_list([[e-1, e]], mu)
        s = kappa(a2) + kappa(b) + kappa(c)
        orb = n_orbits([a2, b, c], mu)
        print("     e=%d mu=%2d sum=%2d < mu-1=%2d : orbits=%d (transitive=%s, must be False)"
              % (e, mu, s, mu-1, orb, orb == 1))

    # ---------- K1 : kappa on meridian cycle types (1^d, e_j^{f_j}) ----------
    print("[K1] kappa on meridian cycle types (1^d, e_j^f_j): kappa = m - F identity")
    bad = 0; tested = 0
    for _ in range(20000):
        mu = rng.randint(2, 12)
        rest = mu; pairs = []
        while rest > 0:
            e = rng.randint(1, max(1, rest)); f = rng.randint(1, max(1, rest//e))
            if e*f > rest: break
            pairs.append((e, f)); rest -= e*f
            if rng.random() < 0.4: break
        d = mu - sum(e*f for e, f in pairs)
        if d < 0: continue
        cycles = []; nxt = 0
        for e, f in pairs:
            for _t in range(f):
                cycles.append(list(range(nxt, nxt+e))); nxt += e
        p = cyc_to_list(cycles, mu)
        m = sum(e*f for e, f in pairs); F = sum(f for e, f in pairs)
        tested += 1
        if kappa(p) != m - F or kappa(p) != sum((e-1)*f for e, f in pairs):
            bad += 1
    print("     tested", tested, "cycle types; mismatches:", bad, "(must be 0)")

if __name__ == "__main__":
    main()
