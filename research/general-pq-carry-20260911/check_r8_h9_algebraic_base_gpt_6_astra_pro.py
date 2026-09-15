#!/usr/bin/env python3
"""R8-5 algebraic-base exclusion: definition-based exact regressions.
Predictions, frozen before execution:
P1. Complete contact brackets and both Euler identities hold, including
    the opposite angular-order orientation and unit-normal depression.
P2. In the depressed unit-normal contact, V^2=w(y), alpha=-2/(3*w'*V^(a+3))
    produces rational P,Q with Jacobian ONE. Their highest x coefficient
    has a pole; A^2*(w')^4*w^4=16/81, not a polynomial-unit certificate.
P3. On noncyclic/positive-genus curve models V^j=w(y), implicit
    differentiation preserves the contact source and the coefficient
    identity. Polynomiality or coefficient descent fails, as predicted.
P4. Every exact positive contact parameter in the bounded arithmetic box
    satisfies Z>jE; checks supplement, not prove, the universal argument.
No Groebner bases, floating point, network, or external repository imports.
"""
from __future__ import annotations
import math
import time
import sympy as S

START = time.monotonic()
COUNT = 0
x,y,z,t,v = S.symbols('x y z t v')

def require(ok, label):
    global COUNT
    if not bool(ok):
        raise AssertionError(label)
    COUNT += 1

def eq(f,g,label):
    require(S.cancel(f-g)==0,label)

def jac(f,g,a,b):
    return S.diff(f,a)*S.diff(g,b)-S.diff(f,b)*S.diff(g,a)

def family(p,m,E):
    if p<1 or m<2 or E<2 or math.gcd(p,m)!=1:
        raise ValueError('Invalid contact family parameters')
    b=m*E-1; a=m*(E-1)-1; n=p*b
    if n<=m:
        raise ValueError('Contact indices must satisfy m<n')
    X=z**b*t**a
    coeff=[S.Integer(1)]
    for k in range(1,p*E+1):
        coeff.append(coeff[-1]*S.Rational(m*(p*E-k+1),m*k-p))
    H=z*t*(1+X)
    K=t**p*sum(c*X**k for k,c in enumerate(coeff))
    return H,K,(a,b,m,n,1,E,E-1,p,S.Integer(p))

def audit_contact(H,K,data):
    a,b,m,n,D,E,W,p,C=data
    eq(jac(H,K,z,t),C*t**p,'Full defining contact bracket')
    eq(-a*z*S.diff(H,z)+b*t*S.diff(H,t),m*D*H,'H weighted Euler')
    eq(-a*z*S.diff(K,z)+b*t*S.diff(K,t),n*D*K,'K weighted Euler')
    eq(n*D*K*S.diff(H,z)-m*D*H*S.diff(K,z),b*C*t**(p+1),
       'No-common-zero certificate from derivatives')
    Z=(p+1)*E-W
    for l,F in ((m,H),(n,K)):
        c0=S.expand(F).subs(z,0)
        if c0!=0:
            j=S.degree(c0,t)
            require(j>0 and b*j==l*D and Z>j*E,'Chosen constant-row budget')
    require(S.degree(H,z)==m*E and S.degree(K,z)==n*E,'Physical top degrees')
    return Z

contacts=[]
for args in ((1,2,2),(1,2,3),(2,3,2),(3,2,2)):
    H,K,data=family(*args)
    audit_contact(H,K,data)
    contacts.append((H,K,data))
# The order-zero component is H, not K; the opposite orientation is retained.
H=t*(1+z*z*t); K=z*t*t*(1+S.Rational(2,3)*z*z*t)
audit_contact(H,K,(1,2,2,3,1,1,1,2,-1))
# The admissible b=1 depression preserves source and removes z^(mE-1).
for a in (1,3,10):
    X=z*t**a+1
    H=t*t*(X*X+1); K=t**3*(X**3+S.Rational(3,2)*X)
    data=(a,1,2,3,1,1,a+1,a+4,-3)
    audit_contact(H,K,data)
    Hd=S.expand(H.subs(z,z-t**(-a)))
    Kd=S.expand(K.subs(z,z-t**(-a)))
    audit_contact(Hd,Kd,data)
    eq(Hd.coeff(z,1),0,'Depression removes subleading angular coefficient')
    eq(Hd.subs(z,0),t*t,'Depressed order-zero row')
    require(Kd.subs(z,0)==0,'Other component-zero stratum retained')

# Entire rational pullbacks over a genuinely branched curve model.
# Calculations use explicit descended functions, not the product formula.
for w in (y,y*y+y+1,y**3-y+1,(y-1)**3*(y+2)**2):
    wp=S.diff(w,y)
    R=-2*x/(3*w*wp)
    P=R*R+w
    Q=R**3+S.Rational(3,2)*w*R
    eq(jac(P,Q,x,y),1,'Actual rational descended pair has unit source')
    A=S.Poly(P,x).nth(2)
    eq(A*A*wp**4*w**4,S.Rational(16,81),'Exact obstructed polynomial product')
    require(S.degree(S.denom(S.cancel(A)),y)>0,'Highest coefficient has finite poles')
    chi=(y+2)/(y-3)
    Ps=P.subs(x,x+chi); Qs=Q.subs(x,x+chi)
    eq(jac(Ps,Qs,x,y),1,'Rational source shear preserves full bracket')
    Ap=S.Poly(Ps,x)
    eq(Ap.nth(1)/(2*Ap.nth(2)),chi,'Coefficient ratio recovers the complete shear')
    eq(Ps.subs(x,-chi),w,'Order-zero coefficient descends after recovered shear')

# Implicit algebraic-field differentiation with v^j=w(y).
def reduce_zero(expr,j,w,label):
    num,den=S.fraction(S.cancel(expr))
    rel=v**j-w
    require(S.rem(num,rel,v)==0,label)
    require(S.rem(den,rel,v)!=0,label+' has nonzero denominator')

def dy(expr,j,w):
    return S.diff(expr,y)+S.diff(w,y)/(j*v**(j-1))*S.diff(expr,v)

# Positive-genus curve v^2=y^3-y+1; the defining source is computed implicitly.
a=1; w=y**3-y+1; j=2; wp=S.diff(w,y)
alpha=-S.Rational(2,3)/(wp*v**(a+3))
X=alpha*x*v**a
P=v*v*(X*X+1); Q=v**3*(X**3+S.Rational(3,2)*X)
reduce_zero(S.diff(P,x)*dy(Q,j,w)-dy(P,j,w)*S.diff(Q,x)-1,j,w,
            'Implicit derivative on a positive-genus cover')
A=S.Poly(P,x).nth(2)
reduce_zero(A**j*wp**4*w**4-S.Rational(16,81),j,w,'Implicit coefficient product')

# A non-unit-normal contact with j=2 may fail descent even before poles.
H,K,data=contacts[2]
a,b,m,n,D,E,W,p,C=data; w=y**3-y+1; j=2; wp=S.diff(w,y)
alpha=j/(C*wp)*v**(j-p-1)
Hp=S.expand(H.subs({z:alpha*x,t:v},simultaneous=True))
A=S.Poly(Hp,x).nth(m*E); Z=(p+1)*E-W
reduce_zero(A**j*wp**(j*m*E)*w**(m*(Z-j*E))-(S.Rational(j,C))**(j*m*E),
            j,w,'Higher contact coefficient identity on curve cover')
require(S.cancel(A.subs(v,-v)-A)!=0,'Higher contact top coefficient fails deck descent')

# Bounded arithmetic audit generated from independent weight and slot equations.
orientations=set()
for m in range(2,7):
    for n in range(m+1,11):
        if math.gcd(m,n)!=1: continue
        for b in range(1,11):
            for a in range(1,13):
                if math.gcd(a,b)!=1: continue
                for D in range(1,5):
                    pnum=(m+n)*D+a
                    if pnum%b: continue
                    p=pnum//b-1
                    for E in range(1,7):
                        if (D+a*E)%b: continue
                        W=(D+a*E)//b
                        for l in (m,n):
                            if l*D%b: continue
                            j=l*D//b
                            require((p+1)*E-W>j*E,'All-normal constant-row inequality')
                            orientations.add(l==m)
require(orientations=={False,True},'Both order-zero component choices')
require(time.monotonic()-START<60,'Runtime below sixty seconds')
print(f'PASS ALGEBRAIC BASE: {COUNT} exact audits; {time.monotonic()-START:.3f} s.')
print('SCOPE: algebraic radial coordinate over a polynomial source coordinate only.')
