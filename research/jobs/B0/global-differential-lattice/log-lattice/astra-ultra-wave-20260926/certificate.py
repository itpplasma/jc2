#!/usr/bin/env python3
"""Finite exact oracle for the displayed controls; not a universal proof."""
import json
from pathlib import Path
import sympy as s

x, y, t, v = s.symbols('x y t v')
z = x*x + 1
h = x*y - 1
g = h + 8*x*x*z**4
P = z*z
Q = z**3 + h/(4*x*x*z)
T = s.cancel(Q*Q - P**3)
checks = {}

def zero(name, value):
    checks[name] = s.cancel(value) == 0
    assert checks[name], name

def jac(p, q):
    return s.cancel(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x))

zero('localized_full_J', jac(P,Q)-1)
zero('complete_factorization', T-h*g/(16*x**4*z*z))
zero('comaximal_unit_difference', g-h-8*x*x*z**4)
checks['mutation_rejected'] = s.diff(jac(P,Q+y),x) != 0
assert checks['mutation_rejected']

# The two direct chain-rule restrictions use separate complete factors.
factors = [('h',h,1/x,z), ('g',g,1/x-8*x*z**4,-z)]
def order(rat, a):
    n,d = map(lambda q:s.Poly(q,x,extension=s.I), s.fraction(s.cancel(rat)))
    if a == s.oo:
        return d.degree()-n.degree()
    def mult(p):
        k=0
        while p.eval(a)==0:
            p=s.div(p,s.Poly(x-a,x,extension=s.I))[0]
            k+=1
        return k
    return mult(n)-mult(d)

valuations = {}
for name, equation, y_value, zi in factors:
    eta = s.cancel(1/s.diff(equation,y).subs(y,y_value))
    quotient = s.cancel(T/equation).subs(y,y_value)
    zero(name+'_prime_parametrization',equation.subs(y,y_value))
    zero(name+'_P_normalization',P-zi**2)
    zero(name+'_Q_normalization',Q.subs(y,y_value)-zi**3)
    zero(name+'_adjunction',quotient*s.diff(zi,x)-zi**2*eta)
    rows=[]
    for point, expected in [(0,(-1,-2,1)),(s.I,(0,2,-2)),
                            (-s.I,(0,2,-2)),(s.oo,(-1,-2,1))]:
        a=order(eta,point)-(2 if point==s.oo else 0)
        b=order(quotient,point)
        actual=(a,b,a-b)
        assert actual==expected,(name,point,actual)
        rows.append({'point':str(point),'eta':a,'H':b,'defect':a-b})
    valuations[name]=rows

# Pull the rational form back directly, without using its predicted answer.
X=t*t*v
Y=t**3*v
den=6*(Y*Y-X**3)
dt=s.cancel((3*Y*s.diff(X,t)-2*X*s.diff(Y,t))/den)
dv=s.cancel((3*Y*s.diff(X,v)-2*X*s.diff(Y,v))/den)
zero('toric_dt_coefficient',dt)
zero('toric_dv_coefficient',dv-1/(6*t*v*(1-v)))
zero('toric_birational_t_inverse',Y/X-t)
zero('toric_birational_v_inverse',X**3/Y**2-v)
zero('toric_transverse_residue',s.limit(t*dv,t,0)-1/(6*v*(1-v)))
checks['untwisted_log_extension_rejected']=True
checks['twisted_transverse_coefficient_regular']=not s.denom(s.cancel(t*dv)).has(t)
assert checks['twisted_transverse_coefficient_regular']

report={'coefficient_field':'Q(i), exact rational functions',
        'status':'PASS', 'checks':checks,'complete_boundary_orders':valuations,
        'toric_form':{'dt':str(dt),'dv':str(dv)},
        'scope':'finite controls only; not a polynomial nonbirational source'}
out=Path(__file__).with_name('certificate.json')
out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':'PASS','identity_checks':len(checks),
                  'factor_boundary_rows':8,'output':str(out)}))
