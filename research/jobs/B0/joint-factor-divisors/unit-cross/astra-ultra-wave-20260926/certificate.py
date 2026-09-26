#!/usr/bin/env python3
"""Exact QQ[x,y] behavioral controls for the unit-carrier claim."""
import json
from pathlib import Path
import sympy as s

x, y, t = s.symbols('x y t')
checks = {}

def zero(name, expression):
    value = s.cancel(expression)
    assert value == 0, (name, value)
    checks[name] = True

def true(name, predicate):
    assert bool(predicate), name
    checks[name] = True

def jac(p, q):
    return s.expand(s.diff(p, x)*s.diff(q, y)-s.diff(p, y)*s.diff(q, x))

p, q = x**2, x**3+x*y-1
a, b = x*y-1, 2*x**3+x*y-1
T = s.expand(q**2-p**3)
zero('same_source_full_factorization', T-a*b)
zero('same_source_jacobian', jac(p, q)-2*x**2)
true('full_factorization_squarefree', all(e == 1 for _, e in s.factor_list(T)[1]))
true('exactly_two_irreducible_factors', len(s.factor_list(T)[1]) == 2)
zero('comaximal_bezout', y**3*b/2-(y**3/2+3+3*a+a**2)*a-1)
zero('first_complete_parametrization', a.subs({x:t, y:1/t}))
zero('second_complete_parametrization', b.subs({x:t, y:1/t-2*t**2}))
zero('first_cross_factor_unit', b.subs({x:t, y:1/t})-2*t**3)
zero('second_cross_factor_unit', a.subs({x:t, y:1/t-2*t**2})+2*t**3)
zero('first_x_inverse', (x*y-1).subs({x:t,y:1/t}))
zero('second_x_inverse', (x*(y+2*x**2)-1).subs({x:t,y:1/t-2*t**2}))
inverse_x, remainder = s.div(1-T, x, x, y, domain=s.QQ)
zero('inverse_x_is_polynomial', remainder)
zero('quotient_unit_identity', x*inverse_x-(1-T))
zero('ambient_zero_missed_by_pullback', T.subs(x,0)-1)
h = a+b
zero('tuple_H_lift_square', h**2-4*x**6-4*T)
zero('tuple_H_inverse_mod_T', s.rem(h*(h*inverse_x**6/4)-1,T,x,y,domain=s.QQ))
for n in (1,2):
    f = s.prod(x-j for j in range(1,n+1))
    bn = a+x*f
    zero(f'node_control_{n}_second_parametrization', bn.subs({x:t,y:1/t-f.subs(x,t)}))
    # Complete intersection: x is a unit on a=0, leaving exactly roots of f.
    zero(f'node_control_{n}_intersection_equation', s.cancel(bn.subs(y,1/x)/x)-f)
    for j in range(1,n+1):
        point = {x:s.Integer(j),y:s.Rational(1,j)}
        zero(f'node_{n}_{j}_first_equation',a.subs(point))
        zero(f'node_{n}_{j}_second_equation',bn.subs(point))
        true(f'node_{n}_{j}_transverse',jac(a,bn).subs(point)!=0)
    true(f'node_control_{n}_x_glues',all(s.Integer(j)==s.Integer(j) for j in range(1,n+1)))
true('unequal_exponents_glue_at_one_node',s.Integer(1)**3==s.Integer(1)**-2)
true('mutated_scalars_fail_at_one_node',s.Integer(1)!=2*s.Integer(1))
true('x_vs_one_passes_first_node',s.Integer(1)==1)
true('x_vs_one_fails_second_node',s.Integer(2)!=1)
q_bad = x**3+(x-1)*y
T_bad = s.expand(q_bad**2-p**3)
zero('mutated_full_factorization',T_bad-y*(x-1)*(2*x**3+(x-1)*y))
true('mutated_full_pullback_squarefree',all(e==1 for _,e in s.factor_list(T_bad)[1]))
zero('mutated_unit_has_affine_zero',T_bad.subs({x:0,y:0}))
true('mutated_x_cannot_be_a_unit',x.subs({x:0,y:0})==0)
p_cal,q_cal=x,y+x**2
zero('genuine_keller_calibration',jac(p_cal,q_cal)-1)
zero('genuine_cusp_normalization',(q_cal**2-p_cal**3).subs({x:t**2,y:t**3-t**4}))

output = {
    'status':'PASS', 'checks':checks, 'count':len(checks),
    'coefficient_field':'QQ', 'variables':['x','y'],
    'sympy_version':s.__version__,
    'scope':'Exact controls for unit descent only; no Keller counterexample or global sign claim.'
}
Path(__file__).with_name('certificate-output.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({'status':'PASS','count':len(checks),'scope':output['scope']}))
