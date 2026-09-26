#!/usr/bin/env python3
"""Exact corroboration of two author proofs; NOT independent review.

Finite deterministic examples test all valuation regimes, genuinely mixed beta,
parameter degeneracies and failed hypotheses. The all-degree claims are proved
in the companion Markdown, not by this finite set. Requires Python 3 + SymPy.
"""
from __future__ import annotations
import json
from math import gcd
from pathlib import Path
import sympy as sp

x,y,u,c,w=sp.symbols('x y u c w')
checks: list[str]=[]
cases: list[dict]=[]

def check(name: str, value: bool) -> None:
    if not bool(value):
        raise AssertionError(name)
    checks.append(name)

def laurent_rows(expr, variable=u):
    ans={}
    for term in sp.Add.make_args(sp.expand(expr)):
        exponent=term.as_powers_dict().get(variable,sp.Integer(0))
        if not exponent.is_Integer:
            raise ValueError('Nonintegral Laurent exponent')
        k=int(exponent)
        ans[k]=ans.get(k,0)+term/variable**k
    return {k:sp.expand(v) for k,v in ans.items() if sp.expand(v)!=0}

def leading(expr, variable=u):
    rows=laurent_rows(expr,variable)
    if not rows: return sp.oo,sp.Integer(0)
    k=min(rows)
    return k,rows[k]

def polynomial_part(expr):
    rows=laurent_rows(expr,x)
    return sp.expand(sum(x**i*row for i,row in rows.items() if i>=0))

def pull(expr, q:int, e:int, beta):
    n=q+e
    yimage=-sum(co*u**(n-j[0]) for j,co in sp.Poly(beta,w).terms())+u**n*c
    return sp.expand(expr.subs({x:u**(-q),y:yimage},simultaneous=True))

def normalized_norm(q:int,e:int,beta):
    raw=sp.resultant(w**q-x,w**(q+e)*y+beta,w)
    lc=sp.Poly(raw,y).LC()
    # Normalize monicity explicitly; do not trust a resultant orientation sign.
    return sp.expand(raw/lc)

def companion_norm(q:int,e:int,beta):
    W=sp.zeros(q)
    for j in range(q-1): W[j+1,j]=1
    W[0,q-1]=x
    phi=sp.zeros(q)
    for (j,),co in sp.Poly(beta,w).terms():
        quotient,remainder=divmod(j-(q+e),q)
        phi-=co*x**quotient*W**remainder
    return sp.expand(phi.charpoly(y).as_expr())

def jac(f,g):
    return sp.expand(sp.diff(f,x)*sp.diff(g,y)-sp.diff(f,y)*sp.diff(g,x))

# All three signs of sigma are included; e=1 tests the algebraic boundary.
# Every dense beta contains multiple residue classes and has beta_e=0.
for q,e,r in [(2,1,3),(2,2,3),(2,2,5),(3,2,2),(3,2,4),
              (3,3,4),(4,2,3),(4,3,5),(5,2,3),(5,3,4)]:
    assert gcd(q,r)==1 and e<=min(q,r)
    n=q+e
    beta=sum(sp.Integer((j%3)+1)*(-1)**j*w**j for j in range(1,n+r+1) if j!=e)
    G=normalized_norm(q,e,beta); H=polynomial_part(G); E=sp.expand(G-H)
    sigma=n-(q-1)*r
    a=-sp.Poly(beta,w).LC()
    label=f'q{q}-e{e}-r{r}'
    check(label+'-monic',sp.Poly(H,y).LC()==1 and sp.degree(H,y)==q)
    check(label+'-polynomial',H.is_polynomial(x,y))
    check(label+'-zero-residue-coefficient',sp.Poly(beta,w).coeff_monomial(w**e)==0)
    # A structurally different norm oracle (multiplication in C(x)[w]/(w^q-x)).
    check(label+'-companion-norm',sp.expand(G-companion_norm(q,e,beta))==0)
    pg=pull(G,q,e,beta); ph=pull(H,q,e,beta); pe=pull(E,q,e,beta)
    vg,lg=leading(pg); vh,lh=leading(ph); ve,le=leading(pe)
    check(label+'-full-norm-order',vg==sigma)
    check(label+'-full-norm-leading',sp.expand(lg-q*a**(q-1)*c)==0)
    check(label+'-discarded-bound',ve>=sigma)
    check(label+'-H-order',vh==sigma)
    check(label+'-H-affine-residue',sp.expand(sp.diff(lh,c)-q*a**(q-1))==0 and sp.diff(lh,c,2)==0)
    check(label+'-trace-hole',sp.expand(laurent_rows(E,x).get(-1,0)).coeff(y,q-1)==0)
    # Verify the exact low-band support, with no cancellation shortcut.
    for k,row in laurent_rows(E,x).items():
        if k>=0: continue
        for (j,),co in sp.Poly(row,y).terms():
            check(label+f'-band-a{-k}-j{j}',q*(-k)-r*j>=sigma)
    cases.append({'q':q,'e':e,'r':r,'sigma':sigma,
                  'H_terms':len(sp.Add.make_args(H)), 'residue':str(lh)})

# A whole five-parameter mixed q=3,e=2,r=2 family, not a numerical sample.
A,B,C,U,T=sp.symbols('A B C U T')
beta=A*w+B*w**3+C*w**4+U*w**6+T*w**7
G=normalized_norm(3,2,beta); H=polynomial_part(G)
expected=y**3-3*T*U*x*y-3*(B*T+C*U)*y+T**3*x**2+(U**3+3*C*T**2)*x+3*A*T**2+3*B*U**2+3*C**2*T
check('symbolic-mixed-H',sp.expand(H-expected)==0)
check('symbolic-mixed-norm-oracle',sp.expand(G-companion_norm(3,2,beta))==0)
order,lc=leading(pull(H,3,2,beta))
check('symbolic-mixed-order',order==1)
check('symbolic-mixed-affine-residue',sp.expand(lc-3*T*(T*c-A*U-B*C))==0)
# T is nonzero in the theorem; A,B,C,U may vanish without removing c slope.
check('symbolic-degenerate-lower-coefficients',sp.expand(lc.subs({A:0,B:0,C:0,U:0})-3*T*T*c)==0)

# Whole-source Gauss normal form: exact tied terms, and explicit divisibility.
q,e=3,2; beta=w+w**3+2*w**4+w**6+w**7
G=normalized_norm(q,e,beta); H=polynomial_part(G)
F=x*H**3+y*H**2+2*H
vf,_=leading(pull(F,q,e,beta))
check('gauss-tied-rows',vf==min(-3+3,-2+2,1))
check('gauss-tied-not-zero',pull(F,q,e,beta)!=0)
check('regular-H',leading(pull(H,q,e,beta))[0]>=0)
check('regular-xH3',leading(pull(x*H**3,q,e,beta))[0]>=0)
check('contracted-curve-J',sp.rem(jac(H,x*H**3),H,y)==0)
check('regular-control-is-not-Keller',not jac(H,x*H**3).is_number)
check('positive-plane-control-outside-intersection',jac(x,y)==1 and leading(pull(x,q,e,beta))[0]<0)

# Source shears remove precisely beta terms j=n+k*q, with the full identity.
q,e=5,2;n=q+e
beta=2*w**19+3*w**17+5*w**12+7*w**7+w**6+w
shift=sum(co*x**((j-n)//q) for (j,),co in sp.Poly(beta,w).terms() if j>=n and (j-n)%q==0)
reduced=sp.expand(beta-w**n*shift.subs(x,w**q))
check('source-shear-J',jac(x,y+shift)==1)
check('source-shear-exact-chart',sp.expand(pull(y+shift,q,e,beta)-pull(y,q,e,reduced))==0)
check('source-shear-removes-all-divisible-poles',all(not(j>=n and (j-n)%q==0) for (j,),co in sp.Poly(reduced,w).terms()))
check('source-shear-preserves-residue',sp.Poly(reduced,w).coeff_monomial(w**e)==sp.Poly(beta,w).coeff_monomial(w**e))

# Deliberately broken hypotheses must NOT pass the claimed leading formula.
bad_beta=w**7+w**2
badH=polynomial_part(normalized_norm(3,2,bad_beta))
check('mutated-beta-e-fails',leading(pull(badH,3,2,bad_beta))[0] < 1)
bad_beta=w**6+w
badH=polynomial_part(normalized_norm(3,2,bad_beta))
check('short-pole-fails-band',leading(pull(badH,3,2,bad_beta))[0] < 3)
bad_beta=w**8+w
badH=polynomial_part(normalized_norm(4,2,bad_beta))
vv,ll=leading(pull(badH,4,2,bad_beta))
check('noncoprime-not-naive-affine',vv!=0 or sp.diff(ll,c)!=4*(-1)**3)
# The exact low-band criterion can detect the short-pole obstruction.
badG=normalized_norm(3,2,w**6+w); badE=sp.expand(badG-polynomial_part(badG))
check('short-pole-has-forbidden-norm-coefficient',any(3*(-a)-j<3 for a,row in laurent_rows(badE,x).items() for (j,),co in sp.Poly(row,y).terms()))

# Face-phase interface tests (not full W16 realizations).
def weighted_part(F,r,s):
    terms=sp.Poly(sp.expand(F),x,y).terms()
    d=max(r*i+s*j for (i,j),co in terms)
    return d,sp.expand(sum(co*x**i*y**j for (i,j),co in terms if r*i+s*j==d))
P=x+y*y; Q=y+P*P
check('phase-positive-Keller-control',jac(P,Q)==1)
for r,s in [(1,1),(2,1),(3,1),(1,3),(0,1),(1,0)]:
    dp,pv=weighted_part(P,r,s); dq,qv=weighted_part(Q,r,s)
    check(f'phase-positive-ratio-{r}-{s}',dq==2*dp and dp>0)
    check(f'phase-positive-common-constant-{r}-{s}',sp.expand(qv-pv**2)==0)
    dt,_=weighted_part(Q-P**2,r,s)
    check(f'phase-positive-remainder-{r}-{s}',dt<2*dp)
P=x*x+y*y;Q=x**3+2*y**3
_,px=weighted_part(P,2,1); _,qx=weighted_part(Q,2,1)
_,py=weighted_part(P,1,2); _,qy=weighted_part(Q,1,2)
check('phase-hostile-x-constant',sp.expand(qx**2-px**3)==0)
check('phase-hostile-y-constant',sp.expand(qy**2-4*py**3)==0)
check('phase-hostile-full-J-fails',not jac(P,Q).is_number)
_,pt=weighted_part(P,1,1);_,qt=weighted_part(Q,1,1)
check('phase-hostile-tie-ray-fails',jac(pt,qt)!=0)
# Rational degree ratio is insufficient without the tie-ray full-J condition.

report={'status':'PASS','sympy':sp.__version__,'checks_passed':len(checks),
        'scope':'Finite exact corroboration only; universal proofs require independent review.',
        'cases':cases,'checks':checks}
Path(__file__).with_suffix('.checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('checks','cases')},indent=2))
