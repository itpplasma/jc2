# Exact search for |x|=2 equivariant germs: action (u,c)->(eps u, eps^-2 c), g odd, e=g+2.
# P = c*(u^2 + B u c^q + A c^(2q)), q=(g p-1)/2 (p odd, here P(0,c)=A c^(2q+1)=A c^(g p)),
# Q = sum_a b_a u^a c^(g q - q a)  (weight g q, wt(u)=q, wt(c)=1); solve Jac(P,Q)=kappa u^(e-1).
import sympy as sp, sys, random
u,c,kap=sp.symbols('u c kappa')
def trial(g,p,A,B):
    e=g+2; q=(g*p-1)//2; assert 2*q+1==g*p
    P=sp.expand(c*(u**2+B*u*c**q+A*c**(2*q)))
    MQ=[(a,g*q-q*a) for a in range(g+1)]
    bs=sp.symbols('b0:%d'%len(MQ))
    Q=sum(b*u**a*c**bb for b,(a,bb) in zip(bs,MQ))
    J=sp.expand(sp.diff(P,u)*sp.diff(Q,c)-sp.diff(P,c)*sp.diff(Q,u)-kap*u**(e-1))
    eqs=sp.Poly(J,u,c).coeffs()+[bs[0]-1]      # normalize Q(0,c)=c^{gq}
    sol=sp.solve(eqs,list(bs)+[kap],dict=True)
    if not sol: return None
    s=sol[0]; Qs=sp.expand(Q.subs(s)); k=s[kap]
    inv=all(((m[0]-2*m[1])%g)==0 for F in (P,Qs) for m in sp.Poly(F,u,c).monoms())
    f1=sp.gcd(sp.Poly(P.subs(c,1),u),sp.Poly(Qs.subs(c,1),u)).degree()==0
    f2=sp.gcd(sp.Poly(P.subs(u,1),c),sp.Poly(Qs.subs(u,1),c)).degree()==0
    return P,Qs,k,inv,f1 and f2
g,p=int(sys.argv[1]),int(sys.argv[2])
for A,B in [(-1,0),(1,0),(2,3),(-3,1)]:
    r=trial(g,p,sp.Integer(A),sp.Integer(B))
    if r is None: print(f"g={g} p={p} A={A} B={B}: no solution"); continue
    P,Q,k,inv,fin=r
    print(f"g={g} p={p} A={A} B={B}: kappa={k} invariant={inv} finite={fin} "
          f"weights: deg_local=g*p*g*q/q -> d_s={g*p}, e={g+2}, c_s={g*p-g-2}")
    if len(sys.argv)>3: print(" P =",P); print(" Q =",sp.factor(Q))
