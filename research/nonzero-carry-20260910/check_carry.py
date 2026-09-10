#!/usr/bin/env python3
"""Exact symbolic audit of the full nonzero-carry obstruction.

Uses SymPy only. All Magnus symbols are retained in the identities.
Finite controls are supporting evidence, not independent review.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import sympy as S

checks = Counter()

def check(group, statement):
    if not statement:
        raise AssertionError(group)
    checks[group] += 1

def zero(expr):
    return S.cancel(expr) == 0

def quotient(numerator, denominator, variable):
    return S.div(numerator, denominator, variable)[0]

X,Z,Y,D0,L0,E0 = S.symbols('X Z Y D0 L0 E0')
u,v,w,b,c,d,e,m1,m2,m3,m4,m5 = S.symbols('u v w b c d e m1 m2 m3 m4 m5')
a = {r:S.Symbol('a'+str(r).replace('-','m')) for r in range(-5,10)}
a.update({9:S.Integer(1),8:b,7:c,5:u,4:v,3:w,2:d,1:e,
          -1:m1,-2:m2,-3:m3,-4:m4,-5:m5})
F = {i:S.Integer(0) for i in range(1,16)}
for r in range(-5,10):
    for j in range(6):
        for nL in range(j+1):
            nE=j-nL
            block=5*nL+6*nE-r
            if block in F:
                F[block] += (a[r]*S.binomial(S.Rational(r,6),j)
                             *S.binomial(j,nL)*L0**nL*E0**nE)
F={i:S.expand(value) for i,value in F.items()}
written={
1:S.Rational(5,6)*u*E0+S.Rational(3,8)*L0**2+S.Rational(2,3)*v*L0+m1,
2:S.Rational(3,4)*E0*L0+S.Rational(2,3)*v*E0+S.Rational(2,9)*b*L0**2+w*L0/2+m2,
3:S.Rational(3,8)*E0**2+S.Rational(4,9)*b*E0*L0+w*E0/2+S.Rational(7,72)*c*L0**2+d*L0/3+m3,
4:S.Rational(2,9)*b*E0**2+S.Rational(7,36)*c*E0*L0+d*E0/3+e*L0/6+m4,
5:S.Rational(7,72)*c*E0**2+e*E0/6-S.Rational(5,72)*u*L0**2+m5,
6:-S.Rational(5,36)*u*E0*L0-L0**3/16-v*L0**2/9-m1*L0/6,
}
for i in written:
    check('all_column_blocks', zero(F[i]-written[i]))
check('sixth_block_syzygy', zero(F[6]+L0*F[1]/6))
alpha=-S.Rational(9,20)/u
zeta=-S.Rational(6,5)/u
Estar=alpha*X**2-S.Rational(4,5)*v*X/u-S.Rational(6,5)*m1/u+zeta*Z
Fs={i:S.expand(F[i].subs({L0:X,E0:Estar})) for i in range(1,7)}
check('first_and_sixth_substitution', zero(Fs[1]+Z))
check('first_and_sixth_substitution', zero(Fs[6]-X*Z/6))
f=Fs[2].subs(Z,0)
g=S.diff(Fs[2],Z)
q={i:S.factor(quotient(Fs[i],Fs[2],X)) for i in (3,4,5)}
q_exp={
3:(-81*X+160*b*u-72*v)/(360*u),
4:-(486*X*b+320*b**2*u+432*b*v-945*c*u)/(3645*u),
5:-7*c*(243*X+160*b*u+216*v)/(29160*u),
}
kappa={3:alpha,4:-4*b/(15*u),5:-7*c/(60*u)}
f3=S.expand(f).coeff(X,3)
allowed={(2,1),(2,0),(1,1),(1,0),(0,2),(0,1),(0,0)}
for i in (3,4,5):
    check('quotient_formulas', zero(q[i]-q_exp[i]))
    G=S.Poly(S.expand(Fs[i]-q[i]*Fs[2]-Z*q[i]*q[3]),X,Z)
    check('carry_remainder_support', set(G.monoms()) <= allowed)
    check('carry_remainder_coefficient', zero(G.coeff_monomial(X**2*Z)-f3*kappa[i]))
Dnum=Fs[2]+Z*q[3]+alpha*Y
J=Z*q[3]+alpha*Y
K=Z*q[4]+kappa[4]*Y
M=Z*q[5]+kappa[5]*Y
Psi3=S.expand(Z*(Fs[3]+K)-J*Dnum)
Psi5=S.expand(Z*Fs[5]-M*Dnum)
combined=S.Poly(S.expand(Psi5-S.Rational(7,27)*c*Psi3),X,Z,Y)
check('eliminated_carry_support', set(combined.monoms()) <= {(2,1,0),(1,1,0),(0,2,0),(0,1,0)})
B2=combined.coeff_monomial(X**2*Z)
BH=combined.coeff_monomial(Z**2)
check('nonzero_parameter_offset', zero(BH-S.Rational(8,3)*B2-S.Rational(5,27)*u))
N=-8960*b**2*c*u+12096*b*c*v+6615*c**2*u-15309*c*w+19683*e
check('explicit_obstruction_coefficients', zero(B2+(N+18225*u**2)/(262440*u)))
check('explicit_obstruction_coefficients', zero(BH+N/(98415*u)))
# The identities have only powers of u and rational integer denominators.
for coeff in combined.coeffs():
    den=S.denom(S.cancel(coeff))
    check('denominator_scope', not (den.free_symbols - {u}))
# Concrete first-two-block controls with nonzero carries: not scalar survivors.
t=S.symbols('t')
controls=[
    {'beta':9,'s':4,'u':-S.Rational(9,20),'b':-S.Rational(81,32),
     'L':t**4+t,'H':S.Rational(3,4)*t**3},
    {'beta':11,'s':5,'u':-S.Rational(3,40),'b':S.Integer(0),
     'L':t**5-3*t,'H':S.Rational(9,2)*t**4},
    {'beta':5,'s':2,'u':-S.Rational(3,40),'b':S.Integer(0),
     'L':t**2-3,'H':S.Rational(9,2)*t},
]
records=[]
for ctrl in controls:
    par={sym:S.Integer(0) for sym in (u,v,w,b,c,d,e,m1,m2,m3,m4,m5)}
    par.update({u:ctrl['u'],b:ctrl['b']})
    Lt,Ht=ctrl['L'],ctrl['H']
    Ut=S.expand(quotient(Ht**2,Lt,t))
    alpha_t=alpha.subs(par)
    E_t=S.expand(Estar.subs(par).subs({X:Lt,Z:Ht}))
    num=S.expand(Dnum.subs(par).subs({X:Lt,Z:Ht,Y:Ut}))
    Dt,rem=S.div(num,Ht,t)
    check('first_two_block_controls', zero(rem))
    Dt=S.expand(Dt)
    check('first_two_block_controls', S.degree(Dt,t)==ctrl['beta'] and S.LC(S.Poly(Dt,t))==1)
    vals={i:S.expand(F[i].subs(par).subs({L0:Lt,E0:E_t})) for i in range(1,7)}
    quot={i:S.expand(quotient(vals[i],Dt,t)) for i in (2,3,4,5)}
    check('first_two_block_controls', zero(vals[1]+Ht))
    check('first_two_block_controls', zero(quot[2]-Ht))
    check('first_two_block_controls', zero(Ht*Dt-vals[2]-quot[3]))
    for i in (3,4,5):
        expected=S.expand(Ht*q[i].subs(par).subs(X,Lt)+kappa[i].subs(par)*Ut)
        check('exact_carry_controls', zero(quot[i]-expected))
    Wt=S.expand(quot[3]-Ht*q[3].subs(par).subs(X,Lt))
    check('exact_carry_controls', zero(Wt-alpha_t*Ut) and Wt!=0)
    failed=S.expand(quot[5]*Dt-vals[5])
    check('not_full_tail_solutions', failed!=0)
    records.append({'beta':ctrl['beta'],'s':ctrl['s'],'D':str(Dt),'L':str(Lt),'H':str(Ht),'W':str(Wt),
                    'status':'first two block equations only; fifth equation fails'})
result={
    'status':'PASS','checks':sum(checks.values()),'groups':dict(sorted(checks.items())),
    'sympy_version':S.__version__,
    'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'controls':records,
    'scope':'universal symbolic identities and exact partial controls; not independent review or unrestricted JC2',
}
print(json.dumps(result,sort_keys=True,indent=2))
