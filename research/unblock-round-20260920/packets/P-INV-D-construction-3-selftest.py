#!/usr/bin/env python3
"""Self-tests (positive / negative / mutation) for the RS+Fox+SNF library."""
import importlib.util, os, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rs", os.path.join(HERE, "P-INV-D-construction-3-rs.py"))
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)
from sympy import symbols, Poly, resultant, ZZ, div, simplify
t = symbols('t')

def alex_torus(a, b):
    num = Poly(t**(a*b) - 1, t) * Poly(t - 1, t)
    den = Poly(t**a - 1, t) * Poly(t**b - 1, t)
    q, r = div(num, den, t)
    assert r.is_zero, (a, b, r)
    return q

print("=== T1 positive: free group F_n, Nielsen-Schreier rank n*mu-mu+1 ===")
for n in (1, 2, 3):
    for mu in (1, 2, 3, 4, 5):
        perms = [tuple(range(mu))] * n
        perms = list(perms)
        perms[0] = tuple((i + 1) % mu for i in range(mu))   # mu-cycle, transitive
        ng, rel = rs.free_group(n)
        f, tor, nc = rs.Hab(ng, rel, perms)
        exp = n * mu - mu + 1
        ok = (f == exp and tor == [])
        print("  F_%d mu=%d : H^ab=%-10s expected Z^%d  %s" % (n, mu, rs.fmt(f, tor), exp, "OK" if ok else "FAIL"))

print("=== T2 positive: Z^2, every finite-index subgroup is Z^2 ===")
ng, rel = rs.abelian_free2()
for mu in (1, 2, 3, 4, 5, 6):
    A = tuple((i + 1) % mu for i in range(mu)); B = tuple(range(mu))
    f, tor, nc = rs.Hab(ng, rel, [A, B])
    print("  mu=%d : H^ab=%-8s expected Z^2  %s" % (mu, rs.fmt(f, tor), "OK" if (f == 2 and tor == []) else "FAIL"))

print("=== T3 positive: mu=1 (rho trivial) gives H^ab = G^ab ===")
for (a, b) in [(2, 3), (2, 5), (3, 4), (3, 5)]:
    ng, rel = rs.torus_group(a, b)
    f, tor, nc = rs.Hab(ng, rel, [(0,), (0,)])
    print("  <u,v|u^%d=v^%d> mu=1 : H^ab=%-8s expected Z (gcd=1)  %s" % (a, b, rs.fmt(f, tor), "OK" if (f == 1 and tor == []) else "FAIL"))
ng, rel = rs.abelian_free2()
f, tor, nc = rs.Hab(ng, rel, [(0,), (0,)])
print("  Z^2 mu=1 : H^ab=%-8s expected Z^2  %s" % (rs.fmt(f, tor), "OK" if (f == 2 and tor == []) else "FAIL"))

print("=== T4 INDEPENDENT ORACLE: cyclic covers of torus knot complements ===")
print("    H_1(X_n) = Z + H_1(Sigma_n), |H_1(Sigma_n)| = |Res(Delta_{a,b}, t^n-1)| when nonzero")
for (a, b) in [(2, 3), (2, 5), (3, 4), (3, 5), (2, 7)]:
    D = alex_torus(a, b)
    for n in range(2, 8):
        ng, rel = rs.torus_group(a, b)
        U = tuple((i + b) % n for i in range(n))
        V = tuple((i + a) % n for i in range(n))
        M = rs.wperm(rs.meridian(a, b), [U, V])
        assert M == tuple((i + 1) % n for i in range(n)), "meridian must be the n-cycle"
        f, tor, nc = rs.Hab(ng, rel, [U, V])
        R = abs(int(resultant(D.as_expr(), t**n - 1, t)))
        prod = 1
        for d in tor:
            prod *= d
        if R != 0:
            ok = (f == 1 and prod == R)
            print("  T(%d,%d) n=%d : H^ab=%-18s |Res|=%-6d prod(tors)=%-6d %s" % (a, b, n, rs.fmt(f, tor), R, prod, "OK" if ok else "FAIL"))
        else:
            print("  T(%d,%d) n=%d : H^ab=%-18s |Res|=0 (Delta shares a root: free rank must exceed 1) %s" % (a, b, n, rs.fmt(f, tor), "OK" if f > 1 else "FAIL"))

print("=== T5 mutation: presentation independence B_3 = <x,y|xyx=yxy> vs <u,v|u^2=v^3> ===")
ngB, relB = rs.braid3(); ngT, relT = rs.torus_group(2, 3)
import itertools as it
def allperms(mu):
    return [tuple(p) for p in it.permutations(range(mu))]
bad = 0; tested = 0
for mu in (2, 3, 4):
    for X in allperms(mu):
        for Y in allperms(mu):
            if rs.wperm([(0,1),(1,1),(0,1)], [X,Y]) != rs.wperm([(1,1),(0,1),(1,1)], [X,Y]):
                continue
            if not rs.is_transitive([X, Y], mu):
                continue
            U = rs.wperm([(0,1),(1,1),(0,1)], [X, Y])
            V = rs.wperm([(0,1),(1,1)], [X, Y])
            assert rs.ppow(U,2) == rs.ppow(V,3)
            mB = rs.wperm([(1,-1),(0,1)], [U, V])     # v^-1 u  = x
            assert mB == X, "meridian formula v^-1 u = x failed"
            f1 = rs.Hab(ngB, relB, [X, Y]); f2 = rs.Hab(ngT, relT, [U, V])
            tested += 1
            if (f1[0], f1[1]) != (f2[0], f2[1]):
                bad += 1
                print("  MISMATCH mu=%d X=%s Y=%s : %s vs %s" % (mu, X, Y, rs.fmt(*f1[:2]), rs.fmt(*f2[:2])))
print("  tested %d transitive braid reps (mu<=4), mismatches = %d  %s" % (tested, bad, "OK" if bad == 0 else "FAIL"))

print("=== T6 negative: non-transitive rho must be rejected ===")
ng, rel = rs.torus_group(2, 3)
try:
    rs.Hab(ng, rel, [(0, 1, 2), (0, 1, 2)])
    print("  FAIL: no rejection")
except ValueError as e:
    print("  rejected as required: ValueError(%s)" % e)
try:
    rs.Hab(ng, rel, [(1, 0, 2, 3), (1, 0, 3, 2)])   # image intransitive on {0,1}|{2,3}
    print("  FAIL: no rejection")
except ValueError as e:
    print("  rejected as required: ValueError(%s)" % e)

print("=== T7 mutation: closure guard and under-relating ===")
ng, rel = rs.torus_group(2, 3)
U = tuple((i + 3) % 3 for i in range(3)); V = tuple((i + 2) % 3 for i in range(3))
print("  true  n=3 cyclic T(2,3):", rs.fmt(*rs.Hab(ng, rel, [U, V])[:2]), "(oracle: Z + Z/2 + Z/2)")
bad_rel = [[(0, 1)] * 2 + [(1, -1)] * 2]          # mutated relator u^2 = v^2
try:
    rs.Hab(ng, bad_rel, [U, V])
    print("  FAIL: mutated relator u^2=v^2 was accepted")
except AssertionError as e:
    print("  mutated relator u^2=v^2 rejected by the closure guard: AssertionError(%s)" % e)

# under-relating: keep only the coset-0 RS relator row
P, Pi, tree, index = rs.rs_data(ng, [U, V]); nc = len(index)
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
row0, _ = rs.rewrite_abelian(rel[0], 0, P, Pi, index, nc)
S = smith_normal_form(Matrix([row0]), domain=ZZ)
diag = [abs(S[i, i]) for i in range(min(S.rows, S.cols)) if S[i, i] != 0]
print("  only 1 of 3 RS relator rows kept -> H^ab = %s (must differ from the true value)"
      % rs.fmt(nc - len(diag), [d for d in diag if d > 1]))

print("=== T8 mutation: sign flip in the Fox rewriting, scored on the whole T4 oracle ===")
orig = rs.rewrite_abelian
def flipped(word, c, P, Pi, index, ncols):
    row = [0] * ncols
    for (a, e) in word:
        if e == 1:
            key = (c, a); c = P[a][c]; s = 1
        else:
            c = Pi[a][c]; key = (c, a); s = 1     # BUG: inverse letters counted +1
        j = index.get(key)
        if j is not None:
            row[j] += s
    return row, c
cases = []
for (a, b) in [(2, 3), (2, 5), (3, 4), (3, 5), (2, 7)]:
    for n in range(2, 8):
        cases.append((a, b, n))
true_vals = {}
for (a, b, n) in cases:
    ng, rel = rs.torus_group(a, b)
    U = tuple((i + b) % n for i in range(n)); V = tuple((i + a) % n for i in range(n))
    true_vals[(a, b, n)] = rs.Hab(ng, rel, [U, V])[:2]
rs.rewrite_abelian = flipped
det = 0; tot = 0
for (a, b, n) in cases:
    ng, rel = rs.torus_group(a, b)
    U = tuple((i + b) % n for i in range(n)); V = tuple((i + a) % n for i in range(n))
    tot += 1
    try:
        got = rs.Hab(ng, rel, [U, V])[:2]
        if got != true_vals[(a, b, n)]:
            det += 1
    except AssertionError:
        det += 1
rs.rewrite_abelian = orig
print("  sign bug changes the answer or trips the guard in %d of %d oracle cases" % (det, tot))
print("  (it is NOT detected on the cyclic T(2,3) covers alone: a single case is not a mutation control)")

# third mutation: transpose the permutation convention (left instead of right action)
def wperm_left(word, perms):
    mu = len(perms[0]); r = rs.pid(mu)
    for (a, e) in word:
        p = perms[a] if e == 1 else rs.pinv(perms[a])
        r = rs.pmul(p, r)
    return r
mism = 0; n_t = 0
for (a, b) in [(2, 3), (3, 4)]:
    for n in range(2, 6):
        U = tuple((i + b) % n for i in range(n)); V = tuple((i + a) % n for i in range(n))
        w = rs.meridian(a, b)
        n_t += 1
        if rs.wperm(w, [U, V]) != wperm_left(w, [U, V]):
            mism += 1
print("  left/right action convention: %d of %d meridian words agree (abelian images, as expected)"
      % (n_t - mism, n_t))
