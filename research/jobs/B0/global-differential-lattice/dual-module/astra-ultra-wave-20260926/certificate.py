#!/usr/bin/env python3
"""Exact adapter tests; the universal module theorem is proved in result.md."""
import json
from pathlib import Path
import sympy as s

x,y,p,q,t=s.symbols('x y p q t')
z=x*x+1
u=x*z
h=x*y-1
g=h+8*x*x*z**4
P=z*z
Q=z**3+h/(4*x*x*z)
checks={}
def zero(name,expr):
    ok=s.cancel(expr)==0
    checks[name]=bool(ok)
    assert ok,(name,s.cancel(expr))
def yes(name,value):
    checks[name]=bool(value)
    assert value,name
def jac(a,b):
    return s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x)

zero('full_J',jac(P,Q)-1)
zero('volume_transport',4*u*s.diff(Q,y)-1)
zero('source_inverse',Q.subs(y,1/x+4*u*(q-z**3))-q)
zero('complete_two_factor_equation',Q**2-P**3-h*g/(16*x**4*z*z))
zero('comaximal_difference',g-h-8*x*x*z**4)
zero('monic_normalizer_relation',x**4+2*x*x+1-P)
C=s.Matrix([[0,0,0,p-1],[1,0,0,0],[0,1,0,-2],[0,0,1,0]])
I=s.eye(4)
yes('companion_annihilated',(C**4+2*C**2+(1-p)*I)==s.zeros(4))
G=s.Matrix(4,4,lambda i,j:s.trace(C**(i+j)))
G_expected=s.Matrix([[4,0,-4,0],[0,-4,0,4*(p+1)],
                     [-4,0,4*(p+1),0],[0,4*(p+1),0,-4*(3*p+1)]])
yes('full_trace_matrix',G==G_expected)
zero('trace_discriminant',G.det()-256*p*p*(1-p))
D=4*C*(C*C+I)
nums=[C**3+2*C,C*C+2*I,C,I]
pair=s.Matrix(4,4,lambda i,j:s.cancel(s.trace(C**i*nums[j]*D.inv())))
yes('exact_dual_basis',pair==I)
zero('first_failed_extension',s.trace((C*(C*C+I)).inv()**2)/4-1/(p*(p-1)))
badpair=s.Matrix(4,4,lambda i,j:s.cancel(s.trace(C**i*nums[j]*(4*(C*C+I)).inv())) )
zero('mutated_different_loses_perfection',badpair.det()-(1-p))
yes('mutated_pair_not_perfect',s.degree(s.factor(badpair.det()),p)>0)
zero('fiber_P_zero',P-(x-s.I)**2*(x+s.I)**2)
zero('fiber_P_one',P-1-x*x*(x*x+2))
yes('unramified_retained_fiber_coprime',s.gcd(s.Poly(u,x),s.Poly(x*x+2,x)).degree()==0)

for name,yn,zi,H in [('h',1/x,z,z*z/(2*x*x)),
                     ('g',1/x-8*x*z**4,-z,-z*z/(2*x*x))]:
    zero(name+'_P_parameter',P-zi**2)
    zero(name+'_Q_parameter',Q.subs(y,yn)-zi**3)
    zero(name+'_adjunction',H*s.diff(zi,x)-zi**2/x)

U=P-2
F=s.expand((4*x*x*z**4+h)**2-16*x**4*z*z*U**3)
zero('recenter_complete_equation',Q**2-U**3-F/(16*x**4*z*z))
zero('recenter_discriminant',s.discriminant(F,y)-64*x**6*z*z*U**3)
yes('quartic_squarefree',s.gcd(s.Poly(U,x),s.Poly(s.diff(U,x),x)).degree()==0)
yes('four_cusps_retained',s.gcd(s.Poly(U,x),s.Poly(u,x)).degree()==0)
yn=1/x+4*u*(t**3-z**3)
zero('recenter_Q',Q.subs(y,yn)-t**3)
numer=s.fraction(s.cancel(F.subs(y,yn)))[0]
zero('recenter_normalization',s.rem(numer,t*t-U,t))
zero('recenter_eta',s.diff(F,y).subs(y,yn)-8*x**3*z*t**3)
zero('recenter_adjunction',(1/(16*x**4*z*z))*(2*u/t)-t*t/(8*x**3*z*t**3))
rows=[]
for name,count,ox,oz,ot,odx in [
    ('x=0',2,1,0,0,0),('x=+i or -i',4,0,1,0,0),
    ('infinity',2,-1,-2,-2,-2),('retained cusp',4,0,0,1,1)]:
    oe=odx-3*ox-oz-3*ot
    oh=-4*ox-2*oz
    rows.append(dict(mark=name,count=count,eta=oe,H=oh,Delta=oe-oh))
yes('all_six_finite_missing_defects_positive',all(r['Delta']==1 for r in rows[:2]))
yes('genus_one_eta_degree_zero',sum(r['count']*r['eta'] for r in rows)==0)
yes('complete_H_degree_zero',sum(r['count']*r['H'] for r in rows)==0)
zero('polynomial_triangular_calibration',jac(x,y+x*x)-1)
zero('calibration_cusp',((y+x*x)**2-x**3).subs({x:t*t,y:t**3-t**4}, simultaneous=True))
zero('deliberate_nonconstant_J_mutation',jac(P,Q+y)-(1+4*u))
yes('mutation_rejected',s.degree(1+4*u,x)>0)
out=dict(coefficient_field='Q(i), rational-function matrices over Q(p)',
         variables=['x','y','p','q','t'],localization='xz inverted; never x²+2',
         checks=checks,trace_matrix=str(G),dual_pairing=str(pair),
         failed_extension_trace='1/(p*(p-1))',
         wrong_different_pairing_determinant=str(s.factor(badpair.det())),
         recentered_branches=rows,
         scope='Exact finite adapter identities; no computational universal-proof claim.')
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'passed':len(checks),'all_passed':all(checks.values()),
                  'wrong_different_determinant':out['wrong_different_pairing_determinant']}))
