# Exact stratification of D=(t^2+a,t^3+bt^2+ct+d) against C={y^2=x^3}; good-locus test of bb5 samples.
from sympy import symbols, expand, Poly, discriminant, Rational as Q, sqrt
a,b,c,d,t=symbols('a b c d t')
h=expand((t**3+b*t**2+c*t+d)**2-(t**2+a)**3)
P=Poly(h,t); print('coeffs t^5..t^0:',[P.coeff_monomial(t**k) for k in range(5,-1,-1)])
print('b=0,c=3a/2 -> t^2 coeff:', expand(h.subs({b:0,c:Q(3,2)*a})).coeff(t,2))
# node of D: x(s)=x(-s) and y(s)=y(-s) with s^2=-c: point (a-c, d-b*c)
s=symbols('s'); print('y(s)-y(-s)=',expand((s**3+b*s**2+c*s+d)-(-s**3+b*s**2-c*s+d)))
S={'S5n':[(1,1,2,3)],'S5c':[(1,1,0,3),(1,2,0,3)],'S4c':[(1,0,0,2),(1,0,0,3)],'S4n':[(1,0,2,3),(0,0,1,1)],
   'S3n':[(2,0,3,1),(1,0,Q(3,2),1),(2,0,3,5),(-1,0,Q(-3,2),2),(3,0,Q(9,2),-1)]}
for k,L in S.items():
  for p in L:
    sub=dict(zip((a,b,c,d),p)); hh=Poly(h.subs(sub),t)
    node_on_C = (p[2]!=0) and ((p[3]-p[1]*p[2])**2==(p[0]-p[2])**3)
    print(k,p,'deg',hh.degree(),'disc!=0',discriminant(hh)!=0,'node_on_C',node_on_C,'cusp',p[2]==0)
