"""S03 step 5: the main (TOP) table for S_F = {x^2 = y^3}, mu = 1..7,
plus control C8 (meridian b instead of a: verdicts must agree) and
control C9 (corrupted relator: verdict table must change)."""
import importlib.util, itertools, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
def load(name, fn):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
E = load("enum", "P-S03-monodromy-cusp-02-enumerate.py")
T = load("ngen", "P-S03-monodromy-cusp-03-normalgen.py")
A, B = 0, 1
REL_B3 = [[(A,1),(B,1),(A,1),(B,-1),(A,-1),(B,-1)]]
MA = [(A,1)]; MB = [(B,1)]

def table(relators, mer, tag):
    print("  mu | ctype(m)      | d=|Fix| | b1(H) | H_1(H)             | H/N                  | verdict")
    surv = []
    for mu in range(1, 8):
        rows, _ = E.report(mu)
        for row in rows:
            if not row["transitive"]: continue
            perms = [row["a"], row["b"]]
            fixm = [i for i in range(mu) if T.weval(mer, perms)[i] == i]
            r = T.test_rho(perms, relators, mu, [mer])
            b1 = sum(1 for z in r["ab_H"] if z == "Z")
            ok = (r["order_quot"] == 1)
            verd = "PASS (candidate)" if ok else "FAIL"
            if not fixm: verd += " [no fixed sheet: d_1=0 already illegal]"
            print("  %2d | %-13s | %7d | %5d | %-18s | %-20s | %s"
                  % (mu, str(E.ctype(T.weval(mer, perms))), len(fixm), b1,
                     ",".join(r["ab_H"]) or "1", str(r["order_quot"]), verd))
            if ok and fixm: surv.append((mu, row))
    print("  -> survivors with d_1 >= 1 and trivial quotient: %d" % len(surv))
    return surv

print("================ MAIN TABLE (TOP) test, meridian m = a ================")
s_a = table(REL_B3, MA, "a")
print()
print("================ CONTROL C8: same test with meridian m = b (conjugate of a) ====")
s_b = table(REL_B3, MB, "b")
print("  C8 agreement:", "OK identical survivor count" if len(s_a) == len(s_b) else "*** MISMATCH ***")
print()
print("================ CONTROL C9 (mutation): corrupted relator a b a b^-1 a^-1 b ====")
BAD = [[(A,1),(B,1),(A,1),(B,-1),(A,-1),(B,1)]]
print("  mu | ctype(m) | d=|Fix| | H_1(H) | H/N | verdict")
nbad = 0
for mu in range(1, 6):
    S = [tuple(p) for p in itertools.permutations(range(mu))]
    for a in S:
        for b in S:
            if T.weval(BAD[0], [a, b]) != tuple(range(mu)): continue
            if not E.transitive([a, b], mu): continue
            fixm = [i for i in range(mu) if a[i] == i]
            if not fixm: continue
            r = T.test_rho([a, b], BAD, mu, [MA])
            if r["order_quot"] == 1:
                nbad += 1
                if nbad <= 6:
                    print("  %2d | %-8s | %7d | %-10s | %s | PASS"
                          % (mu, str(E.ctype(a)), len(fixm), ",".join(r["ab_H"]) or "1", str(r["order_quot"])))
print("  corrupted-relator PASSes found (mu<=5): %d  -- true relator gave %d over mu<=7"
      % (nbad, len(s_a)))
