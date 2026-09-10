#!/usr/bin/env python3
"""Exact direct Laurent checks, separate from the symbolic block compiler."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import random

COUNT=Counter()
def verify(group, condition):
    if not condition: raise AssertionError(group)
    COUNT[group]+=1

def norm(a):
    a=list(map(Q,a))
    while len(a)>1 and a[-1]==0: a.pop()
    return a

def add(a,b):
    c=[Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a):c[i]+=x
    for i,x in enumerate(b):c[i]+=x
    return norm(c)

def scale(a,c):return norm([x*c for x in a])

def mul(a,b,limit=None):
    n=len(a)+len(b)-1
    if limit is not None:n=min(n,limit+1)
    c=[Q(0)]*n
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:max(0,n-i)]):
                if y:c[i+j]+=x*y
    return norm(c)

def power(a,k,limit=None):
    if k<0:raise ValueError('nonnegative polynomial power required')
    out=[Q(1)]
    while k:
        if k&1:out=mul(out,a,limit)
        a=mul(a,a,limit);k//=2
    return out

def divide(a,b):
    a=norm(a);b=norm(b)
    if b==[0]:raise ZeroDivisionError
    out=[Q(0)]*max(1,len(a)-len(b)+1)
    while a!=[0] and len(a)>=len(b):
        k=len(a)-len(b);c=a[-1]/b[-1];out[k]+=c
        for j,x in enumerate(b):a[j+k]-=c*x
        a=norm(a)
    return norm(out),a

def coeff(a,k):return a[k] if 0<=k<len(a) else Q(0)

def pp(num,D,k):return divide(num,power(D,k))[0]

def series(b,alpha,N,method):
    if N<0:return []
    if b[0]!=1:raise ValueError('constant coefficient must be one')
    out=[Q(1)]+[Q(0)]*N
    if method=='recurrence':
        support=[(j,x) for j,x in enumerate(b[1:],1) if x]
        for k in range(1,N+1):
            out[k]=sum((((alpha+1)*j-k)*x*out[k-j] for j,x in support if j<=k),Q(0))/k
        return out
    if method!='binomial':raise ValueError('unknown oracle')
    u=list(b);u[0]=Q(0)
    val=next((i for i,x in enumerate(u) if x),N+1)
    term=[Q(1)];bc=Q(1)
    for j in range(1,N//val+1):
        term=mul(term,u,N);bc*=Q(alpha-j+1,j)
        for k,x in enumerate(term):out[k]+=bc*x
    return out

def tails(D,R,a,N,method='recurrence'):
    beta=len(D)-1
    A=add(power(D,6),R);b=list(reversed(A))
    if len(A)!=6*beta+1 or A[-1]!=1:raise ValueError('invalid monic A')
    out=[Q(0)]*N
    for r,c in a.items():
        if not c or r in (0,6):continue
        h=series(b,Q(r,6),N+r*beta,method)
        for ell in range(1,N+1):out[ell-1]+=c*coeff(h,ell+r*beta)
    return out

def blocks(L,E,a):
    def lin(*terms):
        out=[Q(0)]
        for p,c in terms:out=add(out,scale(p,c))
        return out
    l2=power(L,2);l3=power(L,3);e2=power(E,2);le=mul(L,E)
    c=lambda r:a.get(r,Q(0))
    F={}
    F[1]=lin((E,Q(5,6)*c(5)),(l2,Q(3,8)),(L,Q(2,3)*c(4)),([1],c(-1)))
    F[2]=lin((le,Q(3,4)),(E,Q(2,3)*c(4)),(l2,Q(2,9)*c(8)),(L,Q(1,2)*c(3)),([1],c(-2)))
    F[3]=lin((e2,Q(3,8)),(le,Q(4,9)*c(8)),(E,Q(1,2)*c(3)),(l2,Q(7,72)*c(7)),(L,Q(1,3)*c(2)),([1],c(-3)))
    F[4]=lin((e2,Q(2,9)*c(8)),(le,Q(7,36)*c(7)),(E,Q(1,3)*c(2)),(L,Q(1,6)*c(1)),([1],c(-4)))
    F[5]=lin((e2,Q(7,72)*c(7)),(E,Q(1,6)*c(1)),(l2,-Q(5,72)*c(5)),([1],c(-5)))
    F[6]=scale(mul(L,F[1]),-Q(1,6))
    F[7]=lin((e2,-Q(5,72)*c(5)),(mul(l2,E),-Q(3,16)),(le,-Q(2,9)*c(4)),(E,-c(-1)/6),(l3,-Q(4,81)*c(8)),(l2,-c(3)/8),(L,-c(-2)/3))
    return F

def multiplied_tail_part(D,j,T):
    p=power(D,j)
    return norm([sum((p[i]*T[i-k-1] for i in range(k+1,len(p))),Q(0)) for k in range(len(p)-1)])

def main():
    rng=random.Random(20260910)
    configs=[(5,3,4),(7,4,0),(9,5,8),(11,6,7),(11,7,10),(13,8,9)]
    for case,(beta,s,epsilon) in enumerate(configs):
        D=[Q(rng.randrange(-1,2)) for _ in range(beta)]+[Q(1)]
        L=[Q(rng.randrange(-1,2)) for _ in range(s)]+[Q(1)]
        E=[Q(rng.randrange(-1,2)) for _ in range(epsilon)]+[Q(2)]
        a={r:Q(rng.randrange(-2,3)) for r in range(-5,10)};a[9]=Q(1)
        if case in (1,2,4):a[5]=Q(0)
        R=add(mul(L,D),E);F=blocks(L,E,a)
        P=scale(pp(power(L,2),D,1),Q(3,8))
        h=2*s-beta
        verify('nonconstant_polynomial_part',len(P)-1==h)
        H=pp(F[2],D,1)
        verify('quotient_degree',H==[0] or len(H)-1<s)
        T=tails(D,R,a,5*beta)
        for j in range(1,6):
            raw=scale(mul(P,power(D,j)),-1)
            for k in range(1,8):
                part=mul(F[k],power(D,j-k)) if k<=j else pp(F[k],D,k-j)
                raw=add(raw,part)
            verify('five_raw_polynomial_parts',raw==multiplied_tail_part(D,j,T))
        q1=add(add(F[1],scale(mul(P,D),-1)),H)
        omega=add(scale(pp(mul(L,H),D,1),Q(1,6)),scale(pp(mul(power(L,2),E),D,2),-Q(3,16)))
        lhs=add(pp(F[6],D,1),pp(F[7],D,2))
        rhs=add(add(scale(mul(L,P),-Q(1,6)),omega),scale(pp(mul(L,q1),D,1),-Q(1,6)))
        verify('correction_without_high_tail_assumption',lhs==rhs)
        verify('correction_degree',omega==[0] or len(omega)-1<h)
        if beta==2*s-1:
            verify('concurrent_constant_correction',omega==[-L[-1]**2*coeff(E,beta-1)/16])
        if case in (0,2,3):
            verify('independent_binomial_oracle',T==tails(D,R,a,5*beta,'binomial'))
    # Actual scalar survivor, intentionally outside both strict inequalities.
    D=[Q(1),Q(0),Q(1)];R=[Q(0),Q(0),Q(0),Q(1)]
    a={9:Q(1),**{r:-Q(3,8*r) for r in range(1,6)},-1:Q(9,8),-2:-Q(9,8),-3:Q(3,8),-4:-Q(1,192),-5:Q(1,192)}
    T=tails(D,R,a,11)
    verify('genuine_scalar_survivor',T==[Q(0)]*10+[Q(1,16)])
    verify('survivor_separate_oracle',T==tails(D,R,a,11,'binomial'))
    # The upper boundary really adds a polynomial term at the fourth step.
    D=[Q(0)]*3+[Q(1)];L=[Q(0)]*2+[Q(1)];E=[Q(0)];a={9:Q(1)}
    F=blocks(L,E,a);T=tails(D,mul(L,D),a,12)
    verify('upper_boundary_falsifier',pp(F[6],D,2)==[-Q(1,16)])
    verify('upper_boundary_falsifier',T==[Q(0)]*11+[-Q(1,16)])
    out={'status':'PASS','checks':sum(COUNT.values()),'groups':dict(COUNT),
         'configs':configs,'scope':'exact finite rational identities, not proof by enumeration or independent review',
         'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print(json.dumps(out,sort_keys=True,indent=2))

if __name__=='__main__':main()
