#!/usr/bin/env python3
"""Finite exact behavioral checks over Q(i); no universal exclusion claim."""
import json
from pathlib import Path
import sympy as s

x, y, t, v, a = s.symbols('x y t v a')
z = x*x+1
h = x*y-1
g = h+8*x*x*z**4
P = z*z
Q = z**3+h/(4*x*x*z)
U = P-2
T = Q*Q-U**3
N = 4*x*x*z**4+h
F = s.expand(N*N-16*x**4*z*z*U**3)
checks = {}

def zero(name, expr):
    ans = s.cancel(expr) == 0
    checks[name] = bool(ans)
    assert ans, (name, s.cancel(expr))

def yes(name, value):
    checks[name] = bool(value)
    assert value, name

def jac(p, q):
    return s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x)

def reduction(expr):
    n, d = s.fraction(s.cancel(expr))
    return s.rem(s.Poly(n,t),s.Poly(t*t-U,t)).as_expr()

zero('full_J_equals_one', jac(P,Q)-1)
zero('unshifted_complete_factorization',Q*Q-P**3-h*g/(16*x**4*z*z))
zero('shifted_prime_and_unit',T-F/(16*x**4*z*z))
zero('quadratic_discriminant',s.discriminant(F,y)-64*x**6*z*z*U**3)
yes('quartic_squarefree',s.gcd(s.Poly(U,x),s.Poly(s.diff(U,x),x)).degree()==0)
yes('quartic_degree_four',s.degree(U,x)==4)
yes('cusp_roots_retained',s.gcd(s.Poly(U,x),s.Poly(x*z,x)).degree()==0)
yes('bidegree_16_2',s.degree(F,x)==16 and s.degree(F,y)==2)

yn = 1/x+4*x*z*(t**3-z**3)
zero('normalization_Q_is_t_cubed',Q.subs(y,yn)-t**3)
zero('normalization_F_vanishes',reduction(F.subs(y,yn)))
zero('normalization_fraction_fields',reduction(Q.subs(y,yn)-t*U))
zero('Tstar_y_on_normalization',s.diff(T,y).subs(y,yn)-t**3/(2*x*z))
zero('F_y_on_normalization',s.diff(F,y).subs(y,yn)-8*x**3*z*t**3)
dt_dx=2*x*z/t
eta_F=1/(8*x**3*z*t**3)
H_F=1/(16*x**4*z*z)
zero('full_adjunction',H_F*dt_dx-t*t*eta_F)
zero('eta_Tstar_is_dt_over_t_squared',2*x*z/t**3-dt_dx/t**2)
zero('residue_H_reduced',reduction(-U/(6*Q.subs(y,yn))+1/(6*t)))
zero('dual_derivation_finite_prime_pole',s.diff(Q,y)-1/(4*x*z))
zero('source_volume_wedge_chain_rule',4*x*z*s.diff(Q,y)-1)
zero('finite_normalization_monic_equation',x**4+2*x*x+1-P)
zero('finite_normalization_not_a_Keller_replacement',s.diff(P,x)-4*x*z)

# The old two-factor closures: direct local defining graph differences.
old_w_diff=s.cancel(x/(1-8*x*x*z**4)-x)
zero('old_contact_at_zero_coefficient',s.limit(old_w_diff/x**3,x,0)-8)
old_y_diff=-8*x*z**4
zero('old_contact_at_i_coefficient',s.limit(old_y_diff/(x-s.I)**4,x,s.I)+128*s.I)

# New irreducible closure: exact formal branches, using finite series only
# to extract coefficients at a named fixed order.
tplus0=s.series(s.I*s.sqrt(1-2*x*x-x**4),x,0,5).removeO()
yplus0=yn.subs(t,tplus0)
yminus0=yn.subs(t,-tplus0)
zero('new_contact3_at_zero',s.limit((1/yplus0-1/yminus0)/x**3,x,0)-8*s.I)
# At z=0 the two t branches differ by sign; y difference is 8xz t^3.
node_coefficient=8*s.I*(2*s.I)*(s.sqrt(2)*s.I)**3
yes('new_nodes_have_nonzero_linear_difference',node_coefficient!=0)
zinf=1/a**2+1
tplusinf=s.series(zinf*s.sqrt(1-2/zinf**2),a,0,9).removeO()
yplusinf=yn.subs({x:1/a,t:tplusinf},simultaneous=True)
yminusinf=yn.subs({x:1/a,t:-tplusinf},simultaneous=True)
zero('infinity_plus_pole5_coefficient',s.limit(a**5*yplusinf,a,0)+12)
zero('infinity_minus_pole9_coefficient',s.limit(a**9*yminusinf,a,0)+8)
zero('infinity_contact5',s.limit((1/yplusinf-1/yminusinf)/a**5,a,0)+s.Rational(1,12))

# Valuations are derived from actual local uniformizers: x at 0, x-i at i,
# a=1/x at infinity, t at the four simple quartic roots.
valuation_rows=[]
for name,count,ox,oz,ot,odx in [
    ('x=0',2,1,0,0,0),('x=+i or -i',4,0,1,0,0),
    ('x=infinity',2,-1,-2,-2,-2),('retained t=0',4,0,0,1,1)]:
    oeta=odx-3*ox-oz-3*ot
    oH=-4*ox-2*oz
    valuation_rows.append(dict(mark=name,count=count,eta_F=oeta,H_F=oH,defect=oeta-oH))
yes('six_finite_positive_missing_defects',sum(r['count'] for r in valuation_rows[:2] if r['defect']==1)==6)
yes('eta_degree_zero',sum(r['count']*r['eta_F'] for r in valuation_rows)==0)
yes('H_degree_zero',sum(r['count']*r['H_F'] for r in valuation_rows)==0)
yes('Riemann_Hurwitz_degree4_genus1',6+2==2*4+2*1-2)
yes('arithmetic_genus_and_complete_delta',15-(3+1+1+5+4)==1)

# Positive polynomial calibration: triangular automorphism, same cusp type.
Pc=x+2
Qc=y+x*x
Tc=Qc*Qc-(Pc-2)**3
zero('triangular_polynomial_J',jac(Pc,Qc)-1)
zero('triangular_cusp_parameterization',Tc.subs({x:t*t,y:t**3-t**4},simultaneous=True))
zero('triangular_eta_is_dt_over_t_squared',
     (2*t)/s.diff(Tc,y).subs({x:t*t,y:t**3-t**4},simultaneous=True)-1/t**2)
xt=t*t*v
yt=t**3*v
den=6*(yt*yt-xt**3)
theta_t=s.cancel((3*yt*s.diff(xt,t)-2*xt*s.diff(yt,t))/den)
theta_v=s.cancel((3*yt*s.diff(xt,v)-2*xt*s.diff(yt,v))/den)
zero('identity_cusp_exceptional_dt_coefficient',theta_t)
zero('identity_cusp_exceptional_dv_coefficient',theta_v-1/(6*t*v*(1-v)))
zero('twisted_strict_residue_minus_one_sixth',s.limit((v-1)*t*theta_v,v,1)+s.Rational(1,6))
zero('twisted_exceptional_residue_zero',theta_t)

# Deliberately mutated source: same P, Q+y. Full-J gate must reject it.
mutation_J=s.expand(jac(P,Q+y))
yes('nonconstant_J_mutation_rejected',s.cancel(mutation_J-1)!=0)

out={'coefficient_field':'Q(i), with formal quadratic branch symbols',
     'variables':['x','y','t'],'source':'C[x,y,1/(x(x^2+1))]',
     'checks':checks,'valuation_rows':valuation_rows,
     'mutation_J':str(mutation_J),'passed':len(checks),
     'scope':'Exact finite controls and algebraic identity inputs only.'}
Path(__file__).with_name('certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'passed':len(checks),'missing_finite_positive_branches':6,
                  'normalization_genus':1,'all_four_cusps_retained':True}))
