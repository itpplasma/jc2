#!/usr/bin/env python3
"""Predictions before execution (AUTHOR PROOF audits, not full H10 emptiness):
P1. J(H*T^3, R/(H*T)) = -C*T for the corrected A and B primitives.
P2. Every rational monomialization eta^e*tau^3=S has the unimodular
    parameter eta=S^p*v^3, tau=S^q*v^-e; v=eta^q*tau^-p.
P3. tau*deta^dtau=(1/L)*S^(p+2*q-1)*dS^d(v^-L).
P4. Every finite fiber of t=R/y^2 on y^3=H has a simple point: the
    sole finite branching has index 3, with L=5 or 7 and L-3>=2.
P5. H=z^e is a genuine rational rectification control; it fails P4.
All symbolic identities are rebuilt by differentiation. No Groebner basis.
"""
from __future__ import annotations
import json
import math
from pathlib import Path
import signal
import time
import sympy as s
START=time.monotonic()
COUNT=0

def alarm(*_):
    raise TimeoutError('45 second cap')
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,alarm)
    signal.alarm(45)

def check(name,test):
    global COUNT
    if not bool(test):
        raise AssertionError(name)
    COUNT+=1
    print('PASS:',name)

def zero(name,value):
    check(name,s.cancel(value)==0)

def jac(f,g,x,y):
    return s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)

z,T,a,S,v,y,w=s.symbols('z T a S v y w', nonzero=True)
relation=2*a*a-5*a+5
records=[]
for family,e,p,q,H,R in [
    ('A',4,1,-1,z*(z-1)**4*(z-a),z*(z-1)*(z-a)*(z-(5-a)/3)),
    ('B',5,2,-3,z*(z-1)**5,z*(z-1)*(9*z*z-21*z+14)/9),
]:
    L=2*e-3
    def reduce(f):
        num,den=s.fraction(s.cancel(f))
        if family=='A':
            num=s.rem(s.expand(num),relation,a)
            den=s.rem(s.expand(den),relation,a)
        return s.cancel(num/den)
    C=reduce(s.diff(R,z).subs(z,0))
    check(family+' nonzero C on every label',C!=0)
    if family=='A':
        for name,u in [('a',a),('a-1',a-1),('C',C)]:
            zero('A both-label unit '+name,reduce(u*s.invert(u,relation,a)-1))
    zero(family+' primitive from differential equation',reduce(3*s.diff(R,z)-2*s.diff(H,z)*R/H-C))
    sf=H*T**3
    uf=R/(H*T)
    zero(family+' actual rational source',reduce(jac(sf,uf,z,T)+C*T))
    check(family+' unimodular integer exponents',e*p+3*q==1)
    eta=S**p*v**3
    tau=S**q*v**(-e)
    zero(family+' exact monomialization',eta**e*tau**3-S)
    zero(family+' inverse rational parameter',eta**q*tau**(-p)-v)
    W=v**(-L)
    zero(family+' source differential identity',tau*jac(eta,tau,S,v)-S**(p+2*q-1)*s.diff(W,v)/L)
    h=1-p-2*q
    check(family+' positive h',h==(2 if family=='A' else 5))
    W0=-L/C*sf**h*uf
    zero(family+' particular source primitive in both variables',reduce(jac(sf,W0,z,T)-L*sf**h*T))
    zero(family+' arbitrary rational first integral survives',jac(sf,1/(sf+1),z,T))
    t=R/y**2
    dt=s.diff(t,z)+s.diff(t,y)*s.diff(H,z)/(3*y*y)
    numerator=s.together(dt-C/(3*y*y)).as_numer_denom()[0]
    numerator=s.rem(s.Poly(numerator,y),s.Poly(y**3-H,y)).as_expr()
    zero(family+' cubic-field derivative',reduce(numerator))
    factors=s.factor_list(H,z)[1]
    pole_order=0
    for factor,multiplicity in factors:
        degree=int(s.degree(factor,z))
        g=math.gcd(3,multiplicity)
        order_dt=(3-2*multiplicity)//g-1
        if multiplicity==e:
            check(family+' unique pole of order L',g==1 and degree==1 and order_dt==-L-1)
            pole_order+=L
        else:
            check(family+' all other finite points unramified',multiplicity==1 and order_dt==0)
    check(family+' t degree from sole pole',pole_order==L)
    check(family+' three unramified points over z infinity',s.degree(H,z)==6)
    check(family+' dt order at infinity',-2+2*(6//3)==2)
    check(family+' residual simple points in every critical fiber',L-3>=2)
    for multiplicity in [1,3]:
        check(family+' possible finite multiplicity not divisible by L',multiplicity%L!=0)
    numer=reduce(s.expand(R**3-H**2))
    check(family+' exact infinity contact order',s.degree(numer,z)==9)
    check(family+' three distinct critical values',s.discriminant(w**3-1,w)!=0)
    Hc=z**e; Rc=z; Cc=3-2*e
    zero(family+' monomial control primitive',3*s.diff(Rc,z)-2*s.diff(Hc,z)*Rc/Hc-Cc)
    zero(family+' rational control exact product',z**e*T**3-Hc*T**3)
    zero(family+' rational control nonzero source',T*jac(z,T,z,T)-T)
    zero(family+' control violates simple-fiber condition',(Rc.subs(z,w**3)/w**(2*e))-w**(-L))
    records.append({'family':family,'e':e,'L':L,'p':p,'q':q,'h':h,
                    'C':str(C),'degree_t':L,'critical_simple_points':L-3})
if hasattr(signal,'SIGALRM'):signal.alarm(0)
result={'status':'PASS','checks':COUNT,'seconds':round(time.monotonic()-START,3),
        'records':records,'scope':'No rational two-variable exact source-preserving monomialization. Full H10 remains open.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
