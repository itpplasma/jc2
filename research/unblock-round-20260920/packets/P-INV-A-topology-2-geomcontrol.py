#!/usr/bin/env python3
"""Geometric controls for the generation bound r*sum_i m'_i kappa_i >= mu-1.

These are NOT Keller pairs (a permutation/branch-curve control never is, cf.
blocked inference target_curve_permutation_control_never_polynomial_keller).
They test the CHAIN "proper pencil projection -> generic-fibre meridians
generate -> sum kappa >= mu-1" on maps where every object is computable.

G1 positive : F=(x, y^3+xy), finite of degree mu=3, branch curve the cusp
              D={4u^3+27v^2=0}; P-projection on D proper of degree 2.
              Expect: 2 meridians, both transpositions, transitive,
              sum kappa = 2 = mu-1 (SATURATION).
G2 positive : F=(x, y^2), mu=2, D={v=0}, P-projection on D proper of degree 1.
              Expect: 1 meridian = transposition, sum kappa = 1 = mu-1.
G3 mutation : same map as G1 but the OTHER pencil (Q-pencil, degree 3 on D).
              Expect: 3 meridians, sum kappa = 3 > mu-1: the bound still holds
              but is weaker -- this is why the theorem uses r, not s.
G4 negative : F=(x^2, y), mu=2, D={u=0} is a FIBRE of the P-pencil, i.e. the
              projection D -> C is NOT proper/finite. The generic line u=c
              misses D, so there are ZERO meridians, the generated group is
              trivial and NOT transitive, and sum kappa = 0 < mu-1 = 1.
              The conclusion of the theorem fails exactly when the properness
              hypothesis fails.  In the Keller setting Chau + non-contraction
              forbid this.
Monodromy is computed by numerical root tracking along explicit lassos.
"""
import numpy as np, math, itertools

def track(polycoef, base, path):
    """polycoef(param) -> list of coefficients (highest first).
    Follow the roots along `path` (list of complex params starting at base).
    Returns the permutation as a list p with p[i] = index of the root that
    root i has become."""
    r0 = np.roots(polycoef(base)); cur = r0.copy()
    idx = list(range(len(r0)))
    for t in path[1:]:
        nr = np.roots(polycoef(t))
        used = [False]*len(nr); match = [None]*len(cur)
        order = sorted(range(len(cur)), key=lambda i: min(abs(cur[i]-nr[j]) for j in range(len(nr))))
        for i in order:
            best, bd = None, None
            for j in range(len(nr)):
                if used[j]: continue
                d = abs(cur[i]-nr[j])
                if bd is None or d < bd: bd, best = d, j
            used[best] = True; match[i] = best
        cur = np.array([nr[match[i]] for i in range(len(cur))])
    # final identification with the starting root set
    perm = [None]*len(r0); used = [False]*len(r0)
    for i in range(len(r0)):
        best, bd = None, None
        for j in range(len(r0)):
            if used[j]: continue
            d = abs(cur[i]-r0[j])
            if bd is None or d < bd: bd, best = d, j
        used[best] = True; perm[i] = best
    return perm, max(abs(cur[i]-r0[perm[i]]) for i in range(len(r0)))

def lasso(base, target, radius, n1=400, n2=600):
    """base -> (target+radius) -> circle around target -> back."""
    start = target + radius
    pts = [base + (start-base)*k/n1 for k in range(n1+1)]
    pts += [target + radius*np.exp(2j*math.pi*k/n2) for k in range(n2+1)]
    pts += [start + (base-start)*k/n1 for k in range(n1+1)]
    return pts

def kappa(p):
    n = len(p); seen = [False]*n; c = 0
    for i in range(n):
        if not seen[i]:
            c += 1; j = i
            while not seen[j]: seen[j] = True; j = p[j]
    return n-c

def cycletype(p):
    n = len(p); seen = [False]*n; ct = []
    for i in range(n):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]: seen[j] = True; j = p[j]; l += 1
            ct.append(l)
    return tuple(sorted(ct, reverse=True))

def orbits(gens, n):
    par = list(range(n))
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for g in gens:
        for i in range(n):
            ra, rb = find(i), find(g[i])
            if ra != rb: par[ra] = rb
    return len({find(i) for i in range(n)})

def report(tag, mu, perms, err):
    ks = [kappa(p) for p in perms]
    ob = orbits(perms, mu) if perms else mu
    print("  %s mu=%d  #meridians=%d  cycle types=%s" % (tag, mu, len(perms),
          [cycletype(p) for p in perms]))
    print("  %s kappa=%s  sum=%d   mu-1=%d   bound holds: %s   transitive: %s   (tracking err %.2e)"
          % (" "*len(tag), ks, sum(ks), mu-1, sum(ks) >= mu-1, ob == 1, err))

def main():
    np.seterr(all="ignore")
    print("[G1] F=(x, y^3+xy), P-pencil u=c=1.0, D={4u^3+27v^2=0}, deg_u D = 2")
    c = 1.0
    bps = [1j*2/(3*math.sqrt(3)), -1j*2/(3*math.sqrt(3))]
    base = 2.0+0.0j
    perms = []; err = 0.0
    for b in bps:
        p, e = track(lambda v: [1.0, 0.0, c, -v], base, lasso(base, b, 0.12))
        perms.append(p); err = max(err, e)
    report("[G1]", 3, perms, err)

    print("[G2] F=(x, y^2), P-pencil u=c, D={v=0}, deg_u D = 1")
    p, e = track(lambda v: [1.0, 0.0, -v], 2.0+0j, lasso(2.0+0j, 0.0+0j, 0.5))
    report("[G2]", 2, [p], e)

    print("[G3] F=(x, y^3+xy), Q-pencil v=c=1.0 (mutation: the degree-3 projection)")
    c = 1.0
    ub = [(-27*c*c/4)**(1/3)*np.exp(2j*math.pi*k/3) for k in range(3)]
    base = 6.0+0.0j; perms = []; err = 0.0
    for b in ub:
        p, e = track(lambda u: [1.0, 0.0, u, -c], base, lasso(base, b, 0.25))
        perms.append(p); err = max(err, e)
    report("[G3]", 3, perms, err)

    print("[G4] F=(x^2, y), P-pencil u=c, D={u=0} IS a fibre of the pencil")
    print("      generic line {u=c} meets D in 0 points -> 0 meridians")
    report("[G4]", 2, [], 0.0)
    print("      the degree-2 cover {x^2=u} over C* is connected, so the true")
    print("      monodromy IS transitive: generation by generic-fibre meridians")
    print("      FAILS, and so does the bound. Properness of P|_D is essential.")

if __name__ == "__main__":
    main()
