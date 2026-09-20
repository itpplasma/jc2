"""S03 step 4: controls + main (TOP) table for the cusp S_F = {x^2=y^3}."""
import importlib.util, itertools, math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
def load(name, fn):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
E = load("enum", "P-S03-monodromy-cusp-02-enumerate.py")
T = load("ngen", "P-S03-monodromy-cusp-03-normalgen.py")
mul, inv, pw, ctype = E.mul, E.inv, E.pw, E.ctype

A, B = 0, 1
REL_B3 = [[(A,1),(B,1),(A,1),(B,-1),(A,-1),(B,-1)]]      # aba = bab
MER = [(A,1)]                                            # meridian m = a

print("================ CONTROL C2: S_F a coordinate line, G = Z = <c> ================")
print("  (framework claim: transitive cover forces mu = 1)")
for mu in range(1, 5):
    perms = [tuple((i+1) % mu for i in range(mu))]        # c = mu-cycle
    r = T.test_rho(perms, [], mu, [[(0,1)]])
    print("   mu=%d  |Fix(m)|=%d  H=%s  H/N order=%s  verdict=%s"
          % (mu, r["fix"][0], r["ab_H"], r["order_quot"],
             "PASS" if r["order_quot"] == 1 else "FAIL"))

print()
print("================ CONTROL C1: S_F two transverse lines, G = Z^2 ================")
print("  (ledger R30 abelian-monodromy node: only mu = 1 survives)")
REL_Z2 = [[(A,1),(B,1),(A,-1),(B,-1)]]
for mu in range(1, 5):
    S = [tuple(p) for p in itertools.permutations(range(mu))]
    shown = 0
    for a in S:
        for b in S:
            if mul(a,b) != mul(b,a): continue
            if not E.transitive([a,b], mu): continue
            r = T.test_rho([a,b], REL_Z2, mu, [[(A,1)],[(B,1)]])
            v = "PASS" if r["order_quot"] == 1 else "FAIL"
            if shown < 3 or v == "PASS":
                print("   mu=%d a=%s b=%s Fix=(%d,%d) H=%s H/N=%s %s"
                      % (mu, a, b, r["fix"][0], r["fix"][1], r["ab_H"], r["order_quot"], v))
            shown += 1
    print("   mu=%d: %d transitive abelian rho examined" % (mu, shown))

print()
print("================ CONTROL C3/C4: cusp, mu = 1 and mu = 2 ================")
r = T.test_rho([tuple([0]), tuple([0])], REL_B3, 1, [MER])
print("   mu=1  H=G  H/N order=%s  (expect 1: <<a>>_G = G)" % r["order_quot"])
rows, _ = E.report(2)
for row in rows:
    if not row["transitive"]: continue
    r = T.test_rho([row["a"], row["b"]], REL_B3, 2, [MER])
    print("   mu=2  a=%s b=%s ctype(m)=%s |Fix|=%d  H=%s  H/N=%s  (negative control: expect nontrivial)"
          % (row["a"], row["b"], row["ctype"], r["fix"][0], r["ab_H"], r["order_quot"]))

print()
print("================ CONTROL C5 (mutation): fake meridian m' = b^-1 a ================")
rows, _ = E.report(3)
for row in rows:
    if not row["transitive"]: continue
    mp = [(B,-1),(A,1)]
    p = T.weval(mp, [row["a"], row["b"]]) if hasattr(T,'weval') else None
    fix = [i for i in range(3) if T.weval(mp, [row["a"], row["b"]])[i] == i]
    r0 = T.test_rho([row["a"], row["b"]], REL_B3, 3, [MER])
    r1 = T.test_rho([row["a"], row["b"]], REL_B3, 3, [mp]) if fix else None
    print("   mu=3 ctype(m)=%s true-meridian H/N=%s | fake m'=b^-1a Fix=%d H/N=%s"
          % (row["ctype"], r0["order_quot"], len(fix),
             r1["order_quot"] if r1 else "n/a (no fixed point)"))

print()
print("================ CONTROL C6 (mutation): corrupted relator abab^-1a^-1b ===========")
BAD = [[(A,1),(B,1),(A,1),(B,-1),(A,-1),(B,1)]]
cnt_ok = cnt_bad = 0
for mu in range(2, 6):
    S = [tuple(p) for p in itertools.permutations(range(mu))]
    for a in S:
        for b in S:
            good = mul(mul(a,b),a) == mul(mul(b,a),b)
            bad = T.weval(BAD[0], [a,b]) == tuple(range(mu))
            cnt_ok += good; cnt_bad += bad
    print("   mu=%d  #solutions true relator=%d   #solutions corrupted relator=%d"
          % (mu, cnt_ok, cnt_bad))
    cnt_ok = cnt_bad = 0

print()
print("================ CONTROL C7: independent RS implementation (sympy) =============")
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup, reidemeister_presentation
for mu in (2, 3):
    rows, _ = E.report(mu)
    for row in rows:
        if not row["transitive"]: continue
        r = T.test_rho([row["a"], row["b"]], REL_B3, mu, [MER])
        F, x, y = free_group("x y")
        G = FpGroup(F, [x*y*x*y**-1*x**-1*y**-1])
        # Schreier generators of H as words in F, from my transversal
        names, rels, fills, t, tau, sid, triv = T.rs([row["a"], row["b"]], REL_B3, mu, [])
        gs = []
        def w2f(w):
            z = F.identity
            for (g, e) in w: z = z * (x if g == 0 else y)**e
            return z
        for (p, g) in sid:
            tp = t[p]; q = (row["a"] if g == 0 else row["b"])[p]
            gs.append(w2f(tp + [(g, 1)] + T.winv(t[q])))
        pres = reidemeister_presentation(G, gs)
        print("   mu=%d ctype(m)=%s : my RS gens/rels = %d/%d, H_1(H) = %s ; sympy RS presentation gens/rels = %d/%d"
              % (mu, row["ctype"], r["ngen"], r["nrel"], r["ab_H"], len(pres[0]), len(pres[1])))
