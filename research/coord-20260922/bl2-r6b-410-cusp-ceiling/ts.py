"""Truncated power series in t with sympy-expression coefficients."""
import sympy as sp
def mul(A,B,n):
    C=[0]*n
    for i,x in enumerate(A[:n]):
        if x==0: continue
        for j,y in enumerate(B[:n-i]):
            if y==0: continue
            C[i+j]+=x*y
    return [sp.expand(c) for c in C]
def powr(A,k,n):
    R=[1]+[0]*(n-1)
    for _ in range(k): R=mul(R,A,n)
    return R
def sigma(a,b,n):
    """t'=sigma(t)=-t+... with p(t')=p(t), p=t^2+a t^3+b t^4, coefficients
    solved one degree at a time (the t^(k+1) coefficient of p(S) is
    -2 s_k + (terms in s_1..s_{k-1}))."""
    S=[0,-1]+[0]*(n-2)
    p=[0,0,1,a,b]
    for k in range(2,n):
        R=[0]*(k+2)
        for m in (2,3,4):
            Pm=powr(S[:k]+[0]*(k+2-k),m,k+2)
            R=[sp.expand(r+p[m]*x) for r,x in zip(R,Pm)]
        target=R[k+1]-(p[k+1] if k+1<len(p) else 0)
        # coefficient of s_k in p(S) at t^(k+1) is 2*s_1*s_k=-2 s_k
        S[k]=sp.expand(target/2)
    return S
def involution(f,n):
    """f=[0,0,1,f3,...] (coefficient list, f2=1); S=-t+... with f(S)=f(t) mod t^(n+1)."""
    S=[0,-1]+[0]*(n-1)
    for k in range(2,n):
        R=[0]*(k+2)
        for m in range(2,len(f)):
            if f[m]==0: continue
            Pm=powr(S[:k]+[0]*2,m,k+2)
            R=[sp.expand(r+f[m]*x) for r,x in zip(R,Pm)]
        target=R[k+1]-(f[k+1] if k+1<len(f) else 0)
        S[k]=sp.expand(target/2)
    return S
def order(series):
    for i,x in enumerate(series):
        if sp.simplify(x)!=0: return i
    return None
