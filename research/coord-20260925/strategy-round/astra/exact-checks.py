"""STRATEGY/PROPOSAL: bounded calibration, not a source theorem.

Coefficient field Q; variables x,y; rational functions reduced in Q(x,y).
H1 and H3 are checked on their literal principal open domains.
Run with: timeout 120 python3 <this file>
The oracles are direct Jacobian differentiation, generic-divisor residues,
and both compositions with an explicit polynomial inverse.
"""
import json
import sympy as s

x, y, u, v = s.symbols('x y u v')

def jac(p, q):
    return s.cancel(s.diff(p, x)*s.diff(q, y)-s.diff(p, y)*s.diff(q, x))

def residue(f, variable, exponent):
    return s.cancel(variable**exponent*f).subs(variable, 0)

results = {}
z = 1+x*x*y
p = x*x*z**4+4*z
q = x**3*z**6+6*x*z**3+6/x
j = jac(p, q)
assert j == 24
assert residue(q, x, 1) == 6
assert residue(-s.diff(q, x)/24, x, 2) == s.Rational(1, 4)
assert [s.diff(p, a).subs(x, 0) for a in (x, y)] == [0, 0]
results['H1'] = {'J':str(j), 'residue_xQ':'6', 'residue_x2_nabla_y':'1/4',
                 'dP_on_x0':'0'}

for n in (2, 3, 5):
    p = (x*y-1)/y**n
    q = p**3+y**n/s.Integer(n)
    assert jac(p, q) == 1
    assert residue(p, y, n) == -1
    assert residue(q, y, 3*n) == -1
    assert residue(-s.diff(p, y), y, n+1) == -n
    results['H3_Kummer_n'+str(n)] = {'J':'1', 'residue_y_n_P':'-1',
                                   'residue_y_3n_Q':'-1',
                                   'residue_y_n1_delta_x':str(-n)}

p, q = y/x, -x*x/s.Integer(2)
assert jac(p, q) == 1
assert -s.diff(p, y) == -1/x
results['H3_quotient'] = {'J':'1', 'delta_x':'-1/x'}

d = 2
p, q = y, y**d-x
assert jac(p, q) == 1
g1, g2 = u**d-v, u
assert s.expand(g1.subs({u:p,v:q}, simultaneous=True)-x) == 0
assert s.expand(g2.subs({u:p,v:q}, simultaneous=True)-y) == 0
assert s.expand(p.subs({x:g1,y:g2}, simultaneous=True)-u) == 0
assert s.expand(q.subs({x:g1,y:g2}, simultaneous=True)-v) == 0
a, b = x, y
degrees = []
for k in range(1, 5):
    a, b = b, s.expand(b**d-a)
    degrees.append(max(s.Poly(a,x,y).total_degree(), s.Poly(b,x,y).total_degree()))
assert degrees == [2, 4, 8, 16]
results['polynomial_Henon_positive_control'] = {'J':'1', 'inverse':'(u^2-v,u)',
                                               'iterate_degrees':degrees,
                                               'scope':'d=2; first four iterates only'}

# Favre--Jonsson branch calibrations: exact polynomial compositions versus
# the elementary closed-form degree sequence of these particular maps.
for d in (1, 2, 3):
    p, q = x**d, x*y**d
    assert jac(p, q) == d*d*x**d*y**(d-1)
    assert p.subs(x, 0) == q.subs(x, 0) == 0
    a, b = x, y
    degrees = []
    for k in range(1, 5):
        a, b = s.expand(a**d), s.expand(a*b**d)
        degrees.append(max(s.Poly(a,x,y).total_degree(), s.Poly(b,x,y).total_degree()))
    assert degrees == [d**k+k*d**(k-1) for k in range(1, 5)]
    results['nonproper_maximum_degree_d'+str(d)] = {
        'map':'(x^d,x*y^d)', 'J':str(jac(p,q)), 'iterate_degrees':degrees,
        'scope':'four iterates; x=0 contracted; not a Keller map'}

p, q = x, y+x**3
assert jac(p, q) == 1
results['bounded_degree_Keller_control'] = {'map':'(x,y+x^3)', 'J':'1'}
p, q = x**2, y**2
assert jac(p, q) == 4*x*y
results['proper_maximum_degree_nonKeller_control'] = {'map':'(x^2,y^2)', 'J':'4*x*y'}

# A mutation calibrates the distinction between polynomiality and the Keller equation.
p, q = x, y+x*y
assert jac(p, q) == 1+x
results['polynomial_nonKeller_mutation'] = {'J':str(jac(p,q))}
print(json.dumps(results, indent=2))
