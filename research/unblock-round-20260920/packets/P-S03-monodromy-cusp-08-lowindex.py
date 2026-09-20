"""S03 step 8: CONTROL C11 -- fully independent enumeration.
sympy's low_index_subgroups (Sims' algorithm on the FpGroup <x,y|xyxy^-1x^-1y^-1>)
enumerates the conjugacy classes of subgroups of index <= 9 directly, i.e. the
transitive actions up to conjugation, without ever touching S_mu.  Its coset
tables are converted to permutations and the SAME (T1)/(T2)/(T3) test is rerun.
Both the class counts and the verdicts must agree with steps 2/6/7."""
import importlib.util, os
from collections import Counter
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup, low_index_subgroups
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("ngen", os.path.join(HERE, "P-S03-monodromy-cusp-03-normalgen.py"))
T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
A, B = 0, 1
REL_B3 = [[(A,1),(B,1),(A,1),(B,-1),(A,-1),(B,-1)]]
MA = [(A,1)]
def ctype(p):
    n = len(p); seen = [False]*n; out = []
    for i in range(n):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]: seen[j] = True; j = p[j]; l += 1
            out.append(l)
    return tuple(sorted(out, reverse=True))

F, x, y = free_group("x y")
G = FpGroup(F, [x*y*x*y**-1*x**-1*y**-1])
L = low_index_subgroups(G, 9)
print("alphabet order:", G.free_group.generators, "-> coset-table columns [x, x^-1, y, y^-1]")
print("class counts by index:", sorted(Counter(len(c.table) for c in L).items()))
print()
print(" mu | ctype(m)       | d | b1(H)=c | tors H_1(H) | (T2) | (T3) H/N        | verdict")
cand = []
for c in sorted(L, key=lambda c: len(c.table)):
    n = len(c.table)
    a = tuple(row[0] for row in c.table); b = tuple(row[2] for row in c.table)
    assert sorted(a) == list(range(n)) and sorted(b) == list(range(n))
    r = T.test_rho([a, b], REL_B3, n, [MA])
    d = sum(1 for i in range(n) if a[i] == i)
    b1 = sum(1 for z in r["ab_H"] if z == "Z"); tors = [z for z in r["ab_H"] if z != "Z"]
    t3 = (r["order_quot"] == 1)
    ok = d >= 1 and not tors and b1 <= d and t3
    print(" %2d | %-14s | %d | %7d | %-11s | %-4s | %-15s | %s"
          % (n, str(ctype(a)), d, b1, ",".join(tors) or "-",
             "ok" if b1 <= d else "FAIL", ("triv" if t3 else str(r["order_quot"]))[:15],
             "CANDIDATE" if ok else ("FAIL(d_1=0)" if d == 0 else "FAIL")))
    if ok: cand.append(n)
print("CANDIDATES:", cand)
