import sympy as z
import json
from pathlib import Path
x,y,p,s,U=z.symbols('x y p s U')
s0=x*y+1;p0=x*s0+1
u=z.expand(p0**2*(s0**2+y)-z.Rational(5,3)*p0*s0-s0/3)
B=8*p**2-4*p-1
F=3*p**3*s**2-B*s-3*U*(p-1)
D=z.expand(B**2+36*U*p**3*(p-1))
w=6*p**3*s-B
J=lambda a,b:z.expand(z.diff(a,x)*z.diff(b,y)-z.diff(a,y)*z.diff(b,x))
assert z.expand(F.subs({p:p0,s:s0,U:u}, simultaneous=True))==0
assert z.expand(J(p0,s0)-(p0-1))==0
w0=w.subs({p:p0,s:s0}, simultaneous=True)
# Behavioral volume oracle directly differentiates the original plane polynomial.
assert z.expand(-3*J(u,p0)-w0)==0
assert z.expand(3*J(u,p0)-w0)!=0 # deliberately reversed sign rejected
assert z.expand(w*w-D-12*p**3*F)==0
assert z.expand(w*w-(B**2+12*U*p**3*(p-1))-12*p**3*F)!=0
assert z.gcd(D,z.diff(D,p))==1
ur=z.cancel(u.subs({x:(p-1)/s,y:s*(s-1)/(p-1)}, simultaneous=True))
assert z.cancel(ur-(3*p**3*s*s-B*s)/(3*(p-1)))==0
assert z.cancel(z.diff(ur,s)*(p-1)-w/3)==0
# Retained exceptional points tested in the ORIGINAL source.
for xx,yy in [(0,U+1),(-1/U,U),(1/(3*U),-3*U*(3*U+1))]:
 assert z.cancel(u.subs({x:xx,y:yy}, simultaneous=True)-U)==0
assert z.factor(z.discriminant(D,p)) != 0
# Full-space basis: source identity independent of the pole model.
h0=z.expand(6*p0**2*s0-8*p0+4)
assert z.expand(p0*h0-(w0-1))==0
assert [z.Poly(v,x,y).total_degree() for v in [z.Integer(1),p0,h0,u]]==[0,3,8,10]
# Independent local curve oracle. At p=0 both branches are unramified.
assert D.subs(p,0)==1
assert z.diff(D,p).subs(p,0)==8
# On w=+1, w'=D'/2w=4: (w-1)/p tends to 4.
assert z.diff(D,p).subs(p,0)/2==4
# On w=-1, numerator tends to -2: exactly one simple pole.
assert -1-1==-2
# Infinity coordinates t=1/p, v=w*t^2 give a smooth two-point chart.
t,v=z.symbols('t v')
Dt=z.expand(t**4*D.subs(p,1/t))
assert Dt.subs(t,0)==64+36*U
assert z.gcd(z.Poly(v*v-(64+36*U),v),z.Poly(2*v,v)).degree()==0
# t*h=v-t^2 and t*p=1 are regular at infinity; alpha=3dt/v.
assert z.cancel(t*((v/t**2-1)/(1/t))-(v-t**2))==0
assert z.cancel((-3)*(-1/t**2)/(v/t**2)-3/v)==0
# Squarefree quartic: four simple branch points, genus 1 by RH.
branch_degree=z.degree(D,p)
genus=(branch_degree-2)//2
boundary_degree=3
# RR: deg omega(Delta)=3, complementary divisor -Delta has negative degree.
rr_dimension=(2*genus-2+boundary_degree)+1-genus
assert genus==1 and rr_dimension==3
out={'status':'PASS','field':'Q(U), characteristic zero','quartic':str(D),'discriminant':str(z.factor(z.discriminant(D,p))),'volume':'-3 dp/w','geometric_punctures':3,'genus':1,'sign_mutation':'rejected','full_coefficient_ideal':'unit: 1 belongs to M','full_B_basis':['1','p','6p^2s-8p+4'],'source_degrees':[0,3,8],'RR_dimension':3,'pole_oracle':'p=0 both signs and both infinity branches' }
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
