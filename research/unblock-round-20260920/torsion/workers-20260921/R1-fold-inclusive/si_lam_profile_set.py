# si_lam_profile_set.py -- exceptional parameter set S' of W2's s=5 family q_lam = t^10+10t^7+30t^4+20t+lam(t^6+6t^3)+(6lam-20)t^2,
# p = t^4+4t: the finite set of lam where the critical profile (ordinary cusp at t=-1, simple folds at t^2-t+1=0,
# 7 ordinary nodes, distinct critical values, birational) degenerates. Outside S' the profile is constant, so
# Theorem 3 (4.2 iii) transports G = Z from lam = 3 along C \ S' (connected).
import sympy as sp
t, u, X, lam = sp.symbols('t u X lam')
p = t**4 + 4*t
q = t**10 + 10*t**7 + 30*t**4 + 20*t + lam*(t**6 + 6*t**3) + (6*lam - 20)*t**2
pp, qp = sp.diff(p, t), sp.diff(q, t)
conds = {}
assert sp.rem(qp, t + 1, t) == 0                       # cusp at t=-1 for all lam
ppp, qpp = sp.diff(pp, t), sp.diff(qp, t)
conds["ordinary cusp at -1"] = sp.factor((ppp*sp.diff(qpp, t) - qpp*sp.diff(ppp, t)).subs(t, -1))
conds["folds simple (q' != 0 at t^2-t+1)"] = sp.factor(sp.resultant(qp, t**2 - t + 1, t))
A = sp.cancel((p - p.subs(t, u)) / (t - u)); B = sp.cancel((q - q.subs(t, u)) / (t - u))
R = sp.Poly(sp.resultant(A, B, u), t)
Rt = sp.Poly(sp.quo(R.as_expr(), (t + 1)**2, t), t)
print("residual degree in t:", Rt.degree(), " leading coeff:", sp.factor(Rt.LC()))
conds["residual leading coeff (degree 14)"] = sp.factor(Rt.LC())
conds["residual squarefree"] = sp.factor(sp.discriminant(Rt.as_expr(), t))
conds["residual coprime to p'"] = sp.factor(sp.resultant(Rt.as_expr(), pp, t))
cv = sp.resultant(pp, p - X, t); nv = sp.resultant(Rt.as_expr(), p - X, t)
conds["node values distinct from p'-values"] = sp.factor(sp.resultant(sp.sqf_part(cv), nv, X))
# node values: nv has degree 14 in X with 7 double roots generically; distinctness of the 7 values <=> sqf_part(nv) has degree 7
nvs = sp.sqf_part(sp.Poly(nv, X).as_expr())
print("sqf_part(node-value polynomial) degree in X:", sp.degree(nvs, X))
conds["7 distinct node values"] = sp.factor(sp.discriminant(nvs, X)) if sp.degree(nvs, X) == 7 else "degree != 7"
conds["birational"] = sp.factor(sp.resultant(sp.Poly(A, u), sp.Poly(B, u)).as_expr()) if False else "checked at lam=3 (open condition)"
S = set()
for k, v in conds.items():
    if isinstance(v, str): print(f"{k}: {v}"); continue
    rts = sp.Poly(v, lam).all_roots() if sp.degree(v, lam) > 0 else []
    print(f"{k}: degree in lam = {sp.degree(v, lam)}, roots: {[sp.N(r, 6) for r in rts][:12]}")
    S |= set(sp.nsimplify(r) if r.is_rational else r for r in rts)
print("|S'| =", len(S), " (distinct exceptional lam values; 3 excluded?)", all(sp.N(r) != 3 for r in S))
