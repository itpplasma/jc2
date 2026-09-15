#!/usr/bin/env python3
"""Exact all-d Newton certificates for canonical responses k=13,14."""
from fractions import Fraction
import hashlib,json,time
COUNT=0
EXPECTED={
13:(37,73,2775,"acc160bcf3b4371bf7081e7bb8ac81addcfec336ef29f16568e96fec5563212a"),
14:(41,81,3403,"44276de4b01cbe6310b12e3ae326e761438c600109df32263fbd6409be0f09e3"),
}
def check(ok,label):
    global COUNT
    if not ok: raise AssertionError("FAIL: "+label)
    COUNT+=1;print("PASS:",label,flush=True)
def add(x,y):return(x[0]+y[0],x[1]+y[1])
def neg(x):return(-x[0],-x[1])
def sub(x,y):return(x[0]-y[0],x[1]-y[1])
def mul(x,y,m):return(x[0]*y[0]+x[1]*y[1]*m,x[0]*y[1]+x[1]*y[0])
def scale(x,c):return(x[0]*c,x[1]*c)
def inv(x,m):
    q=x[0]*x[0]-x[1]*x[1]*m
    return(x[0]/q,-x[1]/q)
def div(x,y,m):return mul(x,inv(y,m),m)
def norm(x,m):return x[0]*x[0]-x[1]*x[1]*m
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
        p=sub(scale(lam,2*k0+4*n*r),(Fraction(3),Fraction(0)))
        L.append(neg(div(h,p,m)))
    return L,m
def F(k,A,B):
    A=Fraction(A);B=Fraction(B)
    d=Fraction(k*A+(k-1)*B,2);r=A+B
    L,m=rec(d,r,k);dn=Fraction(1)
    for j in range(1,k+1):
        a=j*r-4*d
        dn*=(a*a-36*m)**(k//j)
    return -norm(L[k],m)*dn
def dif(v):
    out=[];v=list(v)
    while v:
        out.append(v[0]);v=[v[i+1]-v[i] for i in range(len(v)-1)]
    return out
def cert(k):
    S,D,N,H=EXPECTED[k]
    check(S==sum(k//j for j in range(1,k+1)) and D==2*S-1,
          f"k={k}: degree theorem")
    vals=[[F(k,2+i,j) for j in range(D+1)] for i in range(D+1)]
    by=[dif([vals[i][j] for i in range(D+1)]) for j in range(D+1)]
    co=[]
    for a in range(D+1):
        dd=dif([by[j][a] for j in range(D+1)])
        co.extend((a,b,c) for b,c in enumerate(dd) if c)
    check(len(co)==N==(D+1)*(D+2)//2,f"k={k}: full Newton simplex")
    check(all(c.denominator==1 and c>0 for a,b,c in co),
          f"k={k}: all Newton coefficients positive integers")
    dig=hashlib.sha256(json.dumps([(a,b,int(c)) for a,b,c in co],
                                  separators=(',',':')).encode()).hexdigest()
    check(dig==H,f"k={k}: frozen SHA256")
    check(max(a+b for a,b,c in co)==D,f"k={k}: exact top degree")
def main():
    t=time.time()
    for k in (13,14):cert(k)
    e=time.time()-t
    check(e<58,"runtime below 58 seconds")
    print(f"SUCCESS: {COUNT} PASS, 0 FAIL in {e:.3f} s",flush=True)
if __name__=="__main__":main()
