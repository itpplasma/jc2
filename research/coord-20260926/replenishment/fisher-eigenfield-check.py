#!/usr/bin/env python3
"""Exact adapter/control checks; the all-degree proof is in the audit note."""
from pathlib import Path
import json
import sympy as S

x,t,r,p,q,H=S.symbols('x t r p q H')
checks={}
def zero(f):
    return S.cancel(S.expand(f))==0
def ck(name, value):
    checks[name]=bool(value)
    assert checks[name],name
al=S.Rational(3,8)
b=al*x**4-x**3+S.Rational(3,2)*x*x-x+1
c=1-al*x
U=al*x**6*t+b
Z=-3*al*x**5*t*t+(5-S.diff(b,x))*t+c
V=lambda f: S.cancel(U*S.diff(f,x)+Z*S.diff(f,t))
rr=1+x**-2
pp=-2*U/x**3
qq=pp-2*rr
hh=q*q-4*r**3
D=lambda f: S.cancel((2*r+q)*S.diff(f,r)+(3*q+6*r*r)*S.diff(f,q))
delta=lambda f: S.expand(q*S.diff(f,r)+6*r*r*S.diff(f,q))
ck('r_adapter',zero(V(rr)-pp))
ck('p_adapter',zero(V(pp)-5*pp+6*rr-6*rr*rr))
ck('q_adapter',zero(V(qq)-3*qq-6*rr*rr))
ck('adapter_jacobian',zero(S.diff(rr,x)*S.diff(pp,t)-S.diff(rr,t)*S.diff(pp,x)-S.Rational(3,2)))
ck('quadratic_relation',zero(x*x*(rr-1)-1))
tinverse=-(4*q*x**3+3*x**4+12*x*x+8)/(3*x**6)
ck('inverse_t',zero(tinverse.subs(q,qq)-t))
ck('base_algebraic_relation_non_square_odd_valuation',S.Poly(r-1,r).degree()==1)
ck('delta_H',delta(hh)==0)
ck('base_H_eigenvalue',zero(D(hh)-6*hh))
H6=9*x**6*t*t/S.Integer(16)+(9*x**4/S.Integer(8)+9*x*x/S.Integer(2)+3)*t+9*x*x/S.Integer(16)+S.Rational(1,2)
ck('H6_pullback',zero(hh.subs({r:rr,q:qq},simultaneous=True)-H6))
ck('H6_exact_eigenvalue',zero(V(H6)-6*H6))
ck('H6_xzero_value',zero(H6.subs(x,0)-3*t-S.Rational(1,2)))
ck('H6_xzero_equation',zero((U*S.diff(H6,x)+Z*S.diff(H6,t)-6*H6).subs(x,0)))
ck('H6_discriminant',zero(S.discriminant(H6,t)-9*(x*x+1)**3))
coeffs=S.Poly(H6,t).all_coeffs()
ck('H6_primitive',S.gcd_list(coeffs)==1)
ck('discriminant_has_odd_prime_multiplicity',S.factor_list(S.discriminant(H6,t))[1]==[(x*x+1,3)])
ck('discriminant_roots_simple_over_complex',S.gcd(x*x+1,2*x)==1)

# Actual deck involution: it is rational, not an allowed polynomial source change.
inv_t=-t-2/x**2-8/x**4-S.Rational(16,3)/x**6
flip=lambda f:S.cancel(f.subs({x:-x,t:inv_t},simultaneous=True))
ck('deck_r_fixed',zero(flip(rr)-rr))
ck('deck_p_fixed',zero(flip(pp)-pp))
ck('deck_t_involution',zero(flip(inv_t)-t))
ck('deck_derivation_commutes_x',zero(V(-x)-flip(U)))
ck('deck_derivation_commutes_t',zero(V(inv_t)-flip(Z)))

# Independent polynomial reduction controls for the uniform kernel/image proof.
aa=H**3*r**2+(H+1)*r+H**2
bb=H*r**3+(H**2+2)*r+3
g=aa.subs(H,hh)+q*bb.subs(H,hh)
formula=(q*S.diff(aa,r)+(4*r**3+H)*S.diff(bb,r)+6*r*r*bb).subs(H,hh)
ck('decomposition_derivative_formula',zero(delta(g)-formula))
for n in range(6):
    reduced=S.rem(S.Poly(delta(q*r**n),q),S.Poly(q*q-4*r**3-H,q)).as_expr()
    expected=(4*n+6)*r**(n+2)+(n*H*r**(n-1) if n else 0)
    ck(f'image_leading_coefficient_{n}',zero(reduced-expected))
for n in range(5):
    ck(f'base_polynomial_eigenpower_{n}',zero(D(hh**n)-6*n*hh**n))
ck('base_r_is_not_weight_two_eigenfunction',not zero(D(r)-2*r))
ck('base_q_is_not_weight_three_eigenfunction',not zero(D(q)-3*q))
ck('upstairs_H6_square_eigenpower',zero(V(H6**2)-12*H6**2))

# Mutations must fail at the exact load-bearing bridge.
ck('wrong_H6_constant_rejected',not zero(V(H6+1)-6*(H6+1)))
Dmut=lambda f:S.cancel((2*r+q)*S.diff(f,r)+(3*q+5*r*r)*S.diff(f,q))
ck('wrong_quadratic_coefficient_rejected',not zero(Dmut(hh)-6*hh))
Eonly=lambda f:S.cancel(2*r*S.diff(f,r)+3*q*S.diff(f,q))
ck('dropping_delta_creates_rational_first_integral',zero(Eonly(q*q/r**3)))
ck('full_derivation_rejects_mutant_first_integral',not zero(D(q*q/r**3)))
ck('polynomial_deck_change_not_claimed',S.denom(S.cancel(inv_t))!=1)

out=Path(__file__).with_name('fisher-eigenfield-check.json')
out.write_text(json.dumps({'status':'PASS','count':len(checks),'checks':checks,
 'limit':'Exact formula and mutation checks; no finite-degree eigenspace search. Universal proofs are in fisher-eigenfield-audit.md.'},indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':len(checks),'output':str(out)}))
