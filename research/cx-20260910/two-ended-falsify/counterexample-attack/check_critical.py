"""Independent direct-gradient replay in exact quotient rings."""
import json
import sympy as s

x,y=s.symbols('x y')
records=[]
for a,p,F in [(1,2,y**3+y),(2,2,y**3-y),(1,6,y**3+y),
              (2,6,y**3+y),(1,3,(y-1)**3*(y+2)**2),(2,2,y**4)]:
    D=s.diff(F,y); G=y*D-F
    E=s.Poly((p*a)**a*F**a*G**(a*(p-1))+D**(a*p-1),y)
    valid=E
    while True:
        bad=s.gcd(valid,s.Poly(D,y))
        if bad.degree()==0: break
        valid=valid.exquo(bad)
    assert valid.degree()>0
    # Independently differentiate the ORIGINAL P before substitution.
    P=(y+x**a*F)**p+x
    K=p*a*F*G**(p-1)/D**p
    for gradient in [s.diff(P,x),s.diff(P,y)]:
        numerator,denominator=s.cancel(gradient.subs(x,K)).as_numer_denom()
        assert s.rem(numerator,valid.as_expr(),y)==0
        assert s.gcd(s.Poly(denominator,y),valid).degree()==0
    distinct=s.Poly(F,y).sqf_part().degree()
    assert valid.degree()==s.degree(F,y)+(a*p-1)*distinct
    records.append({'a':a,'p':p,'F':str(F),'valid_root_multiplicity':valid.degree()})
print(json.dumps({'passed':True,'direct_gradient_reconstructions':records},indent=2))
