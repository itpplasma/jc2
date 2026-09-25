"""Exact spot checks of the analytic all-d derivation; no pair-existence test."""
import sympy as S
s,v,z,kappa=S.symbols('s v z kappa')
for d in (4,5,7):
    p=2*d
    R=s**(d+1)*(s-1)**(d-1)
    A0=R**2
    Gf=-kappa*s**(d+2)*(s-1)**d
    # Original delayed equation, directly at first forced order.
    row=S.diff(A0,s)*(p-(d-1))*Gf-p*A0*S.diff(Gf,s)-2*kappa*R**3
    assert S.factor(row)==0
    # Parametrization and first primitive, without moving-coordinate inversion.
    sv=1/(1-v**d)
    Tv=sv**2*v**(d-1)
    assert S.cancel(Tv**d-R.subs(s,sv))==0
    assert S.cancel(S.diff(sv,v)/Tv-d)==0
    # Nonzero residue from an independent direct Laurent expansion in v.
    residue=S.residue(Tv*S.diff(sv,v),v,1)
    assert residue==S.Rational(d*d-1,6*d**3)
    assert residue!=0
    # Deliberately mutated G coefficient must fail the original equation.
    mutant=row+2*kappa*R**3
    assert S.factor(mutant)!=0
    print(f'd={d}: original forced row, parameterization, residue, mutant PASS')
# The Laurent inverse coefficients follow directly from implicit inversion.
a,b,c,p=S.symbols('a b c p',nonzero=True)
x=S.symbols('x')
l1=(p-1)*a*a/(2*p*p)-b/p
l2=-(c+(2/p-1)*a*b+(2/p-1)*(2/p-2)*a**3/6)/p
# Normalize T=1; t=x/z. Equation t^p*A(z)=1, z=x/t.
t=1-a*x/p+l1*x*x+l2*x**3
zz=S.series(x/t,x,0,4).removeO()
res=S.series(t**p*(1+a*zz+b*zz**2+c*zz**3),x,0,4).removeO()-1
assert S.simplify(S.expand(res))==0
print('general symbolic inverse through L2 PASS')
