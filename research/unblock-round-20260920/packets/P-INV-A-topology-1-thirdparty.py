"""Method 3: sympy's OWN Reidemeister-Schreier (sympy.combinatorics.fp_groups),
applied to the load-bearing rejections.  Independent of both of my code paths.
Run:  python3 P-INV-A-topology-1-thirdparty.py
"""
import importlib.util, os
import sympy
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup, reidemeister_presentation
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("core", os.path.join(HERE, "P-INV-A-topology-1-core.py"))
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
print("sympy", sympy.__version__)

def schreier_words(gens, mu):
    """Coset-representative WORDS (lists of (gen,exp)) and the Schreier generator words."""
    reps = {0: []}
    queue = [0]
    invs = [C.inv(g) for g in gens]
    while queue:
        u = queue.pop(0)
        for gi, g in enumerate(gens):
            w = g[u]
            if w not in reps:
                reps[w] = reps[u] + [(gi, 1)]; queue.append(w)
            v = invs[gi][u]
            if v not in reps:
                reps[v] = reps[u] + [(gi, -1)]; queue.append(v)
    def invw(w): return [(gi, -e) for gi, e in reversed(w)]
    sgens = []
    for u in range(mu):
        for gi, g in enumerate(gens):
            w = reps[u] + [(gi, 1)] + invw(reps[g[u]])
            sgens.append(w)
    return reps, sgens

def abelianize_presentation(gens_syms, rels):
    """Exponent-sum matrix of a presentation, then SNF."""
    idx = {g.array_form[0][0]: k for k, g in enumerate(gens_syms)}
    rows = []
    for r in rels:
        row = [0] * len(gens_syms)
        for sym, e in r.array_form:
            row[idx[sym]] += e
        rows.append(row)
    rows = [r for r in rows if any(r)]
    if not rows:
        return len(gens_syms), []
    S = smith_normal_form(Matrix(rows), domain=ZZ)
    d = [abs(S[i, i]) for i in range(min(S.rows, S.cols))]
    d = [x for x in d if x != 0]
    return len(gens_syms) - len(d), sorted(x for x in d if x > 1)

CASES = [
 ("Y1 (x^3,y) adapter, G=Z^2, mu=3",      2, "comm", [(1, 2, 0), (0, 1, 2)], 3, (2, [])),
 ("trefoil 3-fold cyclic cover, mu=3",    2, "braid", [(1, 2, 0), (1, 2, 0)], 3, (1, [2, 2])),
 ("CUSP mu=6, cycle type (5,1)  [REJECTED]", 2, "braid",
      [(0, 2, 3, 4, 5, 1), (1, 4, 2, 0, 5, 3)], 6, (2, [2])),
 ("CUSP mu=4, cycle type (3,1)  [kept]",  2, "braid",
      [(0, 2, 3, 1), (1, 3, 2, 0)], 4, (2, [])),
]
F, A, B = free_group("A B")
REL = {"comm": A * B * A**-1 * B**-1, "braid": A * B * A * B**-1 * A**-1 * B**-1}
for name, ng, relkey, gens, mu, expect in CASES:
    G = FpGroup(F, [REL[relkey]])
    reps, sg = schreier_words(gens, mu)
    def to_word(w):
        out = F.identity
        for gi, e in w:
            out = out * ([A, B][gi] ** e)
        return out
    Hgens = [to_word(w) for w in sg]
    Hgens = [h for h in Hgens if h != F.identity]
    pres = reidemeister_presentation(G, Hgens)
    r3, t3 = abelianize_presentation(list(pres[0]), list(pres[1]))
    r1, t1 = C.abelianization(list(gens), [[(0, 1), (1, 1), (0, -1), (1, -1)]] if relkey == "comm"
                              else [[(0, 1), (1, 1), (0, 1), (1, -1), (0, -1), (1, -1)]], mu)
    ok = (r3, t3) == (r1, t1) == expect
    print("%-42s sympy-RS: Z^%d + %s | mine: Z^%d + %s | expected %s | %s"
          % (name, r3, t3, r1, t1, expect, "PASS" if ok else "FAIL"))
