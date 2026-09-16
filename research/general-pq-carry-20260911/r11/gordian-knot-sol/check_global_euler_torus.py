#!/usr/bin/env python3
"""Exact regression for R11 Sol Euler/Hamiltonian/two-torus identities.

Predictions were frozen in 04-checker-predictions.md before execution.
This checker tests identities/sign conventions on several unrelated genuine
polynomial Keller automorphisms. It is NOT a proof of H9/H10/JC2.
"""
import sympy as s

x,y=s.symbols('x y')
COUNT=0

def req(ok,label):
    global COUNT
    if not bool(ok):
        raise AssertionError('FAIL: '+label)
    COUNT+=1

def app(D,f):
    return s.expand(D[0]*s.diff(f,x)+D[1]*s.diff(f,y))

def comm(D,E):
    return (s.expand(app(D,E[0])-app(E,D[0])),
            s.expand(app(D,E[1])-app(E,D[1])))

def data(P,Q,m,n):
    k=s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))
    req(k==1,'fixture is Keller')
    dP=(s.cancel(s.diff(Q,y)/k),s.cancel(-s.diff(Q,x)/k))
    dQ=(s.cancel(-s.diff(P,y)/k),s.cancel(s.diff(P,x)/k))
    V=(s.expand(m*P*dP[0]+n*Q*dQ[0]),
       s.expand(m*P*dP[1]+n*Q*dQ[1]))
    A=s.expand((m*P*s.diff(Q,x)-n*Q*s.diff(P,x))/k)
    B=s.expand((m*P*s.diff(Q,y)-n*Q*s.diff(P,y))/k)
    return dP,dQ,V,A,B

def bezout(m,n):
    for a in range(-n,n+1):
        r=1-a*m
        if r%n==0:
            return a,r//n
    raise AssertionError('Bezout search failed')

fixtures=[
    (x+y**2,y),
    (x+y**2,y+(x+y**2)**2),
    (x+y**3,y+(x+y**3)**3),
    (x+(y+x**2)**2,y+x**2),
]
labels=[(2,3),(2,5),(3,7)]

for fi,(P,Q) in enumerate(fixtures):
  for m,n in labels:
    dP,dQ,V,A,B=data(P,Q,m,n)
    req(s.cancel(app(dP,P)-1)==0,f'{fi,m,n}: dP(P)')
    req(s.cancel(app(dP,Q))==0,f'{fi,m,n}: dP(Q)')
    req(s.cancel(app(dQ,P))==0,f'{fi,m,n}: dQ(P)')
    req(s.cancel(app(dQ,Q)-1)==0,f'{fi,m,n}: dQ(Q)')
    C=comm(dP,dQ)
    req(s.cancel(C[0])==0 and s.cancel(C[1])==0,f'{fi,m,n}: commuting frame')
    req(s.cancel(app(V,P)-m*P)==0,f'{fi,m,n}: V(P)')
    req(s.cancel(app(V,Q)-n*Q)==0,f'{fi,m,n}: V(Q)')
    C=comm(V,dP)
    req(s.cancel(C[0]+m*dP[0])==0 and s.cancel(C[1]+m*dP[1])==0,
        f'{fi,m,n}: [V,dP]')
    C=comm(V,dQ)
    req(s.cancel(C[0]+n*dQ[0])==0 and s.cancel(C[1]+n*dQ[1])==0,
        f'{fi,m,n}: [V,dQ]')
    req(s.expand(s.diff(B,x)-s.diff(A,y)-(m+n))==0,
        f'{fi,m,n}: divergence')
    req(s.expand(V[0]-B)==0 and s.expand(V[1]+A)==0,
        f'{fi,m,n}: V components')

    # Polynomial conformal-Hamiltonian reconstruction for an arbitrary
    # positive rational c. The identity itself is independent of a terminal
    # realization; c=5/2 is a sign/control fixture.
    c=s.Rational(5,2)
    Sx=s.expand(A/c-y)
    Sy=s.expand((B-(m+n+c)*x)/c)
    S0=s.integrate(Sx,x)
    defect=s.expand(Sy-s.diff(S0,y))
    req(s.diff(defect,x)==0,f'{fi,m,n}: potential integrability')
    Pot=s.expand(S0+s.integrate(defect,y))
    req(s.expand(s.diff(Pot,x)-Sx)==0,f'{fi,m,n}: S_x')
    req(s.expand(s.diff(Pot,y)-Sy)==0,f'{fi,m,n}: S_y')
    D0=((m+n+c)*x,-c*y)
    XS=(s.diff(Pot,y),-s.diff(Pot,x))
    req(s.expand(V[0]-D0[0]-c*XS[0])==0 and
        s.expand(V[1]-D0[1]-c*XS[1])==0,
        f'{fi,m,n}: conformal Hamiltonian V')

    aa=s.symbols('aa0:6')
    F=aa[0]+aa[1]*x+aa[2]*y+aa[3]*x**2+aa[4]*x*y+aa[5]*y**2
    XF=(s.diff(F,y),-s.diff(F,x))
    lhs=comm(D0,XF)
    H=s.expand(app(D0,F)-(m+n)*F)
    XH=(s.diff(H,y),-s.diff(H,x))
    req(s.expand(lhs[0]-XH[0])==0 and s.expand(lhs[1]-XH[1])==0,
        f'{fi,m,n}: Hamiltonian homological commutator')

    # Two logarithmic torus directions.
    a,b=bezout(m,n)
    EP=(s.expand(P*dP[0]),s.expand(P*dP[1]))
    EQ=(s.expand(Q*dQ[0]),s.expand(Q*dQ[1]))
    W=(s.expand(-b*EP[0]+a*EQ[0]),s.expand(-b*EP[1]+a*EQ[1]))
    C=comm(V,W)
    req(s.expand(C[0])==0 and s.expand(C[1])==0,f'{fi,m,n}: [V,W]')
    r=s.cancel(P**a*Q**b)
    zeta=s.cancel(Q**m/P**n)
    req(s.cancel(app(V,r)-r)==0,f'{fi,m,n}: V(r)')
    req(s.cancel(app(W,r))==0,f'{fi,m,n}: W(r)')
    req(s.cancel(app(V,zeta))==0,f'{fi,m,n}: V(zeta)')
    req(s.cancel(app(W,zeta)-zeta)==0,f'{fi,m,n}: W(zeta)')

# Abstract sign controls not tied to a fixture.
alpha,r,i,ai=s.symbols('alpha r i ai')
req(s.expand(alpha*r*ai-alpha*i*ai-alpha*(r-i)*ai)==0,
    'minimal-polynomial coefficient sign')
# If VY=alpha Y and [V,W]=0, numerator of V(WY/Y) cancels:
Y,WY=s.symbols('Y WY', nonzero=True)
req(s.cancel((alpha*WY*Y-WY*alpha*Y)/Y**2)==0,
    'angular logarithmic class is V-invariant')

print(f'PASS: {COUNT} exact assertions')
