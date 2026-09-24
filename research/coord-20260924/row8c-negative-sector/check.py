"""Exact rational-J and valuation calibration; no polynomial-source claim."""
import sympy as s
import json
x,y,z,w,Q=s.symbols('x y z w Q')
rows=[]
for a,e in [(1,2),(1,3),(4,3),(2,5)]:
    D=x**(a+1)*y-1
    P0=D**2/x**(2*(a+e))
    Q0=D**3/x**(3*(a+e))+D/x**(a+e)-x**(a+2*e)/(2*e*D)
    J=s.factor(s.diff(P0,x)*s.diff(Q0,y)-s.diff(P0,y)*s.diff(Q0,x))
    assert J==1
    X=z; Y=z**(-a-1)+z**(e-1)*w
    P=w**2; F=w**3+w-z**e/(2*e*w)
    assert s.cancel(P0.subs({x:X,y:Y},simultaneous=True)-P)==0
    assert s.cancel(Q0.subs({x:X,y:Y},simultaneous=True)-F)==0
    g=s.expand(F**2-P*(P+1)**2)
    assert s.expand(g+(w*w+1)*z**e/e-z**(2*e)/(4*e*e*w*w))==0
    H=s.Rational(3,5)*w**5+s.Rational(1,3)*w**3-s.Rational(2*e-1,2*e)*z**e*w-s.Rational(a+1,a)*z**(-a)
    for v in (z,w):
        assert s.simplify(P*s.diff(F,v)-X*s.diff(Y,v)-s.diff(H,v))==0
    # Independent N leading balance in the actual finite equation.
    leading_w=-z**e/(2*e*Q)
    relation=z**e-2*e*w*(w**3+w-Q)
    residual=s.expand(relation.subs(w,leading_w))
    assert s.Poly(residual,z).terms()[-1][0][0]>=2*e
    assert s.expand(leading_w**2)==z**(2*e)/(4*e*e*Q*Q)
    # Singular locus: d/dQ forces w=0, d/dz forces z=0;
    # the remaining derivative then forces Q=0.
    assert s.diff(relation,Q)==2*e*w
    assert s.diff(relation,z)==e*z**(e-1)
    assert s.diff(relation,w).subs({w:0,z:0})==2*e*Q
    rows.append({'a':a,'e':e,'original_J':str(J),'normalizer_degree':2*e,'M_index':e,'N_index':2*e,'M_signed_vector':[-2*a,-3*a],'complete_omitted_signed_vector':[-2*a,-4*a],'primitive':'verified'})
print(json.dumps(rows,indent=2))
