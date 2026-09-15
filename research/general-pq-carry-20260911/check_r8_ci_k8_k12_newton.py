#!/usr/bin/env python3
"""Exact all-d Newton certificates for canonical one-mode responses k=8..12.

Uses the denominator/degree theorem proved in r8-ci-k7-newton-pivot:
G_k=-Norm(E_k*l_k), E_k=prod(jr-P)^floor(k/j), has degree <=2*S_k-1
after A=2d-(k-1)r, B=kr-2d. Therefore the exact Newton grid is a
complete polynomial certificate, not finite-d extrapolation.
"""
from fractions import Fraction
import hashlib,json,time
COUNT=0
EXPECTED={
8:(20,39,820,"93c4f825e052dad43c679a7df45acb5c7bf62be399e29a5a6ce480929cbc7b9f"),
9:(23,45,1081,"8ed35623af7454068dd5a55db92c79c89fc2a6e090dda92e480cf2af3d57df8b"),
10:(27,53,1485,"79b173687e8786a42b5fbe9733923e053f8b4bff09b6ebcea87d8cd73a5e0771"),
11:(29,57,1711,"3fb9f70137b5bdccab2c0db70512b194ac65a4b2dd98c886f526cd7a3022afb0"),
12:(35,69,2485,"6495f8fcde805871219e02fa861ea88bf91cad931501c49784d1bcbdbf9b7b98"),
}
def check(ok,label):
    global COUNT
    if not ok: raise AssertionError("FAIL: "+label)
    COUNT+=1; print("PASS:",label,flush=True)
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def mul(x,y,m): return (x[0]*y[0]+x[1]*y[1]*m,x[0]*y[1]+x[1]*y[0])
def scale(x,c): return (x[0]*c,x[1]*c)
def inv(x,m):
    q=x[0]*x[0]-x[1]*x[1]*m
    return (x[0]/q,-x[1]/q)
def div(x,y,m): return mul(x,inv(y,m),m)
def norm(x,m): return x[0]*x[0]-x[1]*x[1]*m
def rec(d,r,k):
    d=Fraction(d);r=Fraction(r);m=d/Fraction(3)
    lam=(Fraction(1,4)/(1-4*m),Fraction(1,2)/(1-4*m))
    k0=6-8*d;z=(Fraction(0),Fraction(0));L=[lam];q4=(1,4,6,4,1)
    for n in range(1,k+1):
        h=z
        for i in range(1,n):
            h=add(h,scale(mul(L[i],L[n-i],m),k0+4*r*i))
        h=sub(h,scale(add(scale(L[n-1],2),L[n-2] if n>=2 else z),3))
        if n<=4:h=add(h,(Fraction(3*q4[n],8),Fraction(0)))
        piv=sub(scale(lam,2*k0+4*n*r),(Fraction(3),Fraction(0)))
        L.append(neg(div(h,piv,m)))
    return L,m
def Dnorm(d,r,k):
    d=Fraction(d);r=Fraction(r);m=d/Fraction(3);out=Fraction(1)
    for j in range(1,k+1):
        a=j*r-4*d
        out*=(a*a-36*m)**(k//j)
    return out
def F(k,A,B):
    A=Fraction(A);B=Fraction(B)
    d=Fraction(k*A+(k-1)*B,2);r=A+B
    L,m=rec(d,r,k)
    return -norm(L[k],m)*Dnorm(d,r,k)
def dif(v):
    out=[];v=list(v)
    while v:
        out.append(v[0]);v=[v[i+1]-v[i] for i in range(len(v)-1)]
    return out
def cert(k):
    S,D,N,H=EXPECTED[k]
    check(S==sum(k//j for j in range(1,k+1)) and D==2*S-1,
          f"k={k}: divisor count and degree bound")
    vals=[[F(k,2+i,j) for j in range(D+1)] for i in range(D+1)]
    cols=[dif([vals[i][j] for i in range(D+1)]) for j in range(D+1)]
    co=[]
    for a in range(D+1):
        db=dif([cols[j][a] for j in range(D+1)])
        co.extend((a,b,c) for b,c in enumerate(db) if c)
    check(len(co)==N,f"k={k}: complete simplex has {N} nonzero coefficients")
    check(all(c.denominator==1 and c>0 for a,b,c in co),
          f"k={k}: every Newton coefficient is a positive integer")
    check(max(a+b for a,b,c in co)==D,f"k={k}: exact top degree {D}")
    frozen=[(a,b,int(c)) for a,b,c in co]
    dig=hashlib.sha256(json.dumps(frozen,separators=(',',':')).encode()).hexdigest()
    check(dig==H,f"k={k}: frozen Newton SHA256")
    q=(k*k,2*k*(k-2),2*k*(2*k-3),(k-2)**2,
       4*k*(k-2)-6*(k-1),4*k*(k-3))
    check(all(x>0 for x in q),f"k={k}: positive-root divisor gap coefficients")
def main():
    t=time.time()
    for k in range(8,13):cert(k)
    e=time.time()-t
    check(e<58,"runtime below 58 seconds")
    print(f"SUCCESS: {COUNT} PASS, 0 FAIL in {e:.3f} s",flush=True)
if __name__=="__main__":main()
