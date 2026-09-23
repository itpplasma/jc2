"""Exact Q-polynomial oracle; normalization and plane elimination are distinct routes."""
import sympy as s
x,y,w,b,e,u=s.symbols('x y w b e u')
f=y*y-x*(x+1)**2; g=(y-e)**2-(x-b)*(x+1+b/2)**2
A=b**3+b**2+4*e**2; B=b**3+2*b**2+8*e**2; T=(3*b+4)**3+108*e**2
h=s.expand(g.subs({x:w*w,y:w**3+w}))
assert s.factor(s.discriminant(h,w)+B**2*T/64)==0
assert s.factor(s.resultant(h,w*w+1,w)-A**2/16)==0
assert s.factor(f.subs({x:-1-b/2,y:e})-B/8)==0
# Independent plane intersection route: eliminate y and test repeated x roots.
r=s.factor(s.resultant(f,g,y)); print('plane resultant:',r)
assert s.factor(s.discriminant(r,x)+e**2*A**2*B**2*T/256)==0
print('independent plane discriminant = -e² A² B² T/256')
# Infinity: actual homogeneous equations, not their difference supplied by proof.
v1=u**3+2*u**5+5*u**7
v2=u**3+2*u**5+2*e*u**6+(5-b*(3*b+4)/4)*u**7
F=lambda v:v-u*(u+v)**2
G=lambda v:v*(1-e*v)**2-(u-b*v)*(u+(1+b/2)*v)**2
assert s.series(F(v1),u,0,8).removeO()==0
assert s.expand(s.series(G(v2),u,0,8).removeO())==0
print('infinity contacts: 3,3,6 when e!=0')
for bb in (0,-1,-2):
 assert all(z.subs({b:bb,e:2})!=0 for z in (A,B,T))
# Hostile A4 control must be outside Omega.
assert A.subs({b:-s.Rational(8,9),e:4*s.I/27})==0
assert T.subs({b:-s.Rational(8,9),e:4*s.I/27})==0
for z in (A,B,T): assert z.subs({b:s.Rational(1,3),e:s.Rational(2,5)})!=0
print('PASS: exact generic identities, anchor, artifacts, hostile control')
