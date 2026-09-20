"""S03 step 7: push the same table to mu = 9 and 10.
Optimisation: for each conjugacy-class representative u, look up all v with
v^3 = u^2 in a precomputed cube table, keep only the TRANSITIVE ones, and only
then reduce modulo the centraliser of u.  Same mathematics as step 2/6."""
import importlib.util, itertools, os, sys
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

def transitive_classes(n):
    S = [tuple(p) for p in itertools.permutations(range(n))]
    cube = {}
    for v in S: cube.setdefault(pw(v, 3), []).append(v)
    reps = {}
    for p in S: reps.setdefault(E.ctype(p), p)
    out = []
    for ct, u in sorted(reps.items()):
        vs = cube.get(pw(u, 2), [])
        good = []
        for v in vs:
            a = mul(inv(v), u); b = mul(inv(u), pw(v, 2))
            if E.transitive([a, b], n): good.append(v)
        if not good: continue
        cent = [g for g in S if mul(g, u) == mul(u, g)]
        cinv = [inv(g) for g in cent]
        rem = set(good)
        while rem:
            v = next(iter(rem))
            orb = {mul(mul(cinv[i], v), cent[i]) for i in range(len(cent))}
            rem -= orb
            a = mul(inv(v), u); b = mul(inv(u), pw(v, 2))
            assert mul(mul(a,b),a) == mul(mul(b,a),b)
            out.append((a, b))
    return out

for mu in [int(x) for x in sys.argv[1:]] or [9]:
    print("=== mu = %d ===" % mu)
    print(" ctype(m)          | d | b1(H)=c | tors H_1(H) | (T2) c<=d | (T3) H/N      | verdict")
    for (a, b) in transitive_classes(mu):
        d = sum(1 for i in range(mu) if a[i] == i)
        r = T.test_rho([a, b], REL_B3, mu, [MA])
        b1 = sum(1 for z in r["ab_H"] if z == "Z")
        tors = [z for z in r["ab_H"] if z != "Z"]
        t3 = (r["order_quot"] == 1)
        ok = d >= 1 and not tors and b1 <= d and t3
        print(" %-17s | %d | %7d | %-11s | %-9s | %-13s | %s"
              % (str(E.ctype(a)), d, b1, ",".join(tors) or "-",
                 "ok" if b1 <= d else "FAIL", ("triv" if t3 else str(r["order_quot"]))[:13],
                 "CANDIDATE" if ok else ("FAIL(d_1=0)" if d == 0 else "FAIL")))
