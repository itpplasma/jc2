"""Exact calibration of the eliminant budget; universal proofs are in result.md."""
import sympy as s
x,y,U,V,z,t,w=s.symbols('x y U V z t w')
for a in [1,2,3,5]:
    P=x*(x**a*y-1); Q=x**a*y-1
    H=U**a*z-V**a*(V+1)
    J=s.det(s.Matrix([[s.diff(P,x),s.diff(P,y)],[s.diff(Q,x),s.diff(Q,y)]]))
    assert s.expand(H.subs({U:P,V:Q,z:y}))==0
    assert s.expand(J-x**a*Q)==0
    Res=s.resultant(P-U,Q-V,x)
    assert s.cancel(Res/H.subs(z,y)) == (-1)**a*y**a
    HU=s.diff(H,U).subs({U:P,V:Q,z:y})
    Hz=s.diff(H,z).subs({U:P,V:Q,z:y})
    assert s.expand(J*HU-s.diff(Q,x)*Hz)==0
    assert s.expand(HU-s.diff(Q,x)*Hz)!=0
    d=max(s.degree(P,x),s.degree(Q,x))
    assert d==a+1 and s.degree(H.subs(z,0),V)==a+1
    print('sharp non-Keller family',a,'degree',d,'raw resultant content',s.factor(Res/H.subs(z,y)))
# Positive Keller oracle: triangular automorphism, primitive eliminant.
P=x*x+y; Q=-x
H=z-U+V*V
assert s.expand(H.subs({U:P,V:Q,z:y}))==0
assert s.det(s.Matrix([[s.diff(P,x),s.diff(P,y)],[s.diff(Q,x),s.diff(Q,y)]]))==1
assert s.expand(s.diff(H,U).subs({U:P,V:Q,z:y})-s.diff(Q,x)*s.diff(H,z).subs({U:P,V:Q,z:y}))==0
assert s.expand(s.diff(H,V).subs({U:P,V:Q,z:y})+s.diff(P,x)*s.diff(H,z).subs({U:P,V:Q,z:y}))==0
print('Keller automorphism: d=d0=2; H0=V^2-U; no missing-prime terms')
# Mutated primitive-coordinate claim: restriction is two-to-one without Keller.
P=x*x; Q=y
assert s.degree(P,x)==2 and s.degree(z-V,U)==0
print('mutation x^2,y: horizontal degree 2; implicit degree 1; J=2x')
# Actual m9 boundary-polynomial lift, not a Keller pair.
D=x**3*y**2; T=x*y
E=x**5*y**3-x*x*y
A=x**4*y**2-x-x**9*y**5+2*x**6*y**3-x**3*y
B=x**11*y**6-3*x**8*y**4-x**9*y**5+3*x**5*y**2+2*x**6*y**3-x**3*y-x*x
u0=A+B+E; u1=B
P=s.Poly(u0**2+u1**2+E,x,y).as_expr()
Q=s.Poly(u0**3-s.Rational(3,4)*u0+u1**3+s.Rational(3,4)*u1,x,y).as_expr()
P0=s.expand(P.subs(y,0)); Q0=s.expand(Q.subs(y,0))
assert s.gcd(s.diff(P0,x),s.diff(Q0,x))==1
J00=s.diff(P,x).subs({x:0,y:0})*s.diff(Q,y).subs({x:0,y:0})-s.diff(P,y).subs({x:0,y:0})*s.diff(Q,x).subs({x:0,y:0})
d=max(s.degree(P,x),s.degree(Q,x)); d0=max(s.degree(P0,x),s.degree(Q0,x))
assert d>=18+d0 and J00==0
for c in [0,1]:
    Di=1+c*t+t*t*w
    xs=Di/t**2; ys=t**3/Di
    pairs=[s.cancel(f.subs({x:xs,y:ys})).subs(t,0) for f in [E,A,B]]
    expect=[0,w,0] if c==0 else [1,-1-w,w]
    assert all(s.expand(f-g)==0 for f,g in zip(pairs,expect))
print('m9 boundary lift: d=',d,'d0=',d0,'required floor=',18+d0,'J(origin)=',J00)
print('all exact checks passed; no universal statement inferred from finite checks')
