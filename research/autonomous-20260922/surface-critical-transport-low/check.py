#!/usr/bin/env python3
"""Exact ambient-gradient oracle; QQ, variables x,y,z, grevlex, no localization."""
import json
from pathlib import Path
import sympy as s
x,y,z=s.symbols('x y z')
R=x*x*y-z*z+1
X=2*x*z; Z=2*z*z-1
F0=y*y+x*(z+1)
F=s.expand((y+2*Z*X**3+X**8)**2+X*(Z+X**5+1))
normal=lambda f:s.rem(s.expand(f),z*z-1-x*x*y,z)
def critical_basis(f):
    f=normal(f)
    dr=[s.diff(R,t) for t in (x,y,z)]
    df=[s.diff(f,t) for t in (x,y,z)]
    minors=[dr[i]*df[j]-dr[j]*df[i] for i,j in [(0,1),(0,2),(1,2)]]
    return list(s.groebner([R]+minors,x,y,z,order='grevlex'))
results={}
for name,f,want_empty in [('candidate',F,True),('coordinate_positive',x,True),('seed_negative',F0,False),('delete_shear_mutation',y*y+X*(Z+1),False),('reverse_shear_mutation',(y-2*Z*X**3+X**8)**2+X*(Z-X**5+1),False)]:
    basis=critical_basis(f); empty=basis==[1]
    assert empty==want_empty,(name,basis)
    results[name]={'critical_ideal_unit':empty,'basis':[str(g) for g in basis]}
N=normal(F); L=s.expand(F.subs(y,(z*z-1)/x**2));H=s.expand(x**4*L)
assert H.is_polynomial(x,z) and H.subs(x,0)==(z*z-1)**2
assert s.degree(H,z)==16 and s.Poly(H,z).LC()==65536*x**20
assert s.degree(N,y)==8 and s.expand(N).coeff(y,8)==65536*x**32
assert N.subs({x:0,z:1})==y*y and N.subs({x:0,z:-1})==y*y
# AS would make every nonconstant z coefficient proportional over C.
assert s.expand(L).coeff(z,16)==65536*x**16
assert s.expand(L).coeff(z,13)==16384*x**11
assert s.diff(s.cancel(s.expand(L).coeff(z,16)/s.expand(L).coeff(z,13)),x)!=0
results['guard_data']={'minimal_denominator':4,'z_degree':16,'leading':'65536*x**20','H_at_zero':str(s.factor(H.subs(x,0))),'normal_y_degree':8,'normal_top':'65536*x**32','retained_degrees':[2,2],'AS_coefficient_ratio':'4*x**5'}
out=Path(__file__).parent
(out/'results.json').write_text(json.dumps(results,indent=2)+'\n')
(out/'expansions.txt').write_text('F ambient = '+str(F)+'\n\nF normal = '+str(N)+'\n\nF Laurent = '+str(L)+'\n')
print('PASS: candidate and coordinate have unit ambient critical ideals; seed and two mutations have proper ideals; exact guard data saved.')
