#!/usr/bin/env python3
"""Exact regression for R16-D1; written unbounded proofs are separate.

Predictions were committed before execution in 00-working-packet.md
and in section 8 of 02-original-field-and-vertical-divisor-control.md.
No finite test range is asserted to prove unrestricted JC2.
"""
from __future__ import annotations
import hashlib
import json
import platform
from collections import Counter
from pathlib import Path
import sympy as s

x,y,p,q,t,U,V = s.symbols('x y p q t U V')
counts: Counter[str] = Counter()

def zero(expr: s.Expr, category: str) -> None:
    reduced = s.cancel(expr)
    if reduced != 0:
        raise AssertionError((category, reduced))
    counts[category] += 1

def yes(condition: bool, category: str) -> None:
    if not condition:
        raise AssertionError(category)
    counts[category] += 1

def jac(f: s.Expr, g: s.Expr) -> s.Expr:
    return f.diff(x)*g.diff(y)-f.diff(y)*g.diff(x)

def coeff(expr: s.Expr, power: int) -> s.Expr:
    return s.expand(expr).coeff(t, power)

# Independent trace oracle: actual multiplication matrices in Q(q)[t]/(t^e-q).
for e in range(2,9):
    C = s.zeros(e)
    for i in range(e-1): C[i+1,i] = 1
    C[0,e-1] = q
    trace_values = [s.trace(C**i) for i in range(2*e-1)]
    G = s.Matrix(e,e,lambda i,j: trace_values[i+j])
    for i in range(2*e-1):
        expect = e*q**(i//e) if i % e == 0 else 0
        zero(trace_values[i]-expect,'trace_matrix_oracle')
    zero(G.det()-(-1)**((e-1)*(e-2)//2)*e**e*q**(e-1),
         'discriminant')
    # Trace-dual basis 1/e, t^{-1}/e,...,t^{-(e-1)}/e.
    T = s.zeros(e)
    T[0,0] = s.Rational(1,e)
    for j in range(1,e): T[e-j,j] = 1/(e*q)
    yes(G*T == s.eye(e),'trace_dual_basis')
    for a in range(0,2*e+2):
        f = t**a/(e*t**(e-1))
        omega = s.cancel(f*e*t**(e-1))
        zero(omega-t**a,'dual_times_dq_regular')
        primitive = t**(a+1)/s.Integer(a+1)
        zero(primitive.diff(t)-omega,'regular_primitive')
        zero(coeff(omega,-1),'dual_residue_zero')
    # d/dq sends O onto O^vee on the completed formal local algebra.
    for exponent in range(1-e,e+3):
        primitive = e*t**(exponent+e)/s.Integer(exponent+e)
        zero(primitive.diff(t)/(e*t**(e-1))-t**exponent,
             'completed_derivative_surjectivity')
    for a in range(1,e):
        f=t**a
        c=s.Integer(1)
        for r in range(1,7):
            f=s.cancel(f.diff(t)/(e*t**(e-1)))
            c*=s.Rational(a,e)-(r-1)
            zero(f-c*t**(a-r*e),'fractional_derivative_formula')
            yes(c!=0,'nonterminating_fractional_character')
    for r in range(1,7):
        negative=[a-e*j for a in range(1,e) for j in range(1,r+1)]
        yes(len(set(negative))==r*(e-1),'A_lattice_length')
        yes(-e not in negative,'negative_integral_character_absent')
        yes(min(negative)==1-r*e,'O_span_least_valuation')
zero((1/(2*t))**2-1/(4*t**2),'module_not_algebra_witness')

for e in range(2,8):
    P=x+x**(e+1)*y
    Q=1/(s.Integer(e)*x**e)
    native={x:1/t,y:p*t**(e+1)-t**e}
    pull=lambda f: s.cancel(f.subs(native,simultaneous=True))
    DQ=lambda f: jac(P,f)
    DP=lambda f: jac(f,Q)
    zero(jac(P,Q)-1,'constant_original_field_jacobian')
    zero(pull(P)-p,'original_generic_fibre')
    zero(pull(Q)-t**e/e,'original_q_map')
    zero((1+x**e*y)/P-1/x,'integral_uniformizer_in_generic_source')
    zero(DQ(1/x)-x**(e-1),'uniformizer_derivative_is_native_polynomial')
    g=1+x**e*y
    c=s.Integer(1)
    current=g
    for r in range(1,6):
        current=s.expand(DQ(current))
        c*=1-(r-1)*e
        zero(current-P*c*x**(r*e-1),'native_unbounded_pole_ladder')
        yes(c!=0,'native_ladder_no_termination')
    for a in range(4):
        for b in range(3):
            f=x**a*y**b
            H=x**(a+1)*y**b/s.Integer(a+1)
            zero(DP(P.diff(x)*H)+DQ(Q.diff(x)*H)-f,
                 'P1_literal_identity_in_original_field')
            zero(pull(DQ(f))-pull(f).diff(t)/t**(e-1),
                 'native_vertical_derivation_oracle')
            zero(pull(DP(f))-pull(f).diff(p),
                 'native_horizontal_derivation_oracle')
    yes(not s.cancel(Q).is_polynomial(x,y),'Q_not_original_polynomial')
    yes(not s.cancel(Q.diff(x)*x).is_polynomial(x,y),
        'rational_column_not_a_native_polynomial')
    # Independent binomial oracle for every original monomial in this range.
    for b in range(4):
        for a in range(e*(b+2)+b+1):
            f=s.expand(t**(-a)*(p*t**(e+1)-t**e)**b)
            j=a-e*(b+1)
            expect=s.binomial(b,j)*(-1)**(b-j)*p**j if 0<=j<=b else 0
            zero(coeff(f,-e)-expect,'componentwise_native_residue')
    for j in range(6):
        zero(coeff(pull(P**j*x**e),-e)-p**j,'full_native_residue_image')
    # All local P1 higher moments; inputs here lie in the stated S, not necessarily R.
    for a in range(-4*e,2*e+1):
        f=p**2*t**a
        moment=lambda h,l: coeff(h,-e*(l+1))/s.Integer(e)**l
        for ell in range(4):
            md=moment(f.diff(t)/t**(e-1),ell)
            zero(md+(ell*moment(f,ell-1) if ell else 0),'P1_vertical_moment')
            zero(moment(f.diff(p),ell)-moment(f,ell).diff(p),
                 'P1_horizontal_moment')
            zero(moment(t**e*f/e,ell)-moment(f,ell+1),
                 'P1_Q_multiplication_moment')
    # The rational correction regularizing x=0 creates a pole on the other P=0 component.
    D=1+x**e*y
    N=s.cancel((D**e-1)/(e*x**e))
    qfixed=s.cancel(Q-1/(e*P**e))
    yes(N.is_polynomial(x,y),'corrected_mate_polynomial_numerator')
    zero(qfixed-N/D**e,'two_component_correction_formula')
    zero(N.subs(x,0)-y,'correction_regular_at_x_zero')
    zero(s.cancel(N.subs(y,-1/x**e))+1/(e*x**e),
         'other_component_nonzero_polar_numerator')
    zero(jac(P,qfixed)-1,'correction_preserves_constant_jacobian')

    # Predictions for the exact annihilator and nonconstant boundary value
    # were published before this revision was executed.
    native_primitive=D**e/s.Integer(e)
    zero(DQ(native_primitive)-P**e,'native_annihilator_certificate')
    zero((1-(e+1)*x**e*y)*P.diff(x)
         +(e+1)**2*x**(e-1)*y**2*P.diff(y)-1,
         'native_gradient_unit_ideal')
    for m in range(e+3):
        raw=s.Poly(s.expand(P**m),x)
        valuation=min(monom[0] for monom,coef in raw.terms() if coef!=0)
        yes(valuation==m,'uncancelled_numerator_x_order')
        yes(s.cancel(P**m*Q).is_polynomial(x,y)==(m>=e),
            'native_annihilator_power_threshold')
    shift=p**2+p**3
    for a in range(-3*e,1):
        f=(1+p+p**3)*t**a
        shifted_DP=f.diff(p)-shift.diff(p)*f.diff(t)/t**(e-1)
        moment=lambda expr,l: coeff(expr,-e*(l+1))/s.Integer(e)**l
        for ell in range(3):
            lower=ell*shift.diff(p)*moment(f,ell-1) if ell else 0
            zero(moment(shifted_DP,ell)-moment(f,ell).diff(p)-lower,
                 'nonconstant_boundary_horizontal_moment')
            zero(moment((t**e/e+shift)*f,ell)-shift*moment(f,ell)
                 -moment(f,ell+1),'nonconstant_boundary_Q_moment')

# Positive controls: neither ramified x-projection nor polynomiality may be mislabeled.
for d in range(2,7):
    for k in range(1,4):
        P=x+y**d
        Q=y+P**k
        A=U-(V-U**k)**d
        B=V-U**k
        zero(jac(P,Q)-1,'automorphism_jacobian')
        zero(A.subs({U:P,V:Q},simultaneous=True)-x,'inverse_A_PQ')
        zero(B.subs({U:P,V:Q},simultaneous=True)-y,'inverse_B_PQ')
        zero(P.subs({x:A,y:B},simultaneous=True)-U,'inverse_P_AB')
        zero(Q.subs({x:A,y:B},simultaneous=True)-V,'inverse_Q_AB')

out={
 'status':'PASS','assertions':sum(counts.values()),'categories':dict(counts),
 'python':platform.python_version(),'sympy':s.__version__,
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'scope':'Exact finite regressions for the separately written all-e proofs; not a JC2 proof, independent review, or full-repository gate.'}
Path(__file__).with_name('verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
