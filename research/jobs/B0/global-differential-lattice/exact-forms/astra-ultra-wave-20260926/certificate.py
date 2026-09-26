#!/usr/bin/env python3
"""Exact Q(x,y) identities; i-valuations use Q(i). No universal inference."""
import json
from pathlib import Path
import sympy as s

x, y, t = s.symbols('x y t')
z = x*x + 1
P = z*z
Q0 = z**3 + (x*y-1)/(4*x*x*z)
Q1 = z**3 + y/(4*x*z)
A = 2*P/s.diff(P, x)-5*x
checks = {}

def zero(name, expr):
    residual = s.cancel(expr)
    checks[name] = residual == 0
    assert checks[name], (name, residual)

def equal(name, value, expected):
    checks[name] = value == expected
    assert checks[name], (name, value, expected)

def jac(p, q):
    return s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x)

def alpha(p, q):
    return [2*p*s.diff(q,x)-3*q*s.diff(p,x),
            2*p*s.diff(q,y)-3*q*s.diff(p,y)-5*x]

def differential(name, p, q, primitive, dx_extra=0):
    a,b = alpha(p,q)
    zero(name+'_dx', a-s.diff(primitive,x)-dx_extra)
    zero(name+'_dy', b-s.diff(primitive,y))
    zero(name+'_closed', s.diff(b,x)-s.diff(a,y))

def order_function(expr, point):
    num,den = s.fraction(s.cancel(expr))
    if point == s.oo:
        return s.degree(den,x)-s.degree(num,x)
    def multiplicity(poly):
        n = 0
        while s.simplify(poly.subs(x,point)) == 0:
            poly = s.diff(poly,x)
            n += 1
        return n
    return multiplicity(num)-multiplicity(den)

def order_form(coeff, point):
    return order_function(coeff,point) - (2 if point == s.oo else 0)

zero('old_full_J', jac(P,Q0)-1)
zero('repair_full_J', jac(P,Q1)-1)
zero('same_surface_shear', Q0.subs(y,y+1/x)-Q1)
zero('shear_volume', s.diff(y+1/x,y)-1)
zero('original_volume_in_xQ', 4*x*z*s.diff(Q1,y)-1)
differential('old_log_class',P,Q0,y*A-z/(2*x*x),5/x)
differential('repair_exact',P,Q1,y*A)
differential('repair_shift_exact',P-2,Q1,y*(2*(P-2)/s.diff(P,x)-5*x)-4*z**3)
zero('sheared_old_primitive', (y*A-z/(2*x*x)).subs(y,y+1/x)-(y*A-5))
equal('nonzero_log_residue',s.residue(5/x,x,0),5)
zero('liouville_primitive_dx',P*s.diff(Q1,x)-s.diff(P*Q1-x*y-s.Rational(2,5)*z**5,x))
zero('liouville_primitive_dy',P*s.diff(Q1,y)-x-s.diff(P*Q1-x*y-s.Rational(2,5)*z**5,y))

marks = [0,s.I,-s.I,s.oo]
data = {}
for name,q,factors,graphs,etas,hs in [
    ('old',Q0,[x*y-1,x*y-1+8*x*x*z**4],
     [1/x,1/x-8*x*z**4],[1/x,1/x],[z*z/(2*x*x),-z*z/(2*x*x)]),
    ('repair',Q1,[y,y+8*x*z**4],
     [0,-8*x*z**4],[1,1],[z*z/(2*x),-z*z/(2*x)])]:
    T = q*q-P**3
    denominator = 16*x**(4 if name=='old' else 2)*z*z
    zero(name+'_complete_factorization',T-factors[0]*factors[1]/denominator)
    unit_difference = 8*x**(2 if name=='old' else 1)*z**4
    zero(name+'_comaximal_unit',factors[1]-factors[0]-unit_difference)
    records=[]
    for j in range(2):
        zi = (-1)**j*z
        zero(f'{name}_{j}_graph',factors[j].subs(y,graphs[j]))
        zero(f'{name}_{j}_P',P-zi**2)
        zero(f'{name}_{j}_Q',q.subs(y,graphs[j])-zi**3)
        zero(f'{name}_{j}_eta',1/s.diff(factors[j],y)-etas[j])
        zero(f'{name}_{j}_H',s.cancel(T/factors[j]).subs(y,graphs[j])-hs[j])
        zero(f'{name}_{j}_adjunction',hs[j]*s.diff(zi,x)-zi**2*etas[j])
        orders=[[int(order_form(s.sympify(etas[j]),p)),int(order_function(hs[j],p))] for p in marks]
        defects=[a-b for a,b in orders]
        equal(f'{name}_{j}_all_defects',defects,[1,-2,-2,1])
        records.append({'prime':str(factors[j]),'marks':['0','i','-i','infinity'],
                        'eta_H_orders':orders,'defects':defects})
    data[name]=records

f = z*z-2
F = (4*x*z**4+y)**2-16*x*x*z*z*f**3
yn = 4*x*z*(t**3-z**3)
def curve_zero(name,expr):
    num=s.fraction(s.cancel(expr))[0]
    zero(name,s.rem(num,t*t-f,t))
zero('shift_complete_factorization',Q1**2-(P-2)**3-F/(16*x*x*z*z))
zero('shift_discriminant',s.discriminant(F,y)-64*x*x*z*z*f**3)
equal('shift_squarefree_quartic',s.gcd(f,s.diff(f,x)),1)
equal('shift_four_cusps_retained',s.gcd(f,x*z),1)
curve_zero('shift_normalization_equation',F.subs(y,yn))
curve_zero('shift_normalization_U',P-2-t*t)
curve_zero('shift_normalization_V',Q1.subs(y,yn)-t**3)
curve_zero('shift_prime_eta',1/s.diff(F,y).subs(y,yn)-1/(8*x*z*t**3))
zero('shift_adjunction',s.Rational(1,16)/(x*x*z*z)*(2*x*z/t)-t*t/(8*x*z*t**3))
# Smooth x-local parameters at all punctures; t is a nonzero unit at finite marks.
shift_orders=[[order_form(1/(8*x*z),p),order_function(1/(16*x*x*z*z),p)] for p in marks[:3]]
shift_orders.append([order_form(1/(8*x*z),s.oo)+6,order_function(1/(16*x*x*z*z),s.oo)])
equal('shift_all_missing_orders',shift_orders,[[-1,-2],[-1,-2],[-1,-2],[7,6]])
equal('shift_eta_degree',2*(-1)+4*(-1)+2*7+4*(-2),0)
equal('shift_H_degree',2*(-2)+4*(-2)+2*6,0)

# Independent positive calibration on a polynomial triangular automorphism.
pcal,qcal=x,y+x*x
zero('polynomial_calibration_J',jac(pcal,qcal)-1)
differential('polynomial_calibration_exact',pcal,qcal,x**3/3-3*x*y)
zero('calibration_complete_cusp',(qcal*qcal-pcal**3).subs({x:t*t,y:t**3-t**4},simultaneous=True))
# Deliberately break full J. Closure must detect the mutation.
bad=Q1+y
zero('mutation_J_signature',jac(P,bad)-(1+4*x*z))
ba,bb=alpha(P,bad)
zero('mutation_nonclosed_signature',s.diff(bb,x)-s.diff(ba,y)-20*x*z)
equal('mutation_is_rejected',s.cancel(s.diff(bb,x)-s.diff(ba,y)) != 0,True)

out={'scope':'Exact identities over Q(x,y); complete point valuations over Q(i); no universal sign proof',
     'checks_passed':len(checks),'all_passed':all(checks.values()),'checks':checks,
     'complete_two_factor_data':data,'shift_missing_orders':[[int(a),int(b)] for a,b in shift_orders]}
Path(__file__).with_name('certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'checks_passed':len(checks),'all_passed':all(checks.values())}))
