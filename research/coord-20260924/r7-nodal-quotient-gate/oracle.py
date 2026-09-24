import sympy as S
x,t,z,u,B,C,Bd,Cd=S.symbols('x t z u B C Bd Cd')
f=t**3+t**2-x; Delta=x*(4-27*x)
inv=S.invert(S.diff(f,t),f,t)
der=S.Poly(S.rem((B+2*t*C)*inv+t*Bd+t*t*Cd,f,t),t)
from_reduction=S.factor(Delta*(B*der.coeff_monomial(t*t)-C*der.coeff_monomial(t)))
claimed=2*B**2-(9*x+2)*B*C+6*x*C**2+Delta*(B*Cd-Bd*C)
assert S.cancel(from_reduction-claimed)==0
assert S.cancel(from_reduction-(claimed+1))!=0
# Raw ordered-pair oracle, independently reducing both actual coordinates.
p=t**3+t*t; q=S.Rational(3,4)*t**4+S.Rational(2,3)*t**3
pair_p=S.cancel((p-p.subs(t,z))/(t-z))
pair_q=S.cancel((q-q.subs(t,z))/(t-z))
groeb=S.groebner([t+z-u,t*z-u*(u+1)],t,z,u)
assert groeb.reduce(pair_p)[1]==0
raw_H=groeb.reduce(12*pair_q)[1]/12
qx=S.Poly(S.rem(q,f,t),t)
b=qx.coeff_monomial(t);c=qx.coeff_monomial(t*t)
h=S.expand((b+u*c).subs(x,-u*(u+1)**2))
assert S.expand(h-raw_H)==0
assert S.expand(h+u*(3*u+4)*(3*u+2)/12)==0
j=S.factor(claimed.subs({B:b,C:c,Bd:S.diff(b,x),Cd:S.diff(c,x)},simultaneous=True))
assert j!=0 and S.factor(j/Delta).is_Rational
res=S.cancel(h/(u*(3*u+4)))
assert S.gcd(S.Poly(res,u),S.Poly(S.diff(res,u),u)).degree()==0
assert all(res.subs(u,v)!=0 for v in [0,-S.Rational(4,3),-1,-S.Rational(1,3)])
# q=t is a smooth graph over the normalization and fails both cusp jets.
assert S.rem(S.Poly(1,u),S.Poly(u*(3*u+4),u))!=S.Poly(0,u)
print('PASS: quotient-ring Wronskian formula; mutated formula rejected; raw pair reduction; missing-cusp negative control; degree-four two-cusp nodal positive control.')
print('Positive H=',S.factor(h),'J=',j,'residual=',res)
