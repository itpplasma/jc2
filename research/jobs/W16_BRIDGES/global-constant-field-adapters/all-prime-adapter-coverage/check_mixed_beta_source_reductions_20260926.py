#!/usr/bin/env python3
"""Exact finite checks of the mixed-beta proofs; not independent review.

No search cutoff is used to claim an all-degree exclusion. The universal
claims are proved in mixed-beta-source-reductions-20260926.md.
"""
from __future__ import annotations
from fractions import Fraction as Q
from math import gcd
import json
from pathlib import Path
import sympy as sp

x,y,u,c,s=sp.symbols('x y u c s')
checks=[]
def check(name, condition):
    if not bool(condition):
        raise AssertionError(name)
    checks.append(name)
def jac(f,g):
    return sp.expand(sp.diff(f,x)*sp.diff(g,y)-sp.diff(f,y)*sp.diff(g,x))
def laurent_terms(f):
    out={}
    for term in sp.Add.make_args(sp.expand(f)):
        k=int(term.as_powers_dict().get(u,0))
        out[k]=sp.expand(out.get(k,0)+term/u**k)
    return {k:v for k,v in out.items() if v!=0}
def val(f):
    terms=laurent_terms(f)
    if not terms:
        raise ValueError('Zero has no finite valuation')
    n=min(terms)
    return n, terms[n]

# A: all-degree Gauss-valuation lemma, exercised on three threshold cases.
# b is the beta residue in 1..q; p=q+e-b; d=q/gcd(q,p).
cases=[(2,1,2,1),(2,1,2,2),(2,1,2,3),
       (3,2,3,1),(3,2,3,2),(3,2,1,2),(3,2,1,3),
       (2,3,2,3),(2,3,2,4),(2,3,2,5),
       (4,3,4,1),(4,3,4,2),(4,2,4,1), # nonprimitive leading slope
       (4,2,4,2),(5,3,4,1)]
for q,e,b,m in cases:
    p=q+e-b; g=gcd(q,p); d=q//g; h=p//g
    assert d>=2 and m*(d-1)>=h
    a=1+2*x**m
    if m>1:
        a+=x**(m-1)
    quotient,remainder=sp.div(sp.Poly(a**d,x),sp.Poly(x**h,x))
    H=y**d-(-1)**d*quotient.as_expr()
    yp=u**p*(-a.subs(x,u**(-q))+u**b*c)
    sub={x:u**(-q),y:yp}
    Hp=sp.expand(H.subs(sub,simultaneous=True))
    sigma=q*(h-m*(d-1))+b
    tau=d*m-h
    n,L=val(Hp)
    prefix=f'q{q}e{e}b{b}m{m}'
    check(prefix+'-monic',sp.Poly(H,y).LC()==1)
    check(prefix+'-leading-order',n==sigma)
    check(prefix+'-leading-c',sp.diff(L,c)==d*(-1)**(d-1)*2**(d-1))
    check(prefix+'-source-y-order',val(yp)[0]==-g*tau)
    check(prefix+'-chart-jacobian',sp.expand(sp.diff(u**(-q),u)*sp.diff(yp,c)+q*u**(e-1))==0)
    # Independent substitution oracle, with tied leading orders permitted.
    bank=[]
    for i,j,k in ((0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,0,1),(0,d-1,2),(2,0,2)):
        M=x**i*y**j*H**k
        Mp=sp.expand(M.subs(sub,simultaneous=True))
        predicted=-q*i-g*tau*j+sigma*k
        check(prefix+f'-term-{i}{j}{k}',val(Mp)[0]==predicted)
        bank.append((M,predicted))
    combo=sum((j+1)*entry[0] for j,entry in enumerate(bank))
    check(prefix+'-sum-no-cancellation',val(combo.subs(sub,simultaneous=True))[0]==min(v for _,v in bank))
    if sigma>0:
        K=(q+sigma-1)//sigma
        P=H**K; R=x*H**K
        check(prefix+'-regular-nonzero-J-control',val(P.subs(sub,simultaneous=True))[0]>=0 and val(R.subs(sub,simultaneous=True))[0]>=0 and jac(P,R)!=0)
        check(prefix+'-J-divisible-by-H',sp.rem(jac(P,R),H,y)==0)
    elif sigma==0:
        check(prefix+'-rank-one-control',val(Hp)[0]==0 and jac(H,H**2)==0)
    else:
        check(prefix+'-H-has-pole',val(Hp)[0]<0)

# B: simple-pole adapter. Sparse exact Laurent arithmetic in (u,c) avoids
# expensive global series expansion. Every coefficient is a Fraction.
def add(A,B):
    D=dict(A)
    for k,v in B.items():
        D[k]=D.get(k,Q(0))+v
        if not D[k]: del D[k]
    return D
def scale(A,a):
    return {k:v*Q(a) for k,v in A.items() if v*Q(a)}
def mul(A,B):
    D={}
    for (i,j),a in A.items():
        for (k,l),b in B.items():
            key=(i+k,j+l)
            D[key]=D.get(key,Q(0))+a*b
    return {k:v for k,v in D.items() if v}
def power(A,n):
    R={(0,0):Q(1)}
    for _ in range(n): R=mul(R,A)
    return R
def coefficient(A,k):
    return {j:v for (i,j),v in A.items() if i==k}
def expression(A):
    return sum(sp.Rational(v.numerator,v.denominator)*u**i*c**j for (i,j),v in A.items())

adapters=[]
for q,e in ((2,2),(3,2),(4,2),(5,2),(2,3),(3,3),(4,4)):
    n=q+e; lam=Q(2)
    for mutated in (False,True):
        bet={j:Q((j%3)-1) for j in range(1,n+2)}
        bet[n+1]=lam; bet[e]=Q(3) if mutated else Q(0)
        Y={(n,1):Q(1)}
        for j,a in bet.items():
            if a: Y=add(Y,{(n-j,0):-a})
        X={(-q,0):Q(1)}
        powers=[power(Y,j) for j in range(q+e+2)]
        T0=dict(X); f={}
        for j in range(q,-1,-1):
            coeff=coefficient(T0,-j)
            check(f'adapter-{q}-{e}-{mutated}-pole-{j}-constant',not any(k>0 for k in coeff))
            a=coeff.get(0,Q(0))/(-lam)**j
            f[j]=a
            T0=add(T0,scale(powers[j],-a))
        check(f'adapter-{q}-{e}-{mutated}-t-positive',not T0 or min(i for i,j in T0)>0)
        Z=mul(powers[e+1],T0); aa={}
        for j in range(1,e+1):
            k=e+1-j; coeff=coefficient(Z,-k)
            check(f'adapter-{q}-{e}-{mutated}-a{j}-constant',not any(r>0 for r in coeff))
            aa[j]=coeff.get(0,Q(0))/(-lam)**k
            Z=add(Z,scale(powers[k],-aa[j]))
        const=coefficient(Z,0)
        check(f'adapter-{q}-{e}-{mutated}-a1-residue',aa[1]==q*bet[e])
        check(f'adapter-{q}-{e}-{mutated}-C-regular',min(i for i,j in Z)>=0)
        check(f'adapter-{q}-{e}-{mutated}-residue-affine',set(const)<={0,1} and const.get(1)==q*(-1)**(e+1)*lam**e)
        fs=sum(sp.Rational(v.numerator,v.denominator)*y**j for j,v in f.items())
        check(f'adapter-{q}-{e}-{mutated}-source-coordinate-J',jac(y,x-fs)==-1)
        # C*=s^(e+1)t-sum a_j s^(e+1-j) is an exact source identity.
        t=x-fs
        Cs=y**(e+1)*t-sum(sp.Rational(v.numerator,v.denominator)*y**(e+1-j) for j,v in aa.items())
        v,cc=sp.symbols('v cc')
        tnew=v**(e+1)*cc+sum(sp.Rational(a.numerator,a.denominator)*v**j for j,a in aa.items())
        check(f'adapter-{q}-{e}-{mutated}-exact-new-chart',sp.expand(Cs.subs({x:tnew+fs.subs(y,1/v),y:1/v},simultaneous=True))-cc==0)
        adapters.append({'q':q,'e':e,'mutated_beta_e':mutated,'a1':str(aa[1]),'a2':str(aa.get(2)),'residue_slope':str(const.get(1))})

# C: symbolic ramified q=3,e=2 mixed-beta adapter, including both branches.
A,B,C,T=sp.symbols('A B C T', nonzero=True)
yp=-T/u-C*u-B*u**2-A*u**4+c*u**5
H=y**3+T**3*x-3*T*C*y+3*T**2*B
Hp=sp.expand(H.subs({x:u**(-3),y:yp},simultaneous=True))
ht=laurent_terms(Hp)
alpha=-3*T**3*(A*T+B*C)
check('q3e2-H-leading-u2',sp.expand(ht[2]+3*T*(A*T+B*C))==0)
check('q3e2-H-next-u3',ht[3]==3*T**2*c-3*B**2*T-C**3)
check('q3e2-source-coordinate',jac(y,H)==-T**3)
Cp=sp.expand(yp**3*Hp-alpha*yp)
check('q3e2-Cstar-regular',val(Cp)[0]>=0)
check('q3e2-Cstar-residue-slope',sp.diff(laurent_terms(Cp)[0],c)==-3*T**5)
mut=Hp.subs(A,-B*C/T)
check('q3e2-collapsing-branch',val(mut)[0]==3 and sp.diff(val(mut)[1],c)==3*T**2)
# The selected chart itself is nonempty and contains two functions with
# nonconstant Jacobian; it is not being marked empty by the adapter.
P=y; R=x**3*y+x
check('selected-control-in-chart',sp.expand(P.subs({x:1/u,y:u**3*c-u**2},simultaneous=True)).is_polynomial(u,c) and sp.expand(R.subs({x:1/u,y:u**3*c-u**2},simultaneous=True)).is_polynomial(u,c))
check('selected-control-not-Keller',jac(P,R)==-3*x**2*y-1)
# Mutation: without transcendental leading residue, Gauss no-cancellation fails.
Hbad=y**2+x
bad=(Hbad-2*x).subs({x:u**-2,y:u**-1+u**2*c},simultaneous=True)
check('constant-residue-mutation',val(Hbad.subs({x:u**-2,y:u**-1+u**2*c},simultaneous=True))[0]==-2 and val(bad)[0]==1) # a false Gauss rule predicts -2

report={'status':'PASS','checks_passed':len(checks),'scope':'finite exact corroboration; not independent mathematical review','sympy':sp.__version__,'simple_pole_adapters':adapters,'checks':checks}
Path(__file__).with_suffix('.checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('checks','simple_pole_adapters')},indent=2))
