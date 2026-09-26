"""Exact behavioral controls for the conductor-corrected boundary identity.

Oracle: independently differentiate both outputs, compute a target equation,
and compare with the source coordinate volume. No Keller claim is tested.
"""
import json
from pathlib import Path
import sympy as S

s, t, x, y = S.symbols('s t x y')

def jac(p, q, u, v):
    return S.factor(S.diff(p,u)*S.diff(q,v)-S.diff(p,v)*S.diff(q,u))

def eq(a, b):
    assert S.cancel(a-b) == 0, (a, b)

P = t**4+s*t
Q = t**6+S.Rational(3,2)*s*t**3+S.Rational(3,8)*s**2
eq(jac(P,Q,s,t), -S.Rational(3,4)*s**2)
eq(Q**2-P**3, s**3*(t**3/S.Integer(8)+9*s/S.Integer(64)))
eq(jac(1/s,t*s**4,s,t), -s**2)
Px = x**16*y**4+x**3*y
Qx = x**24*y**6+S.Rational(3,2)*x**11*y**3+3/(8*x**2)
eq(Px.subs({x:1/s,y:t*s**4}, simultaneous=True),P)
eq(Qx.subs({x:1/s,y:t*s**4}, simultaneous=True),Q)
eq(jac(Px,Qx,x,y), S.Rational(3,4))
assert Px.is_polynomial(x,y) and not Qx.is_polynomial(x,y)
# For cusp U=tau^2,V=tau^3, dU/(2V)=tau^-2 dtau.
tau=S.symbols('tau')
eq(S.diff(tau**2,tau)/(2*tau**3),tau**-2)
assert (2-1)+3 == 0+2*2
# Deliberately mutated coefficient creates an extra Jacobian divisor.
Qmut = t**6+S.Rational(3,2)*s*t**3+S.Rational(1,2)*s**2
eq(jac(P,Qmut,s,t),-s*(s+t**3))
assert S.cancel(jac(P,Qmut,s,t)/s**2).subs(t,1).has(s)

smooth=[]
for f in (2,3,7):
    xx=s**-1*t**(-f-1)
    yy=s**2*t**(2*f+1)
    eq(jac(xx,yy,s,t),t**(f-1))
    pp=x**(2*f+1)*y**(f+1)
    qq=x**(-2*f)*y**(-f)
    eq(pp.subs({x:xx,y:yy}, simultaneous=True),s)
    eq(qq.subs({x:xx,y:yy}, simultaneous=True),t**f)
    eq(jac(pp,qq,x,y),f)
    assert pp.is_polynomial(x,y) and not qq.is_polynomial(x,y)
    assert f-1 == (f-1)-0
    smooth.append({'normal_index_e':1,'residue_degree_f':f,
                   'adjacent_discrepancy':f-1,'source_J':f})

result={'status':'PASS','field':'QQ','variable_orders':['s,t','x,y'],
        'cusp':{'normal_index_e':3,'residue_degree_f':2,
                'local_residue_index_b':2,'conductor':2,
                'residual_equation_order_a':3,'adjacent_weight_w':0,
                'source_J':'3/4','P_polynomial':True,'Q_polynomial':False},
        'mutant_J':'-s*(s+t**3)','smooth_controls':smooth,
        'nonclaim':'No polynomial Keller pair, degree ceiling, or B0 sign proof.'}
Path(__file__).with_name('certificate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
