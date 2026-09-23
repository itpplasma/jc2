# Reviewer oracle (sympy, not Sage/Singular). (A) odd-coefficient ideal of the
# involution condition, derived by hand: translation a forced to 0 by the t^3
# coefficient of p(a+u); then p,q even. (B) behavioural: F(x0,y)=Res_t(p-x0,q-y)
# (target y rescaled by 6 to clear denominators) over GF(P) is a square (map degree 2) or squarefree (birational) at random points.
import random
from sympy import symbols, Poly, groebner, expand, resultant, GF, gcd, factor_list, Rational
s,m,k,a,t,u,y = symbols('s m k a t u y')
def pq(S,M,K,T):
    return (T**4+(2*M-2*S**2)*T**2+4*S*M*T,
            T**6+(4*S*M-2*S**3+K/Rational(3))*T**3+(3*S**2*M-3*M**2-S*K/Rational(2))*T**2+M*K*T)
p,q = pq(s,m,k,a+u)
cp = Poly(expand(p),u); print("(A) p(a+u) coeff u^3:", cp.coeff_monomial(u**3))
p0,q0 = pq(s,m,k,t)
odd = [c for f in (p0,q0) for (e,),c in Poly(expand(f),t).terms() if e%2==1]
print("(A) odd coeffs at a=0:", odd)
Gb = groebner(odd, k,m,s, order='lex'); print("(A) groebner:", list(Gb.exprs))
P = 10007; random.seed(7)
def sqcheck(S,M,K):
    # returns 'square' if Res_t(p-x0,q-y) mod P is a square of a squarefree quadratic, 'sqfree' if squarefree
    x0 = random.randrange(P)
    pp,qq = pq(S,M,K,t)
    R = Poly(resultant(Poly(expand(pp-x0),t), Poly(expand(6*qq-y),t)), y, modulus=P)
    g = R.gcd(R.diff(y))
    return 'sqfree' if g.degree()==0 else ('square' if g.degree()==2 and (g**2).monic()==R.monic() else 'other deg%d'%g.degree())
r = lambda: random.randrange(1,P)
out = {'generic':[], 'id12':[], 'c0':[], 's0':[], 'origin':[]}
for _ in range(8):
    out['generic'].append(sqcheck(r(),r(),r()))
    S_,M_ = r(),r(); out['id12'].append(sqcheck(S_,M_,6*S_*(S_**2+M_)))
    S_ = r(); out['c0'].append(sqcheck(S_,0,6*S_**3))
    out['s0'].append(sqcheck(0,r(),0))
out['origin'].append(sqcheck(0,0,0))
for kk,v in out.items(): print("(B)",kk,v)
