# gen_fold_curves.py -- deterministic search for fold curves: p with rational critical points r_1..r_{n-1},
# q' = prod_{i<=k}(t - r_i) * A(t) with small integer A (deg s-1-k), so that the first k critical points are
# ordinary cusps (A(r_i) != 0) and the others simple folds; accept when fold_profile.profile(...)["OK"].
import sys, itertools, sympy as sp
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fold_profile import profile
t = sp.symbols('t')
specs = [  # (name, n, s, k, roots of p')
    ("F34", 3, 4, 1, [1, -1]), ("F35", 3, 5, 1, [1, -1]), ("F37", 3, 7, 1, [1, -1]),
    ("F45", 4, 5, 2, [1, -1, 2]), ("F45b", 4, 5, 1, [1, -1, 2]),
    ("F47", 4, 7, 2, [1, -1, 2]), ("F56", 5, 6, 2, [1, -1, 2, -2]), ("F56b", 5, 6, 3, [1, -1, 2, -2]),
]
want = sys.argv[1:] if len(sys.argv) > 1 else [s[0] for s in specs]
for name, n, s, k, roots in specs:
    if name not in want: continue
    pp = sp.expand(sp.prod([t - r for r in roots]))
    p = sp.integrate(pp, t); p = sp.expand(p * sp.lcm([sp.fraction(c)[1] for c in sp.Poly(p, t).all_coeffs()]))
    dA = s - 1 - k
    found = None
    for coeffs in itertools.product([1, 2, -1, 3, -2, 0], repeat=dA):
        A = t**dA + sum(c * t**i for i, c in enumerate(coeffs))
        if any(A.subs(t, r) == 0 for r in roots): continue
        qp = sp.expand(sp.prod([t - r for r in roots[:k]]) * A)
        q = sp.integrate(qp, t); q = sp.expand(q * sp.lcm([sp.fraction(c)[1] for c in sp.Poly(q, t).all_coeffs()]))
        out = profile(p, q)
        if out["OK"] and all(b["delta"] == 1 and b["m"] == 2 for b in out["bad"]):
            found = (p, q, out); break
    if found:
        p, q, out = found
        print(f"{name} (n,s)=({n},{s}) k={k}: p = {p}; q = {q}\n   bad={out['bad']} folds={out['m_folds']} N={out['N_nodes']} distinct_cv={out['distinct_crit_values']} delta_total={out['delta_total']}")
    else:
        print(f"{name}: none found")
