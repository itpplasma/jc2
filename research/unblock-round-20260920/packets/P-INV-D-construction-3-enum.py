#!/usr/bin/env python3
"""Enumeration for packet P-INV-D-construction-3.

For each candidate S_F with a closed-form pi_1 and each transitive
rho: G -> S_mu (mu <= 6) whose meridian images satisfy the (E2) support filter
sum_i |supp rho(m_i)| <= mu-1, compute H^{ab} = H_1(X \\ Sigma; Z) by
Reidemeister-Schreier + Fox + Smith normal form, and test

  (N1)  H^{ab} must be torsion free
  (N2)  rank H^{ab} = c = #components(Sigma) <= sum_i #Fix(rho(m_i))
"""
import importlib.util, os, itertools as it, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rs", os.path.join(HERE, "P-INV-D-construction-3-rs.py"))
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)

def classes(mu):
    "one representative per conjugacy class of S_mu, keyed by cycle type"
    seen = {}
    for p in it.permutations(range(mu)):
        ct = rs.cycle_type(tuple(p))
        if ct not in seen:
            seen[ct] = tuple(p)
    return seen

def conj(p, g):
    "g^{-1} p g"
    gi = rs.pinv(g)
    return tuple(g[p[gi[i]]] for i in range(len(p)))

def canon(perms, mu, allp):
    best = None
    for g in allp:
        k = tuple(conj(p, g) for p in perms)
        if best is None or k < best:
            best = k
    return best

def scan(name, ngens, relators, mer_words, mu, verbose=True):
    """mer_words: list of meridian words, one per irreducible component of S_F."""
    allp = [tuple(p) for p in it.permutations(range(mu))]
    reps = classes(mu)
    found = {}
    if ngens == 2:
        pool = [(U0, V) for U0 in reps.values() for V in allp]
    else:
        pool = [tuple(t) for t in it.product(allp, repeat=ngens)]
    for cand in pool:
        perms = list(cand)
        ok = True
        for r in relators:
            if rs.wperm(r, perms) != rs.pid(mu):
                ok = False; break
        if not ok:
            continue
        if not rs.is_transitive(perms, mu):
            continue
        ms = [rs.wperm(w, perms) for w in mer_words]
        tot_supp = sum(len(rs.supp(m)) for m in ms)
        if tot_supp > mu - 1:
            continue
        key = canon(perms, mu, allp)
        if key in found:
            continue
        f, tor, nc = rs.Hab(ngens, relators, perms)
        ms = [rs.wperm(w, list(key)) for w in mer_words]
        fixsum = sum(rs.nfix(m) for m in ms)
        found[key] = (f, tor, [rs.cycle_type(m) for m in ms], tot_supp, fixsum)
    return found

def report(name, ngens, relators, mer_words, mus):
    print("### %s" % name)
    any_surv = False
    for mu in mus:
        found = scan(name, ngens, relators, mer_words, mu)
        if not found:
            print("  mu=%d : NO transitive rho passes the support filter sum|supp m_i| <= mu-1" % mu)
            continue
        for key, (f, tor, cts, ts, fixsum) in sorted(found.items()):
            any_surv = True
            v1 = "torsion-free OK" if not tor else "TORSION -> EXCLUDED by (N1)"
            v2 = "rank %d <= %d OK" % (f, fixsum) if f <= fixsum else "rank %d > %d -> EXCLUDED by (N2)" % (f, fixsum)
            print("  mu=%d rho=%s meridian cycle types %s sum|supp|=%d sumFix=%d"
                  % (mu, list(key), cts, ts, fixsum))
            print("        H^ab = %-24s  %s ; %s" % (rs.fmt(f, tor), v1, v2))
    if not any_surv:
        print("  -> every mu in %s is excluded for this S_F." % list(mus))
    print()

if __name__ == "__main__":
    MUS = range(1, 7)
    print("=== A. irreducible quasi-homogeneous S_F = {x^a = y^b}, gcd(a,b)=1 ===")
    print("    G = <u,v | u^a = v^b> (torus knot group); meridian m = u^alpha v^beta, b*alpha+a*beta=1")
    for (a, b) in [(2, 3), (2, 5), (2, 7), (3, 4), (3, 5), (3, 7), (3, 8),
                   (4, 5), (4, 7), (5, 6), (5, 7), (5, 8), (6, 7), (7, 8)]:
        ng, rel = rs.torus_group(a, b)
        report("S_F = {x^%d = y^%d},  G = <u,v | u^%d = v^%d>" % (a, b, a, b),
               ng, rel, [rs.meridian(a, b)], MUS)

    print("=== B. the cusp in the braid presentation (cross-check of A, (a,b)=(2,3)) ===")
    ng, rel = rs.braid3()
    report("S_F = cusp {x^2 = y^3},  G = B_3 = <x,y | xyx = yxy>, meridian = x",
           ng, rel, [[(0, 1)]], MUS)

    print("=== C. nodal cubic: G = Z = <m> ===")
    report("S_F = nodal cubic,  G = Z", 1, [], [[(0, 1)]], MUS)

    print("=== D. reducible two-component cases ===")
    ng, rel = rs.free_group(2)
    report("S_F = {y(y-1)=0} (two parallel lines), G = F_2 = <m_1,m_2|>",
           ng, rel, [[(0, 1)], [(1, 1)]], MUS)
    ng, rel = rs.abelian_free2()
    report("S_F = {xy=0} (two crossing lines), G = Z^2 = <m_1,m_2|[m_1,m_2]>",
           ng, rel, [[(0, 1)], [(1, 1)]], MUS)
