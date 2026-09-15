#!/usr/bin/env python3
"""R8 CI k=7 one-mode pivot by exact Newton certificate.

All-d proof architecture:
E_n=prod_{j<=n}(jr-P)^floor(n/j), P=4d-6theta.
The companion note proves C_n=E_n*l_n is polynomial in
Q[d,r,theta]/(3theta^2-d), filtered degree <= S_n-1/2,
S_n=sum floor(n/j). Hence -Norm(C_7) is a polynomial in A,B of
ordinary degree <= 2*S_7-1=31 after
A=2d-6r, B=7r-2d. A 32x32 exact Newton grid therefore determines it.
"""
from fractions import Fraction
import hashlib,json,time

COUNT=0
def check(ok,label):
    global COUNT
    if not ok: raise AssertionError("FAIL: "+label)
    COUNT+=1; print("PASS:",label,flush=True)

def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def mul(x,y,m): return (x[0]*y[0]+x[1]*y[1]*m,
                         x[0]*y[1]+x[1]*y[0])
def scale(x,c): return (x[0]*c,x[1]*c)
def inv(x,m):
    q=x[0]*x[0]-x[1]*x[1]*m
    return (x[0]/q,-x[1]/q)
def div(x,y,m): return mul(x,inv(y,m),m)
def norm(x,m): return x[0]*x[0]-x[1]*x[1]*m

def recurrence(d,r,nmax):
    d=Fraction(d); r=Fraction(r); m=d/Fraction(3)
    lam=(Fraction(1,4)/(1-4*m), Fraction(1,2)/(1-4*m))
    k0=6-8*d; z=(Fraction(0),Fraction(0))
    L=[lam]; q4=(1,4,6,4,1)
    for n in range(1,nmax+1):
        known=z
        for i in range(1,n):
            known=add(known,scale(mul(L[i],L[n-i],m),k0+4*r*i))
        linear=add(scale(L[n-1],2),L[n-2] if n>=2 else z)
        known=sub(known,scale(linear,3))
        if n<=4: known=add(known,(Fraction(3*q4[n],8),Fraction(0)))
        pivot=sub(scale(lam,2*k0+4*n*r),(Fraction(3),Fraction(0)))
        L.append(neg(div(known,pivot,m)))
    return L,m

def denominator_norm(d,r,n):
    d=Fraction(d); r=Fraction(r); m=d/Fraction(3)
    out=Fraction(1)
    for j in range(1,n+1):
        a=j*r-4*d
        nf=a*a-Fraction(36)*m
        out*=nf**(n//j)
    return out

def F(A,B,k=7):
    A=Fraction(A); B=Fraction(B)
    d=Fraction(k*A+(k-1)*B,2); r=A+B
    L,m=recurrence(d,r,k)
    return -norm(L[k],m)*denominator_norm(d,r,k)

def differences(values):
    out=[]; a=list(values)
    while a:
        out.append(a[0])
        a=[a[i+1]-a[i] for i in range(len(a)-1)]
    return out

def mod_axis(d,r,p,tau,k=7):
    invp=lambda n:pow(int(n)%p,-1,p)
    lam=(3+2*tau)*invp(12-16*d)%p; k0=6-8*d
    L=[lam]; q4=(1,4,6,4,1)
    for n in range(1,k+1):
        known=k0*sum(L[i]*L[n-i] for i in range(1,n))
        known+=4*r*sum(i*L[i]*L[n-i] for i in range(1,n))
        known-=3*(2*L[n-1]+(L[n-2] if n>=2 else 0))
        known+=3*invp(8)*(q4[n] if n<=4 else 0)
        piv=((2*k0+4*n*r)*lam-3)%p
        L.append((-known*invp(piv))%p)
    piv=((2*k0+4*k*r)*lam-3)%p
    predicted=(-piv*L[k])%p
    Acoef=L[:k]; n=k
    actual=k0*sum(Acoef[i]*Acoef[n-i] for i in range(1,n)
                  if i<len(Acoef) and n-i<len(Acoef))
    actual+=4*r*sum(i*Acoef[i]*Acoef[n-i] for i in range(1,n)
                    if i<len(Acoef) and n-i<len(Acoef))
    actual-=3*(2*Acoef[n-1]+Acoef[n-2])
    return predicted,actual%p

def finite_replay():
    import sympy as sp
    p=30071; hits=0
    for d in range(7,41):
        roots=sp.sqrt_mod(3*d,p,all_roots=True)
        if len(roots)!=2: continue
        for r in range(1,d-1):
            A=2*d-6*r; B=7*r-2*d
            if A<2 or B<0: continue
            for tau in roots:
                pred,actual=mod_axis(d,r,p,int(tau))
                check(pred==actual and actual!=0,
                      f"d={d},r={r},tau={tau}: actual R_7r pure coefficient")
                hits+=1
    check(hits>=10,"finite original-row replay covers at least ten root/case pairs")

def main():
    start=time.time(); k=7
    S=sum(k//j for j in range(1,k+1)); D=2*S-1
    check(S==16 and D==31,"denominator count S_7=16 and degree bound 31")
    vals=[[F(2+i,j) for j in range(D+1)] for i in range(D+1)]
    by_b=[]
    for j in range(D+1):
        by_b.append(differences([vals[i][j] for i in range(D+1)]))
    coeff=[]
    for a in range(D+1):
        db=differences([by_b[j][a] for j in range(D+1)])
        coeff.extend((a,b,c) for b,c in enumerate(db) if c)
    check(len(coeff)==528,"exact Newton expansion has 528 nonzero coefficients")
    check(all(c.denominator==1 for _,_,c in coeff),"all Newton coefficients are integers")
    check(all(c>0 for _,_,c in coeff),"all Newton coefficients are strictly positive")
    check(max(a+b for a,b,c in coeff)==31,"top total Newton degree is 31")
    frozen=[(a,b,int(c)) for a,b,c in coeff]
    dig=hashlib.sha256(json.dumps(frozen,separators=(',',':')).encode()).hexdigest()
    check(dig=="cda9c3d675e7bd5ad54e44ddc680bcf4f0b69f6b0e88256b546f0a767335afe7",
          "Newton coefficient SHA256")
    for A,B in ((2,0),(2,1),(3,0),(5,2),(2,10),(10,10)):
        v=F(A,B)
        check(v>0 and v.denominator==1,f"A={A},B={B}: exact norm numerator positive")
    finite_replay()
    elapsed=time.time()-start
    check(elapsed<58,"runtime below 58 seconds")
    print(f"SUCCESS: {COUNT} PASS, 0 FAIL in {elapsed:.3f} s",flush=True)

if __name__=="__main__": main()
