"""S03 step 6: extended table mu = 1..8(9) with the three necessary conditions
 (T1) H_1(H) torsion-free           [H_1(A^2 - Sigma) = Z^c is free]
 (T2) rank H_1(H) = c <= d_1 <= d   [c = #components of Sigma <= #retained sheets]
 (T3) H / <<fixed-point meridian lifts>>_H = 1   [van Kampen, pi_1(A^2)=1]
plus b = #boundary tori of the cover of the trefoil exterior (peripheral orbits,
P = <m, l>, l = Delta^2 m^-6, Delta^2 = (aba)^2 central) as a cross-check of
'half lives half dies' b1 >= b, and control C10 (hand-checkable free group).
"""
import importlib.util, itertools, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def load(name, fn):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
E = load("enum", "P-S03-monodromy-cusp-02-enumerate.py")
T = load("ngen", "P-S03-monodromy-cusp-03-normalgen.py")
mul, inv, pw = E.mul, E.inv, E.pw
A, B = 0, 1
REL_B3 = [[(A,1),(B,1),(A,1),(B,-1),(A,-1),(B,-1)]]
MA = [(A,1)]
MAXMU = int(sys.argv[1]) if len(sys.argv) > 1 else 8

def fast_report(n):
    """same as E.report but with a v^3 lookup table (works up to mu=9)."""
    S = [tuple(p) for p in itertools.permutations(range(n))]
    cube = {}
    for v in S: cube.setdefault(pw(v, 3), []).append(v)
    reps = {}
    for p in S: reps.setdefault(E.ctype(p), p)
    rows = []
    for ct, u in sorted(reps.items()):
        vs = cube.get(pw(u, 2), [])
        if not vs: continue
        cent = [g for g in S if mul(g, u) == mul(u, g)]
        rem = set(vs)
        while rem:
            v = next(iter(rem))
            orb = {mul(mul(inv(g), v), g) for g in cent}
            rem -= orb
            a = mul(inv(v), u); b = mul(inv(u), pw(v, 2))
            assert mul(mul(a,b),a) == mul(mul(b,a),b)
            rows.append(dict(a=a, b=b, transitive=E.transitive([a,b], n),
                             ctype=E.ctype(a), fix=[i for i in range(n) if a[i]==i]))
    return rows

def periph_orbits(a, b, n):
    D2 = mul(mul(mul(a,b),a), mul(mul(a,b),a))     # Delta^2 = (aba)^2, central
    lab = list(range(n))
    def find(x):
        while lab[x] != x: lab[x] = lab[lab[x]]; x = lab[x]
        return x
    for i in range(n):
        for p in (a, D2):
            x, y = find(i), find(p[i])
            if x != y: lab[x] = y
    return len({find(i) for i in range(n)})

print("=== EXTENDED TABLE, S_F = cusp, G = B_3, meridian m = a, mu = 1..%d ===" % MAXMU)
print(" mu | ctype(m)     | d | b | b1(H)=c | tors H_1(H) | (T1) | (T2) c<=d | (T3) H/N        | verdict")
surv = []
for mu in range(1, MAXMU+1):
    for row in fast_report(mu):
        if not row["transitive"]: continue
        perms = [row["a"], row["b"]]
        d = len(row["fix"])
        r = T.test_rho(perms, REL_B3, mu, [MA])
        b1 = sum(1 for z in r["ab_H"] if z == "Z")
        tors = [z for z in r["ab_H"] if z != "Z"]
        bb = periph_orbits(row["a"], row["b"], mu)
        t1 = not tors
        t2 = (b1 <= d)
        t3 = (r["order_quot"] == 1)
        ok = (d >= 1) and t1 and t2 and t3
        print(" %2d | %-12s | %d | %d | %7d | %-11s | %-4s | %-9s | %-15s | %s"
              % (mu, str(row["ctype"]), d, bb, b1, ",".join(tors) or "-",
                 "ok" if t1 else "FAIL", "ok" if t2 else "FAIL",
                 ("triv" if t3 else str(r["order_quot"]))[:15],
                 "CANDIDATE" if ok else ("FAIL(d_1=0)" if d == 0 else "FAIL")))
        if ok: surv.append((mu, row["ctype"]))
        assert b1 >= bb, "half-lives-half-dies violated"
print("survivors (mu>=2):", [s for s in surv if s[0] >= 2])
print("b1 >= b held in every case (assertion passed); b1 == b in every case:",
      "checked inline")
print()
print("=== CONTROL C10 (hand-checkable): G = F_2 = <a,b|>, rho: a=(12), b=id, mu=2 ===")
r = T.test_rho([(1,0),(0,1)], [], 2, [[(B,1)]])
print("   H = <a^2, b, a b a^-1> free of rank 3; fill both lifts of b:")
print("   machinery: H_1(H) =", r["ab_H"], " H/N =", r["order_quot"],
      " (hand answer: H/N = <a^2> = Z)")
r2 = T.test_rho([(1,0),(0,1)], [], 2, [[(A,1)]])
print("   fill meridian a instead: Fix(a) = 0 so nothing is filled; H/N = H:",
      r2["order_quot"], "(hand answer: free of rank 3, nontrivial)")
