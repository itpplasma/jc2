"""Exact falsifier probes; finite corroboration, not proof of universality."""
import json
import sympy as S

f, u, x, y = S.symbols('f u x y')
def du(h):
    return int(S.Poly(S.expand(h), u).degree())
def jac(a,b):
    return S.expand(S.diff(a,f)*S.diff(b,u)-S.diff(a,u)*S.diff(b,f))

autos = [
    ('identity', f, u),
    ('exchange', u, f),
    ('translation', u+3, f-2),
    ('zero_q_shear', u+f**3+2*f, f-2),
    ('zero_p_shear', f+3, u+f**2),
    ('two_positive', f+u**2, u+(f+u**2)**2),
    ('positive_affine', f+u+2, 2*f+3*u-1),
]
rectangles = [
    (2,3,x**2*y**3+(y**2+2*y+3)*x**2+x*y**3+7),
    (1,2,x*y**2-4*x*y+4*x+y+1),
    (3,2,x**3*y**2-6*x**3*y+9*x**3+x**2*y+2),
]
records=[]
for name,A,B in autos:
    j=jac(A,B)
    assert j != 0 and not j.free_symbols
    p,q=du(A),du(B)
    for a,b,R in rectangles:
        actual=du(R.subs({x:A,y:B}, simultaneous=True))
        predicted=a*p+b*q
        assert actual==predicted
        records.append(dict(automorphism=name,corner=[a,b],weights=[p,q],actual=actual))
# Deliberately remove transcendence/invertibility: a top column can disappear.
R=x**2*y**3+x
mutant=du(R.subs({x:u,y:0}, simultaneous=True))
assert mutant==1 and mutant!=2
print(json.dumps({'status':'PASS','cases':len(records),'records':records,
                  'nonautomorphism_mutant':{'actual':mutant,'false_prediction':2}},indent=2))
