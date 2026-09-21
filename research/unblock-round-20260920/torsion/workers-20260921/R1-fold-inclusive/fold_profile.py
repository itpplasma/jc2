# fold_profile.py "p(t)" "q(t)": exact singularity/critical profile of t -> (p,q) (sympy, QQ).
# Classifies every root of p' as BAD (q'=0 there; reports local p-degree m and delta) or FOLD
# (q'!=0; simple root of p' required), certifies finite birationality, ordinary nodes
# (squarefree residual of the collision resultant, coprime to p'), and distinct critical values.
import sys, sympy as sp
t, u, X = sp.symbols('t u X')
def profile(p, q):
    p = sp.sympify(p); q = sp.sympify(q)
    n, s = sp.degree(p, t), sp.degree(q, t)
    pp, qp = sp.diff(p, t), sp.diff(q, t)
    A = sp.cancel((p - p.subs(t, u)) / (t - u)); B = sp.cancel((q - q.subs(t, u)) / (t - u))
    birational = sp.gcd(sp.Poly(A, u), sp.Poly(B, u)).degree() == 0
    R = sp.Poly(sp.resultant(A, B, u), t)
    out = {"(n,s)": (n, s), "gcd(n,s)": int(sp.gcd(n, s)), "birational": birational}
    bad, fold, res = [], [], R
    for f, e in sp.factor_list(pp, t)[1]:
        fP = sp.Poly(f, t)
        if sp.rem(qp, f, t) == 0:                       # BAD: q' vanishes at these roots
            k = 0
            while True:
                qq, rr = sp.div(res, fP)
                if rr.is_zero: res = qq; k += 1
                else: break
            bad.append(dict(factor=str(f), deg=fP.degree(), m=e + 1, delta=sp.Rational(k, 2)))
        else:                                            # FOLD candidates
            fold.append(dict(factor=str(f), deg=fP.degree(), simple=(e == 1),
                             qprime_nonzero=sp.degree(sp.gcd(f, qp), t) == 0))
    out["bad"] = bad; out["fold"] = fold
    Nres = res
    out["residual_deg"] = Nres.degree()
    out["residual_squarefree"] = sp.discriminant(Nres.as_expr(), t) != 0 if Nres.degree() > 0 else True
    out["residual_coprime_p'"] = sp.degree(sp.gcd(Nres.as_expr(), pp), t) == 0
    out["N_nodes"] = Nres.degree() // 2
    out["delta_total"] = sum(b["deg"] * b["delta"] for b in bad) + out["N_nodes"]
    if out["gcd(n,s)"] == 1:
        out["delta_expected_(n-1)(s-1)/2"] = sp.Rational((n - 1) * (s - 1), 2)
    # distinct critical values: p'-roots and node roots
    cv = sp.sqf_part(sp.resultant(pp, p - X, t))
    nv = sp.sqf_part(sp.resultant(Nres.as_expr(), p - X, t)) if Nres.degree() > 0 else sp.Integer(1)
    ncrit = sp.degree(cv, X) + (sp.degree(nv, X) if Nres.degree() > 0 else 0)
    out["crit_values_pprime"] = int(sp.degree(cv, X)); out["crit_values_nodes"] = int(sp.degree(nv, X)) if Nres.degree() > 0 else 0
    out["distinct_crit_values"] = (sp.degree(sp.gcd(cv, nv), X) == 0) and (out["crit_values_nodes"] == out["N_nodes"]) and \
        (out["crit_values_pprime"] == sum(b["deg"] for b in bad) + sum(f["deg"] for f in fold))
    out["k_bad_points"] = sum(b["deg"] for b in bad); out["m_folds"] = sum(f["deg"] for f in fold)
    out["OK"] = birational and out["residual_squarefree"] and out["residual_coprime_p'"] and out["distinct_crit_values"] \
        and all(f["simple"] and f["qprime_nonzero"] for f in fold) and out["k_bad_points"] >= 1 and out["m_folds"] >= 1
    return out

if __name__ == '__main__':
    out = profile(sys.argv[1], sys.argv[2])
    print(f"p={sys.argv[1]}; q={sys.argv[2]}\n  {out}")
