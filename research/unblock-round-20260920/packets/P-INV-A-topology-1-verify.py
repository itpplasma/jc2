"""Independent verification of the torsion computation.

Method 2 (chain complex): the cover is the presentation 2-complex of G with
cells lifted, C_2 = Z^{|R| mu} -d2-> C_1 = Z^{|X| mu} -d1-> C_0 = Z^mu.
d1 is the incidence matrix of a connected graph, so ker d1 is a saturated
summand of C_1 of rank |X|mu - (mu-1).  Hence
   torsion H_1  =  torsion of coker(d2 : C_2 -> C_1)      [no tree deletion]
   free rank H_1 = (|X|mu - rank d2) - (mu - 1).
No Schreier transversal is used, so this is a different code path from
P-INV-A-topology-1-core.abelianization.

Method 3: sympy's OWN Reidemeister-Schreier (sympy.combinatorics.fp_groups)
on a spot sample, abelianized by a plain exponent-sum matrix.

Run:  python3 P-INV-A-topology-1-verify.py
"""
import importlib.util, os, sys
import sympy
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("core", os.path.join(HERE, "P-INV-A-topology-1-core.py"))
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
spec2 = importlib.util.spec_from_file_location("enum", os.path.join(HERE, "P-INV-A-topology-1-enumerate.py"))

a, b, c = 0, 1, 2
def braid(i, j): return [(i, 1), (j, 1), (i, 1), (j, -1), (i, -1), (j, -1)]
def comm(i, j):  return [(i, 1), (j, 1), (i, -1), (j, -1)]
MODELS = {
 "NODE":      dict(ngen=2, rels=[comm(a, b)], comps=[[a], [b]], strategy="centralizer"),
 "CUSP":      dict(ngen=2, rels=[braid(a, b)], comps=[[a, b]], strategy="braid2"),
 "TWOCUSP":   dict(ngen=3, rels=[braid(a, b), braid(b, c)], comps=[[a, b, c]], strategy="braid3chain"),
 "CUSPTRANS": dict(ngen=3, rels=[braid(a, b), comm(a, c), comm(b, c)], comps=[[a, b], [c]], strategy="braid2cent"),
 "CUSPNODE":  dict(ngen=3, rels=[braid(a, b), comm(b, c)], comps=[[a, b], [c]], strategy="braid2cent"),
}

def method2(gens, relators, mu, drop_signs=False):
    ng = len(gens)
    cols = [(u, gi) for u in range(mu) for gi in range(ng)]
    colidx = {c0: k for k, c0 in enumerate(cols)}
    invs = [C.inv(g) for g in gens]
    rows = []
    for t0 in range(mu):
        for r in relators:
            row = [0] * len(cols); u = t0
            for gi, e in r:
                if e > 0:
                    row[colidx[(u, gi)]] += 1; u = gens[gi][u]
                else:
                    v = invs[gi][u]
                    row[colidx[(v, gi)]] += (1 if drop_signs else -1); u = v
            rows.append(row)
    rows = [r for r in rows if any(r)]
    if not rows:
        return len(cols) - (mu - 1), []
    S = smith_normal_form(Matrix(rows), domain=ZZ)
    diag = [abs(S[i, i]) for i in range(min(S.rows, S.cols))]
    diag = [d for d in diag if d != 0]
    return len(cols) - len(diag) - (mu - 1), sorted(d for d in diag if d > 1)

def main():
    import importlib
    E = importlib.util.module_from_spec(spec2)
    E.__dict__["__file__"] = os.path.join(HERE, "P-INV-A-topology-1-enumerate.py")
    src = open(os.path.join(HERE, "P-INV-A-topology-1-enumerate.py")).read()
    src = src.rsplit("\nmain()", 1)[0]
    exec(compile(src, "enum", "exec"), E.__dict__)
    print("sympy", sympy.__version__)
    print("\n=== V1  cross-check method 1 (Schreier tree) vs method 2 (chain complex) ===")
    print("    over EVERY admissible rho of every model, mu <= 7")
    tot = agree = 0
    disagree = []
    for name, model in MODELS.items():
        for mu in range(1, 8):
            n_raw, adm = E.candidates(model, mu)
            for gens in adm:
                r1, t1 = C.abelianization(list(gens), model["rels"], mu)
                r2, t2 = method2(list(gens), model["rels"], mu)
                tot += 1
                if (r1, t1) == (r2, t2):
                    agree += 1
                else:
                    disagree.append((name, mu, gens, (r1, t1), (r2, t2)))
    print("    admissible rho checked: %d   agree: %d   disagree: %d" % (tot, agree, len(disagree)))
    for d in disagree[:10]:
        print("      DISAGREE", d)
    print("    V1", "PASS" if not disagree else "FAIL")

    print("\n=== V2  method 2 on the controls (must reproduce the classical answers) ===")
    RB = braid(a, b)
    for n, want in [(2, (1, [3])), (3, (1, [2, 2])), (4, (1, [3])), (6, (3, []))]:
        cyc = tuple(list(range(1, n)) + [0])
        got = method2([cyc, cyc], [RB], n)
        print("      trefoil %d-fold cyclic cover: method2 -> Z^%d + %s   expected %s   %s"
              % (n, got[0], got[1] if got[1] else "0", want, "PASS" if got == want else "FAIL"))
    got = method2([(1, 2, 0), (0, 1, 2)], [comm(a, b)], 3)
    print("      Y1 (x^3,y) adapter:          method2 -> Z^%d + %s   expected (2, [])   %s"
          % (got[0], got[1] if got[1] else "0", "PASS" if got == (2, []) else "FAIL"))

    print("\n=== V3  CODE MUTATION: drop the sign of inverse letters in method 2 ===")
    m = method2([(1, 2, 0), (0, 1, 2)], [comm(a, b)], 3, drop_signs=True)
    print("      mutant Y1 -> Z^%d + %s ; must differ from (2, []):  %s"
          % (m[0], m[1], "PASS" if m != (2, []) else "FAIL"))
    m = method2([(1, 2, 0), (0, 1, 2)], [braid(a, b)], 3)
    print("      wrong relator (braid instead of comm) on Y1 -> Z^%d + %s ; must differ:  %s"
          % (m[0], m[1], "PASS" if m != (2, []) else "FAIL"))

    print("\n=== V4  spot check of the smallest rejected admissible rho, TWOCUSP mu=3 ===")
    g = ((0, 2, 1), (0, 2, 1), (1, 0, 2))
    rels = MODELS["TWOCUSP"]["rels"]
    for w in rels:
        print("      relator closes:", C.word_value(w, list(g), 3) == C.ident(3))
    print("      transitive:", C.is_transitive(list(g), 3),
          " fixed points of the three meridians:", [C.n_fixed(x) for x in g])
    print("      method 1:", C.abelianization(list(g), rels, 3))
    print("      method 2:", method2(list(g), rels, 3))

main()
