# bb2 source chain in coordinates (f,u): toric rays (v(u),v(f)) from L_inf to E1=(3,-1), then M (free point
# lambda=f^3u=l0 on E1). P=f^2(f^3u-l0)^2, Q=f^3(f^3u-l0)^3, J=0. Two routes: support minimum and generic arc.
import sympy as sp, random
f,u,T,t=sp.symbols('f u T t'); l0=sp.Rational(2)
P=sp.expand(f**2*(f**3*u-l0)**2); Q=sp.expand(f**3*(f**3*u-l0)**3)
J=sp.expand(sp.diff(P,f)*sp.diff(Q,u)-sp.diff(P,u)*sp.diff(Q,f)); print('J=',J, ' P^3-Q^2=',sp.expand(P**3-Q**2))
def ordT(e):
    e=sp.expand(e); m=sp.Poly(sp.expand(e*T**200),T).monoms(); return min(k[0] for k in m)-200
random.seed(3)
for name,(pu,pf) in [('Linf',(-1,-1)),('F',(0,-1)),('D(1,-1)',(1,-1)),('D(2,-1)',(2,-1)),('E1',(3,-1))]:
    r1=[min(pu*m[1]+pf*m[0] for m in sp.Poly(g,f,u).monoms()) for g in (P,Q)]
    c1,c2=sp.Rational(random.randint(3,40),7),sp.Rational(random.randint(3,40),11)
    r2=[ordT(g.subs({u:c1*T**pu,f:c2*T**pf},simultaneous=True)) for g in (P,Q)]
    print(name,'a=',pu+pf,'v(P,Q) R1',r1,'R2',r2)
# M: f=1/t, lambda=f^3u=l0+t*w  => u=(l0+t*w)*t^3 ; generic w
w0=sp.Rational(5,3); sub={f:1/t,u:(l0+t*w0)*t**3}
print('M v(P,Q)=',[ordT(sp.together(g.subs(sub)).subs(t,T)) for g in (P,Q)],' (P,Q)|M:',[sp.simplify(g.subs({f:1/t,u:(l0+t*sp.Symbol('w'))*t**3})) for g in (P,Q)])
