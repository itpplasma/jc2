# Reviewer oracle 1 (sympy, no Sage): Pol(w^j) by exact binomial series, bad-point system,
# gcd, squarefree/irreducible implicit equation, singularity count via delta invariant.
from sympy import symbols, Rational, binomial, expand, Poly, gcd, solve, resultant, factor_list, diff, sqrt, I, simplify, nsimplify
t, T, x, y, a3, a1 = symbols('t T x y a3 a1')
p = t**4 + 4*t
def polw(j, N=40):
    # w^j = t^(2j) (1+4 t^-3)^(j/2) = sum_k binom(j/2,k) 4^k t^(2j-3k); keep exponents >=1
    return sum(binomial(Rational(j,2), k)*4**k*t**(2*j-3*k) for k in range(N) if 2*j-3*k >= 1)
def resid(j, N=40):  # coefficient of t^-1 in w^j
    return sum(binomial(Rational(j,2), k)*4**k for k in range(N) if 2*j-3*k == -1)
P5, P3, P1 = [expand(polw(j)) for j in (5,3,1)]
print("P5", P5, "| P3", P3, "| P1", P1)
qg = P5 + a3*P3 + a1*P1
r = Poly(diff(qg, t), t).rem(Poly(t**2 - t + 1, t))
sol = solve(r.coeffs(), [a3, a1], dict=True); print("solutions", sol)
q = expand(qg.subs(sol[0])); print("q", q)
print("gcd(p',q')", gcd(diff(p,t), diff(q,t)), " q'(-1) =", diff(q,t).subs(t,-1))
print("nu1 = [t^-1](w^5+a3 w^3+a1 w) =", resid(5)+sol[0][a3]*resid(3)+sol[0][a1]*resid(1))
# s=3 check: q = P3 + b t^2, q' at t^3=-1
b = symbols('b'); r3 = Poly(diff(P3 + b*t**2, t), t).rem(Poly(t**3+1, t)); print("s=3 q' mod t^3+1:", r3.as_expr())
F = resultant(p.subs(t,T) - x, q.subs(t,T) - y, T)
FP = Poly(F, x, y); print("deg_x", Poly(F,x).degree(), "deg_y", Poly(F,y).degree(), "LC_y", Poly(F,y).LC())
fl = factor_list(F); print("factor_list over Q: #factors", len(fl[1]), "mult", [m for _, m in fl[1]])
# delta invariant: genus 0 curve of degree 10 would have (9*8)/2=36 delta total incl infinity;
# affine singular points: solve F=Fx=Fy=0 via parametrization: double points = Res of divided differences
from sympy import div
A = div(Poly(p.subs(t,T)-p, T, t), Poly(T-t, T, t))[0]; B = div(Poly(q.subs(t,T)-q, T, t), Poly(T-t, T, t))[0]
A = Poly(A.as_expr(), T); B = Poly(B.as_expr(), T)
R = resultant(A, B); fr = factor_list(Poly(R, t)); print("Res divided diff:", [(Poly(f,t).degree(), m) for f, m in fr[1]])
