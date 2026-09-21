# profile.py "p(t)" "q(t)": exact singularity profile of t -> (p,q) (sympy).
# Checks: finite birational (gcd of divided differences), no-fold (p' | q'),
# ordinary cusps at roots of p' (p''q'''-q''p''' != 0, p'' != 0), remaining
# collisions = ordinary nodes (collision resultant squarefree away from p'^2).
import sys, sympy as sp
t, u = sp.symbols('t u')
p = sp.sympify(sys.argv[1]); q = sp.sympify(sys.argv[2])
n, s = sp.degree(p, t), sp.degree(q, t)
A = sp.cancel((p - p.subs(t, u)) / (t - u)); B = sp.cancel((q - q.subs(t, u)) / (t - u))
R = sp.factor(sp.resultant(A, B, u))
pp, qp = sp.diff(p, t), sp.diff(q, t)
nofold = sp.rem(qp, pp, t) == 0
print(f"p={p}, q={q}, (n,s)=({n},{s}), gcd={sp.gcd(n,s)}, no-fold={nofold}, A0=q'/p'={sp.factor(sp.quo(qp,pp,t)) if nofold else None}")
print("collision resultant Res_u(A,B) =", R)
ppp, qpp = sp.diff(pp, t), sp.diff(qp, t)
cuspcond = sp.factor(sp.resultant(pp, ppp*sp.diff(qpp,t) - qpp*sp.diff(ppp,t), t))
print("p' squarefree:", sp.discriminant(pp, t) != 0, " Res(p', p''q'''-q''p''') =", cuspcond, " (nonzero => all p'-critical points are ordinary cusps)")
# residual factor after removing p'^2
Rpoly = sp.Poly(sp.resultant(A, B, u), t); pl = sp.Poly(pp, t)
res = Rpoly
k = 0
while res.degree() >= pl.degree():
    qq, rr = sp.div(res, pl)
    if rr.is_zero: res = qq; k += 1
    else: break
print(f"p'^{k} divides resultant; residual degree {res.degree()} (=2*nodes if squarefree), residual squarefree: {sp.discriminant(res.as_expr(), t) != 0}, gcd(residual,p')={sp.gcd(res.as_expr(), pp)}")
print("birational (gcd_u(A,B)=1):", sp.gcd(sp.Poly(A, u), sp.Poly(B, u)).degree() == 0)
