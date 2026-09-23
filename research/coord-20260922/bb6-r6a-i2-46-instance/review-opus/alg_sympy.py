# Reviewer oracle (sympy, not Sage/Singular): normal form, implicit equation, discriminant pattern.
import sympy as sp, random, sys
t,x,y,s,m,k = sp.symbols('t x y s m k')
# 1. normal form from the branch conditions (own derivation): p'=4(t^2-st+m)(t+s), q' cofactor solved
a,b,c = sp.symbols('a b c')
qp = sp.expand((t**2-s*t+m)*(6*t**3+a*t**2+b*t+c))
sol = sp.solve([qp.coeff(t,4), qp.coeff(t,3)], [a,b])   # q_5=q_4=0
print("cofactor:", sol)
p = sp.integrate(sp.expand(4*(t**2-s*t+m)*(t+s)), t)
q = sp.integrate(qp.subs(sol).subs(c,k), t)
print("p =", sp.expand(p)); print("q =", sp.expand(q))
Epolys = [l.strip() for l in open('../check_E.out').read().split('\n')[1:14]]
def pattern(sv,mv,kv):
    P = sp.expand(p.subs({s:sv,m:mv,k:kv})); Q = sp.expand(q.subs({s:sv,m:mv,k:kv}))
    F = sp.resultant(P-x, Q-y, t)
    Fp = sp.Poly(F, y); D = sp.Poly(sp.discriminant(Fp.as_expr(), y), x)
    fl = sp.factor_list(D.as_expr())
    return Fp.LC(), D.degree(), sorted((sp.Poly(f,x).degree(), e) for f,e in fl[1]), sum(sp.Poly(f,x).degree() for f,e in fl[1])
for smp in [(1,3,5),(2,-1,7),(0,-1,3)]:
    print(smp, pattern(*[sp.Rational(v) for v in smp]))
