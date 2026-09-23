# Exact check of the |x|=1 equivariant germ family (Lemma E):
#   w=u+c^q, q=g*p-1, P=c*w, Q=sum_k binom(g,k)(-1)^k w^(g-k) c^(qk)/(k(q+1)-g).
# Claims: Jac_{(u,c)}(P,Q)=kappa*u^g (kappa!=0), P,Q invariant under (u,c)->(eps u, eps^-1 c),
# restriction u=0 is (c^{gp}, S c^{gq}) with S!=0, only common zero is 0, and the fibre over a
# generic point has g*g*p points (independent path: resultant root count, no weights used).
import sympy as sp, random
u,c,E=sp.symbols('u c E')
def fam(g,p):
    q=g*p-1; w=u+c**q
    P=sp.expand(c*w)
    Q=sp.expand(sum(sp.binomial(g,k)*(-1)**k*w**(g-k)*c**(q*k)/sp.Integer(k*(q+1)-g) for k in range(g+1)))
    return P,Q,q
for g,p in [(2,2),(3,2),(6,2),(6,3),(4,2)]:
    P,Q,q=fam(g,p)
    J=sp.expand(sp.diff(P,u)*sp.diff(Q,c)-sp.diff(P,c)*sp.diff(Q,u))
    kap=sp.Poly(J,u,c).coeff_monomial(u**g); okJ=sp.expand(J-kap*u**g)==0 and kap!=0
    # invariance: substitute u->E u, c->E^-1 c with E^g=1 (reduce exponents mod g)
    def invar(F):
        return all(((m[0]-m[1])%g)==0 for m in sp.Poly(F,u,c).monoms())
    r0P=sp.expand(P.subs(u,0)); r0Q=sp.expand(Q.subs(u,0)); S=sp.Poly(r0Q,c).LC()
    okR= r0P==c**(g*p) and sp.expand(r0Q-S*c**(g*q))==0 and S!=0
    # finiteness: on c!=0 slice c=1 and u!=0 slice u=1, no common root
    f1=sp.gcd(sp.Poly(P.subs(c,1),u),sp.Poly(Q.subs(c,1),u)).degree()==0
    f2=sp.gcd(sp.Poly(P.subs(u,1),c),sp.Poly(Q.subs(u,1),c)).degree()==0
    # degree: eliminate u linearly (P-a is linear in u): u=(a-c^{q+1})/c; count roots of numerator in c
    a,b=sp.Rational(random.randint(2,50),7),sp.Rational(random.randint(2,50),11)
    num=sp.numer(sp.together(Q.subs(u,(a-c**(q+1))/c)-b))
    pn=sp.Poly(num,c); sq=sp.Poly(sp.quo(pn,sp.gcd(pn,pn.diff(c))),c)
    zero_c=pn.eval(0)==0
    print(f"g={g} p={p} q={q}: Jac=kappa*u^{g} {okJ} (kappa={kap}); invariant P,Q {invar(P)} {invar(Q)}; "
          f"restriction ok {okR} (S={S}); finite {f1 and f2}; fibre points={sq.degree()} (c=0 root:{zero_c}) "
          f"expected g^2 p={g*g*p}; d_s=g p={g*p}, e=g+1={g+1}, c_s={g*p-g-1}")
