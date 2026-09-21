# check_generic.py "p" "q" -- certify membership in U_{n,s}: (U1) disc p' != 0, (U2) ordinary cusps, (U3) R = p'^2 R~ with R~
# squarefree of degree (n-1)(s-3) and coprime to p', (U4) n-1+N distinct critical values; also gcd(n,s)=1 and no-fold.
import sys, sympy as sp
t, u, X = sp.symbols('t u X')
p = sp.sympify(sys.argv[1]); q = sp.sympify(sys.argv[2])
n, s = sp.degree(p, t), sp.degree(q, t); N = (n-1)*(s-3)//2
pp, qp = sp.diff(p, t), sp.diff(q, t)
out = {"(n,s)": (n, s), "gcd": sp.gcd(n, s), "no-fold": sp.rem(qp, pp, t) == 0, "U1": sp.discriminant(pp, t) != 0}
ppp, qpp = sp.diff(pp, t), sp.diff(qp, t)
out["U2"] = sp.resultant(pp, ppp*sp.diff(qpp, t) - qpp*sp.diff(ppp, t), t) != 0
A = sp.cancel((p - p.subs(t, u)) / (t - u)); B = sp.cancel((q - q.subs(t, u)) / (t - u))
R = sp.Poly(sp.resultant(A, B, u), t); pl = sp.Poly(pp, t)
qq, rr = sp.div(R, pl**2)
out["U3"] = rr.is_zero and qq.degree() == 2*N and sp.discriminant(qq.as_expr(), t) != 0 and sp.degree(sp.gcd(qq.as_expr(), pp), t) == 0
res = qq.as_expr()
cv = sp.resultant(pp, p - X, t); nv = sp.resultant(res, p - X, t)
out["U4"] = sp.discriminant(cv, X) != 0 and sp.resultant(cv, nv, X) != 0 and sp.degree(sp.sqf_part(nv), X) == N
out["member of U_{n,s}"] = all(out[k] for k in ["U1", "U2", "U3", "U4", "no-fold"]) and out["gcd"] == 1
print(f"p={p}; q={q}: {out}")
