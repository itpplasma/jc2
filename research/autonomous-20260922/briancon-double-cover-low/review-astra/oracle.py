"""Independent Newton leading-equation oracle over Q(U), no numerical jets."""
import json
import sympy as s
p, X, U, t, c = s.symbols('p X U t c')
F = 3*U*X**2+(8*p**2-4*p-1)*X-3*p**3*(p-1)
# Roots over p=0: one has valuation 3, the other is a unit.
assert s.expand(F.subs(X,c*p**3)).coeff(p,3)==3-c
assert s.factor(F.subs(p,0))==X*(3*U*X-1)
# Roots over p=1: the zero is simple, the other is a unit.
assert s.expand(F.subs({p:1+t,X:c*t})).coeff(t,1)==3*c-3
assert s.factor(F.subs(p,1))==3*X*(U*X+1)
# Infinity has precisely two distinct nonzero leading roots, X~c/t^2.
lead=s.cancel(t**4*F.subs({p:1/t,X:c/t**2})).subs(t,0)
assert lead==3*U*c**2+8*c-3
assert s.discriminant(lead,c)==64+36*U
assert lead.subs(c,0)==-3
# Wrong old missing-point valuation 1 is rejected at its initial equation.
assert s.expand(F.subs(X,c*p)).coeff(p,1)==-c
# x^2=X: odd places branch; old volume has order zero everywhere.
old=[('P',3,True),('R',1,False),('I+',-2,True),('I-',-2,True)]
rows=[]
for name,v,missing in old:
    e=2 if v%2 else 1
    vx=e*v//2
    va=e-1-vx
    rows.append(dict(point=name,multiplicity=2//e,ramification=e,x=vx,alpha=va,missing=missing))
assert sum(r['multiplicity'] for r in rows if r['missing'])==5
assert sum(r['multiplicity']*r['alpha'] for r in rows)==2
assert [r['alpha'] for r in rows]==[-2,0,1,1]
print(json.dumps({'status':'PASS','infinity_initial_equation':str(lead),'valuations':rows,'mutation_rejected':'order-one zero at P'},indent=2))
