"""Controls for the Reidemeister-Schreier / Fox / SNF machinery.
Run:  python3 P-INV-A-topology-1-controls.py
"""
import importlib.util, os, sys
import sympy
from sympy import Poly, symbols, resultant, ZZ
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("core", os.path.join(HERE, "P-INV-A-topology-1-core.py"))
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

A, B = 0, 1
REL_COMM_AB = [(A, 1), (B, 1), (A, -1), (B, -1)]
REL_BRAID_AB = [(A, 1), (B, 1), (A, 1), (B, -1), (A, -1), (B, -1)]

print("sympy", sympy.__version__)
ok = True
def check(name, got, want):
    global ok
    good = (got == want); ok = ok and good
    print(("PASS " if good else "FAIL ") + name + ": got " + str(got) + "  expected " + str(want))

print("\n=== C1  structural control: free group F_n, Nielsen-Schreier rank mu(n-1)+1 ===")
for mu in range(1, 7):
    for n in (2, 3):
        gens = [tuple(list(range(1, mu)) + [0])] + [C.ident(mu)] * (n - 1)
        r, t = C.abelianization(gens, [], mu)
        check("F_%d index %d" % (n, mu), (r, t), (mu * (n - 1) + 1, []))

print("\n=== C2  positive control: Y1 adapter (x^3,y); target complement (C^*)^2 ===")
print("G = pi_1((C^*)^2) = Z^2 = <a,b|[a,b]>, rho(a)=(0 1 2), rho(b)=id, H = <a^3,b>.")
gens = [(1, 2, 0), (0, 1, 2)]
print("transitive:", C.is_transitive(gens, 3))
check("Y1 (x^3,y) cover H_1", C.abelianization(gens, [REL_COMM_AB], 3), (2, []))

print("\n=== C3  positive control: every finite-index subgroup of Z^2 is Z^2 ===")
bad = 0; cnt = 0
for mu in range(1, 8):
    P = C.all_perms(mu)
    for a in P:
        for b in C.centralizer(a, P):
            if not C.is_transitive([a, b], mu):
                continue
            cnt += 1
            if C.abelianization([a, b], [REL_COMM_AB], mu) != (2, []):
                bad += 1; print("  UNEXPECTED", mu, a, b)
print("  transitive rho: Z^2 -> S_mu checked for mu <= 7:", cnt)
check("all give H_1 = Z^2 torsion free", bad, 0)

print("\n=== C4  literature control: n-fold cyclic covers of the trefoil group B_3 ===")
print("G = B_3 = <a,b|aba=bab> = pi_1(C^2 - {x^2=y^3}) = pi_1(S^3 - trefoil).")
print("rho(a) = rho(b) = n-cycle (the cyclic cover; d_1 = 0, INADMISSIBLE by (E2)).")
print("Classical (trefoil is fibred, Alexander module Z[t^+-]/(Delta), Delta = t^2-t+1):")
print("  H_1(X_n) = Z (+) Z[t]/(Delta, t^n - 1) = Z (+) coker(C^n - I) on Z^2,")
print("  C = companion matrix of Delta.  Computed below by a SECOND, independent route")
print("  (module theory + SNF) and compared with the Fox/Reidemeister-Schreier answer.")
from sympy import Matrix, eye
from sympy.matrices.normalforms import smith_normal_form as snf
Cm = Matrix([[0, -1], [1, 1]])          # t^2 = t - 1
for n in range(2, 9):
    cyc = tuple(list(range(1, n)) + [0])
    g = [cyc, cyc]
    assert C.word_value(REL_BRAID_AB, g, n) == C.ident(n)
    r, tor = C.abelianization(g, [REL_BRAID_AB], n)
    M = Cm**n - eye(2)
    S = snf(M, domain=ZZ)
    d = [abs(S[i, i]) for i in range(2)]
    exp_r = 1 + sum(1 for x in d if x == 0)
    exp_tor = sorted(x for x in d if x > 1)
    check("n=%d  cyclic cover" % n, (r, tor), (exp_r, exp_tor))
print("  n=3 gives Z + (Z/2)^2: exactly the predicted mutation-control value.")

print("\n=== C5  CODE MUTATION 1: do not kill the Schreier-tree generators ===")
def mutant_no_tree(gens, relators, mu):
    cols = [(u, gi) for u in range(mu) for gi in range(len(gens))]
    colidx = {c: k for k, c in enumerate(cols)}
    invs = [C.inv(g) for g in gens]
    rows = []
    for t0 in range(mu):
        for r in relators:
            row = [0] * len(cols); u = t0
            for gi, e in r:
                if e > 0:
                    row[colidx[(u, gi)]] += 1; u = gens[gi][u]
                else:
                    v = invs[gi][u]; row[colidx[(v, gi)]] -= 1; u = v
            rows.append(row)
    from sympy import Matrix
    from sympy.matrices.normalforms import smith_normal_form
    rows = [r for r in rows if any(r)]
    S = smith_normal_form(Matrix(rows), domain=ZZ)
    diag = [abs(S[i, i]) for i in range(min(S.rows, S.cols))]
    diag = [d for d in diag if d != 0]
    return len(cols) - len(diag), sorted(d for d in diag if d > 1)
mv = mutant_no_tree([(1, 2, 0), (0, 1, 2)], [REL_COMM_AB], 3)
print("  mutant Y1 answer:", mv)
check("mutation 1 breaks the Y1 control", mv != (2, []), True)

print("\n=== C6  CODE MUTATION 2: ignore the sign of inverse letters ===")
def mutant_signs(gens, relators, mu):
    tree = C.schreier_tree(gens, mu)
    cols = [(u, gi) for u in range(mu) for gi in range(len(gens)) if (u, gi) not in tree]
    colidx = {c: k for k, c in enumerate(cols)}
    invs = [C.inv(g) for g in gens]
    rows = []
    for t0 in range(mu):
        for r in relators:
            row = [0] * len(cols); u = t0
            for gi, e in r:
                if e > 0:
                    if (u, gi) in colidx: row[colidx[(u, gi)]] += 1
                    u = gens[gi][u]
                else:
                    v = invs[gi][u]
                    if (v, gi) in colidx: row[colidx[(v, gi)]] += 1    # sign dropped
                    u = v
            rows.append(row)
    from sympy import Matrix
    from sympy.matrices.normalforms import smith_normal_form
    rows = [r for r in rows if any(r)]
    if not rows: return len(cols), []
    S = smith_normal_form(Matrix(rows), domain=ZZ)
    diag = [abs(S[i, i]) for i in range(min(S.rows, S.cols))]
    diag = [d for d in diag if d != 0]
    return len(cols) - len(diag), sorted(d for d in diag if d > 1)
mv2 = mutant_signs([(1, 2, 0), (0, 1, 2)], [REL_COMM_AB], 3)
print("  mutant Y1 answer:", mv2)
check("mutation 2 breaks the Y1 control", mv2 != (2, []), True)

print("\n" + ("ALL CONTROLS PASS" if ok else "SOME CONTROL FAILED"))
sys.exit(0 if ok else 1)
