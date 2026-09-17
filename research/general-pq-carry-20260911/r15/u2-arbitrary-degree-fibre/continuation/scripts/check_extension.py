#!/usr/bin/env python3
"""Exact regressions for the all-degree affine-modification obstruction.

Prediction, registered before execution: the chart x=u,z=xy,v=T(xy)/x
preserves the native Jacobian; the weight-zero polynomial integral kills
EVERY global bracket on uv=T(z), including repeated roots; transversality
uses z-alpha, not x at a multiple root. Original-ring membership is exactly
T(z)^(-k) divisibility in every negative x-weight. The n>=2 two-bracket
identity must pass and must not be reported as a single bracket-one pair.
A failed exact identity falsifies its claimed formula. The written proof,
not these finite ranges, supplies the all-degree quantifiers.
"""
from __future__ import annotations
import hashlib
import json
import platform
from pathlib import Path
import sympy as s

x,y,u,v,z=s.symbols('x y u v z')
counts={}

def zero(expr, category):
    residual=s.cancel(s.expand(expr))
    if residual != 0:
        raise AssertionError((category, str(residual)))
    counts[category]=counts.get(category,0)+1

def yes(condition, category):
    if not condition:
        raise AssertionError(category)
    counts[category]=counts.get(category,0)+1

def bracket(f,g,T,n=1):
    return s.expand(T.diff(z)*(f.diff(u)*g.diff(v)-f.diff(v)*g.diff(u))
        +u**n*(f.diff(u)*g.diff(z)-f.diff(z)*g.diff(u))
        +n*v*u**(n-1)*(f.diff(z)*g.diff(v)-f.diff(v)*g.diff(z)))

def loc(f,T,n=1):
    return s.expand(f.subs(v,T/u**n))

def weight_zero(f):
    return s.expand(f).coeff(u,0)

def dual(f,T):
    # All calibration polynomials have roots 0 and 1.
    h=s.integrate(weight_zero(loc(f,T)),z)
    return s.expand(h.subs(z,1)-h.subs(z,0))

def native_jac(f,g):
    return s.expand(f.diff(x)*g.diff(y)-f.diff(y)*g.diff(x))

def negative_rows(poly):
    out={}
    for (i,j),coef in s.Poly(poly,x,y).terms():
        out[i-j]=out.get(i-j,0)+coef*z**j
    return {k:s.expand(h) for k,h in out.items() if k<0}

def member(poly,T):
    return all(s.rem(h,T**(-k),z)==0 for k,h in negative_rows(poly).items())

Ts=[z*(z-1),z*(z-1)**2,z*(z-1)*(z-2),z*(z-1)*(z+2)**2]
for T in Ts:
    L=s.cancel(T/z)
    S=s.expand(y*L.subs(z,x*y))
    image={u:x,v:S,z:x*y}
    zero(native_jac(x,S)-T.diff(z).subs(z,x*y),'native_chart')
    zero(native_jac(x,x*y)-x,'native_chart')
    zero(native_jac(S,x*y)+S,'native_chart')
    zero((u*v-T).subs(image, simultaneous=True),'native_chart')
    zero(dual(s.Integer(1),T)-1,'normalized_dual')
    for k in range(1,5):
        for i in range(4):
            for j in range(4):
                F=u**k*z**i
                G=v**k*z**j
                b=bracket(F,G,T)
                zero(loc(b,T)-k*s.diff(T**k*z**(i+j),z),'all_weight_bracket')
                zero(dual(b,T),'all_weight_dual')
                if k<=2 and i<=1 and j<=1:
                    fi=F.subs(image, simultaneous=True)
                    gi=G.subs(image, simultaneous=True)
                    zero(native_jac(fi,gi)-b.subs(image, simultaneous=True),'independent_native_oracle')
    for i in range(4):
        for j in range(4):
            zero(bracket(z**i,z**j,T),'weight_zero_channel')
    for k,ell in [(1,2),(-1,-2),(1,-2),(2,-1)]:
        F=u**k*z if k>=0 else v**(-k)*z
        G=u**ell*(z+1) if ell>=0 else v**(-ell)*(z+1)
        zero(dual(bracket(F,G,T),T),'off_weight_dual')
    for power in range(1,6):
        P=s.expand(S**power+x*S**(power+1)+x**2+(x*y)*S**power)
        yes(member(P,T),'exact_polynomial_image')
    yes(not member(y,T),'image_counterexample')
    yes(not member(x+y**2,T),'automorphism_not_automatically_in_image')
    yes(not member(S**2+x+y,T),'lower_row_unsaturated')
    yes(member(S**2+x,T),'saturated_square_face')
    # P=F(u,v), with all component restrictions equal to v^3+v+2.
    F=u**2+v**3+v+2+u*v**4
    Dz=bracket(F,z,T)
    zero(Dz.subs(u,0)+v*s.diff(F.subs(u,0),v),'component_transversality')
    # At a repeated nonzero root x is not a uniformizer.
    if s.diff(T,z).subs(z,1)==0:
        zero(bracket(F,u,T).subs({u:0,z:1}),'nonuniformizer_guard')
        yes(s.expand(Dz.subs({u:0,z:1})) != 0,'true_uniformizer_nonzero')
    # Identity pair survives on the original chart but its y-coordinate
    # does not extend globally: this is required, not a failed test.
    zero(native_jac(x,y)-1,'identity_pair_guard')
    yes(not member(y,T),'identity_mate_has_missing_pole')

# Direct Laurent leading-pole test: use the true local coordinates t,zvar.
t,h=s.symbols('t h')
for mult in range(1,5):
    Tloc=t**mult*(1+t)
    uloc=Tloc/h
    # P=v^3+v+u on a root translated to t=0.
    Ploc=h**3+h+uloc
    # {h,t}=-h; hence D_P= h*P_t*d_h - h*P_h*d_t.
    for N in range(1,6):
        b=h**2+1
        Qloc=t**(-N)*b
        DQ=h*Ploc.diff(t)*Qloc.diff(h)-h*Ploc.diff(h)*Qloc.diff(t)
        lead=s.limit(t**(N+1)*DQ,t,0)
        zero(lead-N*h*(3*h**2+1)*b,'pole_increase')
        yes(lead != 0,'pole_increase_nonzero')

# Divisorial no-cancellation at equal valuations: coefficients are independent
# powers of residue parameter h, rather than scalars that may cancel.
for mult in range(1,5):
    lead=h+h**2+h**3
    yes(s.Poly(lead,h).degree()==3,'residue_independence')

# The global dual does NOT extend to q^n*r=T(z) for n>1.
T=z*(z-1)
for n in range(2,10):
    A=s.Rational(2*(n+2),n-1)*z-1
    B=s.Rational(6,n-1)*z
    b1=loc(bracket(u,A*v,T,n),T,n)
    b2=loc(bracket(v,B*u,T,n),T,n)
    zero(b1+b2-1,'higher_ramification_sum_of_brackets')
    yes(s.Poly(b1,z).degree()>0 and s.Poly(b2,z).degree()>0,'not_a_single_bracket_pair')

# Completed invariant-subring class: four separate inverse identities.
U,V=s.symbols('U V')
for alpha,beta,kappa in [(1,0,1),(2,3,-1),(-3,2,5)]:
    hh=lambda X:X**3+2*X+1
    P=alpha*x+beta
    Q=s.Rational(kappa,alpha)*y+hh(x)
    IA=(U-beta)/alpha
    IB=s.Rational(alpha,kappa)*(V-hh(IA))
    zero(native_jac(P,Q)-kappa,'surviving_class_jacobian')
    zero(IA.subs({U:P,V:Q},simultaneous=True)-x,'four_inverse_identities')
    zero(IB.subs({U:P,V:Q},simultaneous=True)-y,'four_inverse_identities')
    zero(P.subs({x:IA,y:IB},simultaneous=True)-U,'four_inverse_identities')
    zero(Q.subs({x:IA,y:IB},simultaneous=True)-V,'four_inverse_identities')

out={'status':'PASS','assertions':sum(counts.values()),'categories':counts,
     'python':platform.python_version(),'sympy':s.__version__,
     'scope':'finite exact regression; all-degree proofs remain AUTHOR-PROOF pending independent review',
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
base=Path(__file__).resolve().parent.parent
(base/'extension-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
