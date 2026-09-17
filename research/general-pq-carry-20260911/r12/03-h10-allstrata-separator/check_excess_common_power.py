#!/usr/bin/env python3
"""Exact regression controls for the excess/common-power calculation."""
import math
import random
import sympy as sp

z,t,w=sp.symbols('z t w')
rng=random.Random(120307)
PASS=0

def ok(c,msg=''):
    global PASS
    if not c:
        raise AssertionError(msg)
    PASS+=1

# Exact (z,t) grade bracket.
for _ in range(300):
    ell=rng.randint(1,5)
    A=rng.randint(1,12); B=rng.randint(1,12)
    dh=rng.randint(0,4); dk=rng.randint(0,4)
    H=sum(sp.Integer(rng.randint(-3,3))*w**i for i in range(dh+1))
    K=sum(sp.Integer(rng.randint(-3,3))*w**i for i in range(dk+1))
    if H==0: H=1+w
    if K==0: K=2+w
    F=t**A*H.subs(w,z*t**(-ell))
    G=t**B*K.subs(w,z*t**(-ell))
    lhs=sp.expand(sp.diff(F,z)*sp.diff(G,t)-sp.diff(F,t)*sp.diff(G,z))
    rhs=sp.expand(t**(A+B-ell-1)*(B*sp.diff(H,w)*K-A*H*sp.diff(K,w)).subs(w,z*t**(-ell)))
    ok(sp.expand(lhs-rhs)==0,('P1',ell,A,B,H,K))

# Same bracket directly in (w,t).
for _ in range(250):
    A=rng.randint(1,10); B=rng.randint(1,10)
    H=sum(sp.Integer(rng.randint(-2,2))*w**i for i in range(rng.randint(1,5)))
    K=sum(sp.Integer(rng.randint(-2,2))*w**i for i in range(rng.randint(1,5)))
    if H==0: H=1
    if K==0: K=1+w
    F=t**A*H; G=t**B*K
    lhs=sp.expand(sp.diff(F,w)*sp.diff(G,t)-sp.diff(F,t)*sp.diff(G,w))
    rhs=sp.expand(t**(A+B-1)*(B*sp.diff(H,w)*K-A*H*sp.diff(K,w)))
    ok(sp.expand(lhs-rhs)==0,'P1prime')

# Nonlinear common-power control: both endpoint leading coefficients vanish
# for arbitrary coprime m<n without forcing m=n.
a=sp.symbols('a')
for m in range(2,7):
    for n in range(m+1,9):
        if math.gcd(m,n)!=1:
            continue
        R=w+a
        H=sp.expand(R**m); K=sp.expand(R**n)
        ok(sp.expand(n*sp.diff(H,w)*K-m*H*sp.diff(K,w))==0,('P2',m,n))
        ok(sp.expand(H.subs(w,-a))==0,('endH',m,n))
        ok(sp.expand(K.subs(w,-a))==0,('endK',m,n))

# Exact excess bookkeeping and source grade.
for _ in range(400):
    m=rng.randint(2,5); n=rng.randint(m+1,7)
    ell=rng.randint(1,5); E=rng.randint(1,4); D=rng.randint(1,7)
    r=rng.randint(0,8); p=rng.randint(0,m*E+5)
    e=ell*(p-m*E)-r
    S0=D+ell*E
    ok(m*D-r+ell*p==m*S0+e,('P3F',m,ell,E,D,r,p))
    rr=rng.randint(0,8); q=rng.randint(0,n*E+5)
    f=ell*(q-n*E)-rr
    ok(n*D-rr+ell*q==n*S0+f,('P3G',n,ell,E,D,rr,q))
    c=(m+n)*E-1
    source_w=(m+n)*D+ell-1
    base=(m+n)*S0-1
    ok(source_w-base==-ell*c,('P4',source_w-base,-ell*c))

# At x=0, w=-a_L+strictly lower t powers.  The leading coefficient of
# H(w) is exactly H(-a_L); lower centre terms cannot alter that first slot.
T=sp.symbols('T') # T=t^{-1}
for _ in range(200):
    aL=sp.Integer(rng.choice([-3,-2,-1,1,2,3]))
    gap=rng.randint(1,5)
    c1=sp.Integer(rng.randint(-3,3))
    deg=rng.randint(1,5)
    coeff=[sp.Integer(rng.randint(-3,3)) for _ in range(deg+1)]
    H=sum(coeff[i]*w**i for i in range(deg+1))
    expr=sp.expand(H.subs(w,-aL+c1*T**gap))
    ok(sp.expand(expr.subs(T,0)-H.subs(w,-aL))==0,'P7')

print(f'PASS {PASS}')
