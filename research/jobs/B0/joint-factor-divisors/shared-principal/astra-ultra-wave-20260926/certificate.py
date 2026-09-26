#!/usr/bin/env python3
"""Exact controls; QQ base field, i in QQ(i) only for boundary evaluations.
No cutoff claim. Independent oracle: ideal membership and rational identities.
"""
import json
import sympy as s
x,y,z,u=s.symbols('x y z u')
J=lambda p,q:s.cancel(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x))
results={}
# Actual polynomial Keller calibration; a normalization element need not lift.
t=y*y-x**3
G=s.groebner([x,t],x,y)
assert J(x,y)==1
assert G.reduce(y)[1]==y
assert s.rem(y*y-x**3,t,y)==0
# Separate direct semigroup oracle for two examples, not an asserted cutoff.
semigroups={}
for r,ss in [(2,3),(3,5)]:
    M=(r-1)*(ss-1)
    representable={a*r+b*ss for a in range(M+1) for b in range(M+1)}
    gaps=[n for n in range(M) if n not in representable]
    assert len(gaps)==M//2
    assert all(n in representable for n in range(M,M+r))
    semigroups[f'{r},{ss}']={'conductor':M,'gaps':gaps}
results['polynomial_calibration']={'jacobian':1,'z_lift_remainder':'y','semigroup_examples':semigroups}
# Original two-factor open-source control, kept separate.
w=x*x+1
P1=w*w
Q1=w**3+y/(4*x*w)
assert J(P1,Q1)==1
assert s.cancel(Q1**2-P1**3-y*(y+8*x*w**4)/(16*x*x*w*w))==0
zeta1=Q1/P1
assert s.cancel(zeta1.subs(y,0)-w)==0
assert s.cancel(zeta1.subs(y,-8*x*w**4)+w)==0
assert s.diff(w,x).subs(x,0)==0 and s.diff(w,x,2)==2
results['two_factor_localization']={'jacobian':1,'canonical_z_on_factors':['x^2+1','-(x^2+1)'],'missing_x0_e':[2,2],'domain':'D(x*(x^2+1))','centered_cusp_fiber_retained':False,'other_excluded':['x=i','x=-i','infinity on each factor']}
# Strong repaired control: complete plane carrier lies wholly inside D(x).
P=x*x-1
Q=(x*x*y-1)/(2*x**3)
h=s.expand((x*x*y-1)**2-4*x**6*(x*x-1)**3)
A=-2*y+x*x*y*y-4*x**4*(x*x-1)**3
assert s.expand(h-1-x*x*A)==0
assert h.subs(x,0)==1
assert J(P,Q)==1
assert s.cancel(Q**2-P**3-h/(4*x**6))==0
q0=s.expand((x*x*y-1)*x*A*A/2)
assert s.cancel(q0-Q-Q*h*(h-2))==0
# This identity proves q0=Q on h=0, with denominator x invertible there.
T0=s.expand(q0*q0-P**3)
quotient,remainder=s.div(T0,h,x,y)
assert remainder==0
assert s.Poly(quotient,x,y).total_degree()>0
assert J(P,q0).subs(x,0)==0
# Exact irreducibility certificate: y-discriminant has odd valuations at +/-1.
disc=s.factor(s.discriminant(h,y))
assert s.expand(disc-16*x**10*(x*x-1)**3)==0
# Rational parametrization of normalization, including complete boundary.
xu=(u+1/u)/2
zu=(u-1/u)/2
yu=2*xu*zu**3+xu**(-2)
assert s.cancel(xu*xu-zu*zu-1)==0
assert s.cancel(h.subs({x:xu,y:yu},simultaneous=True))==0
for v in [s.I,-s.I]:
    assert s.simplify(xu.subs(u,v))==0
    assert s.simplify(s.diff(xu,u).subs(u,v))!=0
    assert s.simplify(s.diff(zu,u).subs(u,v))==0
    assert s.simplify(s.diff(zu,u,2).subs(u,v))!=0
    assert s.simplify(s.limit((u-v)**2*yu,u,v))!=0
for v in [s.Integer(1),s.Integer(-1)]:
    assert zu.subs(u,v)==0 and xu.subs(u,v)==v and yu.subs(u,v)==1
assert s.limit(u*zu,u,0)==-s.Rational(1,2)
assert s.limit(zu/u,u,s.oo)==s.Rational(1,2)
assert s.limit(u**4*yu,u,0)==-s.Rational(1,8)
assert s.limit(yu/u**4,u,s.oo)==s.Rational(1,8)
results['complete_closed_carrier']={'jacobian_on_Dx':1,'h_at_x0':1,'h_irreducible_reason':'primitive quadratic in y; discriminant 16*x^10*(x^2-1)^3 is nonsquare','q0_polynomial_restriction_lift':True,'every_fixed_P_polynomial_mate_J_divisible_by_x':True,'original_full_rational_T_factors':['h (x is a unit)'],'q0_mutation_total_degree':s.Poly(T0,x,y).total_degree(),'q0_mutation_extra_cofactor_degree':s.Poly(quotient,x,y).total_degree(),'q0_mutation_is_keller':False,'retained_cusps_u':['1','-1'],'complete_boundary':[{'u':'i','z':'i','e_z':2,'ord_y':-2},{'u':'-i','z':'-i','e_z':2,'ord_y':-2},{'u':'0','z':'infinity','e_z':1,'ord_y':-4},{'u':'infinity','z':'infinity','e_z':1,'ord_y':-4}]}
print(json.dumps(results,indent=2))
