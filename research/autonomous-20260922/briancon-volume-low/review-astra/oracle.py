import sympy as z
import json
from pathlib import Path
x,y,P,U=z.symbols('x y P U')
s=x*y+1
p=x*s+1
u=z.expand(p*p*(s*s+y)-z.Rational(5,3)*p*s-s/3)
# Independent elimination using p=x^2*y+x+1, not the author's s-quadratic.
eliminated=z.factor((u-U).subs(y,(P-x-1)/x**2))
B=8*P**2-4*P-1
Q=3*U*x*x+B*x-3*P**3*(P-1)
assert z.cancel(eliminated+Q/(3*x*x))==0
D=z.discriminant(Q,x)
assert z.expand(D-(B*B+36*U*P**3*(P-1)))==0
assert z.factor(z.discriminant(D,P))==-559872*U**2*(9*U+16)**2
# The root-coordinate gives w=6Ux+B independently.
wsource=z.expand(6*u*x+B.subs(P,p))
bracket=z.diff(u,x)*z.diff(p,y)-z.diff(u,y)*z.diff(p,x)
assert z.expand(3*bracket+wsource)==0
assert z.expand(3*bracket-wsource)!=0
# Exceptional source points and nonvanishing differential from original source.
for a,b in [(0,U+1),(-1/U,U),(1/(3*U),-3*U*(3*U+1))]:
 assert z.cancel(u.subs({x:a,y:b},simultaneous=True)-U)==0
 assert any(z.cancel(z.diff(u,v).subs({x:a,y:b},simultaneous=True))!=0 for v in [x,y])
# Degree oracle uses original source polynomials, including leading terms.
h=z.expand(6*p*p*s-8*p+4)
assert [z.Poly(f,x,y).total_degree() for f in [z.Integer(1),p,h,u]]==[0,3,8,10]
result={'status':'PASS','independent_elimination':str(eliminated),'root_coordinate':'w=6Ux+B','checks':'source elimination, discriminant, original volume sign, all exceptional retained points smooth, saturation degrees'}
Path(__file__).with_name('oracle-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
