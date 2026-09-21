#!/usr/bin/env python3
"""Abstract local-model enumeration for BP21-02 (no G needed).

Omega = [0..mu), R = [0..d) retained, M = [d..mu) missing, e = mu - d.
s1 = tube meridian: fixes R pointwise, cycle type lam (partition of e) on M.
s2 = second local meridian: any permutation of Omega of the same cycle type
such that the T(2,2h+1) relation (s1 s2)^h s1 = s2 (s1 s2)^h holds
(A_{2h} germ; h=1 cusp, h=3 A_6, h=4 A_8).  K = <s1, s2>.
Source-faithful constraints (see 01-target-and-bridge.md):
  LEDGER  n_y := |R ∩ Fix K| == 1            (C/284 (4.2), k = 1)
  NODE    2e <= mu                            (C/126 (L) at an ordinary node)
  BRANCH  every K-orbit O of size >= 2 meets M and <s1, z> is transitive on
          O ∩ M, z = (s1 s2)^(2h+1) central   (one missing analytic branch per
          missing point, C/126; tube torus = <m, z>)
  GATE    e >= 2                              (BP21-01 review)
Mutations: drop LEDGER (n_y >= 1), drop NODE, drop BRANCH, wrong h.
Two-bad-point mode: A_2 + A_8 with n_1 + n_2 = d + 1 (C/284 (4.2), k = 2).
"""
import sys, itertools
from collections import defaultdict

def compose(p, q):           # (p*q)(i) = p(q(i))
    return tuple(p[q[i]] for i in range(len(p)))

def power(p, k):
    r = tuple(range(len(p)))
    for _ in range(k):
        r = compose(p, r)
    return r

def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen: continue
        c, j = [], i
        while j not in seen:
            seen.add(j); c.append(j); j = p[j]
        out.append(tuple(c))
    return out

def ctype(p):
    return tuple(sorted((len(c) for c in cycles(p)), reverse=True))

def orbits(gens, pts):
    pts = set(pts); out = []
    while pts:
        s = pts.pop(); orb = {s}; stack = [s]
        while stack:
            x = stack.pop()
            for g in gens:
                y = g[x]
                if y not in orb:
                    orb.add(y); stack.append(y)
        pts -= orb; out.append(frozenset(orb))
    return out

def partitions(n, maxp=None):
    if maxp is None: maxp = n
    if n == 0: yield (); return
    for k in range(min(n, maxp), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest

def perm_from_cycles(cs, n):
    p = list(range(n))
    for c in cs:
        for i in range(len(c)):
            p[c[i]] = c[(i + 1) % len(c)]
    return tuple(p)

def canonical_s1(mu, d, lam):
    cs, pos = [], d
    for k in lam:
        cs.append(tuple(range(pos, pos + k))); pos += k
    return perm_from_cycles(cs, mu)

def relation_ok(s1, s2, h):
    w = compose(s1, s2)
    wh = power(w, h)
    return compose(wh, s1) == compose(s2, wh)

def analyse(mu, d, s1, s2, h):
    R = set(range(d)); M = set(range(d, mu))
    z = power(compose(s1, s2), 2 * h + 1)
    fixK = [i for i in range(mu) if s1[i] == i and s2[i] == i]
    n_y = len([i for i in fixK if i in R])
    orbs = orbits([s1, s2], range(mu))
    branch_ok = True; orbinfo = []
    for O in orbs:
        if len(O) == 1: continue
        OM = O & M
        if not OM: branch_ok = False
        else:
            sub = orbits([s1, z], OM)
            if len(sub) != 1: branch_ok = False
        orbinfo.append((len(O), len(O & R), len(OM)))
    return n_y, branch_ok, sorted(orbinfo, reverse=True)

def run_single(h, mu_max=8, ledger=True, node=True, branch=True, gate=True, verbose=True):
    """Return dict (mu,d,e) -> set of signatures surviving the chosen constraints."""
    surv = defaultdict(set)
    for mu in range(2, mu_max + 1):
        allperms = list(itertools.permutations(range(mu)))
        byctype = defaultdict(list)
        for p in allperms: byctype[ctype(p)].append(p)
        for d in range(1, mu):
            e = mu - d
            if gate and e < 2: continue
            if node and 2 * e > mu: continue
            for lam in partitions(e):
                s1 = canonical_s1(mu, d, lam)
                ct = ctype(s1)
                for s2 in byctype[ct]:
                    if not relation_ok(s1, s2, h): continue
                    n_y, bok, oinfo = analyse(mu, d, s1, s2, h)
                    if ledger and n_y != 1: continue
                    if not ledger and n_y < 1: continue
                    if branch and not bok: continue
                    surv[(mu, d, e)].add((lam, n_y, tuple(oinfo)))
    if verbose:
        for key in sorted(surv):
            print(f"  (mu,d,e)={key}: " + "; ".join(f"lam={s[0]} n_y={s[1]} orbits(|O|,|O∩R|,|O∩M|)={s[2]}" for s in sorted(surv[key])))
    return surv

def run_pair(h1, h2, mu_max=8):
    """Two bad points (A_{2h1}, A_{2h2}), N>=1 nodes: n_1+n_2 = d+1, same lam."""
    print(f"== pair h=({h1},{h2}): achievable (mu,d,e,lam,n1,n2) with n1+n2=d+1, 2e<=mu, BRANCH, GATE")
    found = []
    for mu in range(2, mu_max + 1):
        allperms = list(itertools.permutations(range(mu)))
        byctype = defaultdict(list)
        for p in allperms: byctype[ctype(p)].append(p)
        for d in range(1, mu):
            e = mu - d
            if e < 2 or 2 * e > mu: continue
            for lam in partitions(e):
                s1 = canonical_s1(mu, d, lam); ct = ctype(s1)
                nvals = {}
                for h in (h1, h2):
                    ns = set()
                    for s2 in byctype[ct]:
                        if not relation_ok(s1, s2, h): continue
                        n_y, bok, oinfo = analyse(mu, d, s1, s2, h)
                        if bok and n_y >= 1: ns.add(n_y)
                    nvals[h] = ns
                for n1 in nvals[h1]:
                    n2 = d + 1 - n1
                    if n2 in nvals[h2]:
                        found.append((mu, d, e, lam, n1, n2))
    for f in found: print("  ", f)
    if not found: print("   none")
    return found

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("all", "single"):
        for h in (1, 2, 3, 4):
            print(f"== single A_{2*h} point (h={h}), N>=1 nodes, mu<=8: LEDGER+NODE+BRANCH+GATE")
            s = run_single(h)
            print("   surviving (mu,d,e):", sorted(s))
            print(f"   predicted by 02-result Thm 1.1: mu=2e, d=e, 2e-1 | {2*h+1} ->",
                  sorted((2*e, e, e) for e in range(2, 5) if (2*h+1) % (2*e-1) == 0))
    if mode in ("all", "mut"):
        for label, kw in (("drop LEDGER", dict(ledger=False)), ("drop NODE", dict(node=False)),
                          ("drop BRANCH", dict(branch=False)), ("drop GATE", dict(gate=False))):
            s = run_single(3, verbose=False, **kw)
            print(f"== mutation h=3 {label}: surviving (mu,d,e) = {sorted(s)}")
    if mode in ("all", "pair"):
        run_pair(1, 4)
