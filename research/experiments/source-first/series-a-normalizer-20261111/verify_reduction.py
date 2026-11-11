# Symbolic check of the reduction of the cubic/quadratic Jacobian system to (I),(II).
# Given arbitrary polynomials U,V,beta (beta(0)=0) and constants a,b,alpha1 build P,Q and
# check  J_{r,w}(P,Q) - kappa*j(w)  =  explicit combination of the defects of (I),(II).
import sympy as sp
r,w,a,b,al=sp.symbols('r w a b alpha1')
n=2
be=sum(sp.Symbol('be%d'%i)*r**i for i in range(1,n+1))
U=1+sum(sp.Symbol('u%d'%i)*r**i for i in range(1,2*n+2))
V=1+sum(sp.Symbol('v%d'%i)*r**i for i in range(1,2*n+1))
kap=-a*b
B=sp.integrate(sp.expand(be/r),(r,0,r))           # B' = beta/r, B(0)=0
A2=r*(al+2*a*B)
A1=a*U
C0=-b*sp.integrate(V,(r,0,r))
A0p=sp.expand((A2*sp.diff(C0,r)+a*b*be*(2*r*be**2+1))/(b*r))   # (E4), polynomial since A2(0)=beta(0)=0
A0=sp.integrate(A0p,(r,0,r))
P=a*r*w**3+A2*w**2+A1*w+A0
Q=b*r*w**2+C0
J=sp.expand(sp.diff(P,r)*sp.diff(Q,w)-sp.diff(P,w)*sp.diff(Q,r))
j=sp.expand(r*(w-be)**4+(w-be)**2-1)
D=sp.Poly(sp.expand(J-kap*j),w)
dI=sp.expand(U*V-(1-be**2-r*be**4))
dII=sp.expand(2*r*sp.diff(U,r)-U+3*r*V+6*r*be**2+1)
print('coefficients of w^k in J - kappa*j:')
for k in range(5):
    c=sp.expand(D.coeff_monomial(w**k))
    print(k, 'zero' if c==0 else ('= a*b*dI' if sp.expand(c-a*b*dI)==0 else ('= a*b*dII' if sp.expand(c-a*b*dII)==0 else ('= -a*b*dII' if sp.expand(c+a*b*dII)==0 else ('= -a*b*dI' if sp.expand(c+a*b*dI)==0 else 'OTHER')))))
# back to v = w - beta: P,Q polynomial in (r,v); membership data
v=sp.symbols('v')
Pv=sp.Poly(sp.expand(P.subs(w,v+be)),v); Qv=sp.Poly(sp.expand(Q.subs(w,v+be)),v)
A3v,A2v,A1v,A0v=[sp.expand(Pv.coeff_monomial(v**k)) for k in (3,2,1,0)]
B2v,B1v,B0v=[sp.expand(Qv.coeff_monomial(v**k)) for k in (2,1,0)]
print('A3(0),A2(0),B2(0),B1(0):',[e.subs(r,0) for e in (A3v,A2v,B2v,B1v)], ' A3\'(0)-A1(0):', sp.simplify(sp.diff(A3v,r).subs(r,0)-A1v.subs(r,0)))
