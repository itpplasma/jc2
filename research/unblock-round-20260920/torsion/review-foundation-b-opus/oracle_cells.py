# Independent oracle for notes 27/28 witnesses: exact arithmetic in Q(omega), omega primitive r-th root.
# Punctures computed directly as v_j = -Q(omega^j), Q = int_0 w*(b0 + t*m) with w = xi^c, (p = xi^r - 1 after a = r xi^(r-1-c)).
from fractions import Fraction as F
from itertools import combinations
import sys
def cyclo(n):
    # integer coeffs of Phi_n, low->high, via x^n-1 = prod_{d|n} Phi_d
    num=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            num=pdiv(num,cyclo(d))
    return num
def pdiv(a,b):
    a=a[:]; q=[0]*(len(a)-len(b)+1)
    for i in range(len(a)-len(b),-1,-1):
        c=F(a[i+len(b)-1],b[-1]); q[i]=c
        for k in range(len(b)): a[i+k]-=c*b[k]
    return q
class Cyc:
    def __init__(s,r): s.r=r; s.phi=cyclo(r); s.deg=len(s.phi)-1
    def red(s,v):  # v: list len r (power basis), reduce mod phi
        v=[F(x) for x in v]
        for i in range(len(v)-1,s.deg-1,-1):
            c=v[i]
            if c:
                for k in range(s.deg+1): v[i-s.deg+k]-=c*s.phi[k]
        return v[:s.deg]
    def mono(s,e,coef=1):
        v=[F(0)]*s.r; v[e%s.r]=F(coef); return v
    def mul(s,a,b):
        v=[F(0)]*s.r
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y: v[(i+j)%s.r]+=x*y
        return v
    def add(s,a,b): return [x+y for x,y in zip(a,b)]
    def neg(s,a): return [-x for x in a]
    def iszero(s,a): return all(x==0 for x in s.red(a))
def det3(K,P):
    (x1,y1),(x2,y2),(x3,y3)=P
    t1=K.mul(K.add(x2,K.neg(x1)),K.add(y3,K.neg(y1))); t2=K.mul(K.add(x3,K.neg(x1)),K.add(y2,K.neg(y1)))
    return K.add(t1,K.neg(t2))
def eval_int(K,j,poly):  # poly: dict exponent->coef of Q(xi) ; value at omega^j
    v=[F(0)]*K.r
    for e,c in poly.items(): v=K.add(v,K.mono(j*e,c))
    return v
def integ(poly):  # int_0 of dict poly
    return {e+1:F(c,1)/(e+1) for e,c in poly.items()}
def mulx(poly,k): return {e+k:c for e,c in poly.items()}
fails=0; ncell=0
R=int(sys.argv[1]); S=int(sys.argv[2])
for r in range(2,R+1):
    K=Cyc(r)
    for s in range(r+1,S+1):
        for c in range(0,r):
            e=s-1-c
            if e<2: continue   # graph dual (c=r-1,s=r+1)
            ncell+=1
            if c<=r-2:
                k=r-2-c; kp=r-c; gam_used = (s>=r+2)
            else:
                # maximal cell: note 27 with d=e: m=xi, b0 = xi^d + gamma xi^2 (gamma=0 if d=2); p' = r xi^(r-1)
                k=1; kp=2; gam_used = (e>=3)
            assert 0<=k<=e-1 and (not gam_used or (0<=kp<=e-1 and kp!=k))
            w={c:1}; a={r-1-c:r}
            # p' = w*a = r xi^(r-1)  => p = xi^r - 1 roots omega^j
            B=[]; A0=[]; A1=[]
            for j in range(r):
                Qm=integ(mulx({k:1},c)); Qb0=integ(mulx({e:1},c)); Qg=integ(mulx({kp:1},c))
                B.append(K.neg(eval_int(K,j,Qm))); A0.append(K.neg(eval_int(K,j,Qb0)));A1.append(K.neg(eval_int(K,j,Qg)) if gam_used else [F(0)]*r)
            ok=all(not K.iszero(K.add(B[i],K.neg(B[l]))) for i,l in combinations(range(r),2))
            for tr in combinations(range(r),3):
                if gam_used: d=det3(K,[(B[i],A1[i]) for i in tr])   # gamma-coefficient (A0 terms cancel in leading coeff)
                else: d=det3(K,[(B[i],A0[i]) for i in tr])
                if K.iszero(d): ok=False
            if not ok: fails+=1; print("FAIL",r,s,c)
print("cells",ncell,"fails",fails)
