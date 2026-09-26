# Fresh-review oracle for bb1 Lemma S / Corollary H1. Different code path from the author:
# (O1) plumbing: Schur complement (Mumford Mbar^2) vs Seifert e_orb and |det| = g|e_orb|;
# (O2) direct integer enumeration of hM=1, t<=1 (r,s,g,a,A), mu from base relation, no case split;
# (O3) t=2 cell shape; (O4) Lemma S from adjunction vs the row-7e g=1 slope, symbolic in k,L0,e,g.
from fractions import Fraction as F
from math import gcd
import random, sys
random.seed(1)
def det(M):
    M=[r[:] for r in M]; n=len(M); d=F(1)
    for i in range(n):
        p=next((j for j in range(i,n) if M[j][i]!=0),None)
        if p is None: return F(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for j in range(i+1,n):
            f=M[j][i]/M[i][i]
            for k in range(i,n): M[j][k]-=f*M[i][k]
    return d
def hj(p,q):  # p/q = [c1,...,cn], HJ continued fraction
    c=[]
    while q:
        k=-(-p//q); c.append(k); p,q=q,k*q-p
    return c
bad1=0; n1=0
for _ in range(400):
    g=random.randint(2,15); q=random.choice([x for x in range(1,g) if gcd(x,g)==1]); b0=random.randint(-3,6)
    c=hj(g,q); n=len(c)+1
    M=[[F(0)]*n for _ in range(n)]; M[0][0]=F(-b0)
    for i,ci in enumerate(c): M[i+1][i+1]=F(-ci)
    M[0][1]=M[1][0]=F(1)
    for i in range(1,n-1): M[i][i+1]=M[i+1][i]=F(1)
    dC=det([r[1:] for r in M[1:]]); dT=det(M)
    mum=dT/dC                      # Schur complement = Mumford self-intersection of the image of Mbar'
    eorb=F(-b0)+F(q,g)             # star plumbing: e = -b0 + nu/alpha with alpha/nu = [c1..cn]
    n1+=1
    if not (abs(dC)==g and mum==eorb and abs(dT)==g*abs(eorb)): bad1+=1
print('O1 plumbing: cases',n1,'failures',bad1)
# (O2) hM=1 direct enumeration
def survivors(t, B3=True, cone=True, Lmax=160, gmax=25):
    out=[]
    for L0 in range(5,Lmax+1):
        for r in range(2,L0):
            s=L0-r
            if r>=s or gcd(r,s)!=1: continue
            for g in range(2,gmax+1):
                N=g*L0-1
                for a in [x for x in range(1,N+1) if N%x==0]:
                    e=N//a
                    if B3 and not (g<=e-1 and gcd(g,e)==1): continue
                    As=[1] if t==0 else range(2,4*L0)
                    for A in As:
                        if t==1 and cone and (r%A and s%A): continue
                        if t+(a>1)>2: continue
                        rhs=F(1+e-t)+(F(1,A) if t==1 else 0)
                        mu=rhs*r*s/L0
                        if mu.denominator!=1 or mu<=0: continue
                        E=F(int(mu),r*s)-F(g,a)
                        if A*a*abs(E)==1: out.append((t,A,g,a,r,s,e,int(mu)))
    return out
for t in (0,1):
    full=survivors(t)
    print('O2 t=%d with B3+cone: %d'%(t,len(full)))
print('O2 t=0 without B3:',len(survivors(0,B3=False,Lmax=40,gmax=8)), survivors(0,B3=False,Lmax=40,gmax=8)[:3])
print('O2 t=1 without B3:',len(survivors(1,B3=False,Lmax=40,gmax=8)), survivors(1,B3=False,Lmax=40,gmax=8)[:3])
print('O2 t=1 without cone:',len(survivors(1,cone=False,Lmax=40,gmax=8)), survivors(1,cone=False,Lmax=40,gmax=8)[:3])
# (O3) t=2 (a=1 forced by Seifert S^3): L0 = 2AB-A-B, e=gL0-1
bad3=0; c3=0
for A in range(2,9):
    for B in range(A+1,10):
        if gcd(A,B)!=1: continue
        for L0 in range(5,200):
            for g in range(2,8):
                e=g*L0-1; E_L0=F(-1)+F(1,A)+F(1,B)-1  # L0*E_fill at a=1
                if A*B*abs(E_L0)/L0==1:
                    c3+=1; bad3+= (L0!=2*A*B-A-B)
print('O3 t=2 solutions',c3,'with L0!=2AB-A-B:',bad3)
# (O4) symbolic: b from Q-adjunction, beta = g d0 - g b m, h=(k/e)m-d0  =>  coefficient of m
ok4=True
for _ in range(300):
    g=random.randint(1,12); e=random.randint(2,20); L0=random.randint(5,60); k=random.randint(-20,80)
    A=k-L0-1; b=(A+1+F(1,g))/e           # (K+M).M = -2 + (1-1/g), K.M = (e-1)M^2 + A
    assert -(e-1)*b + A - b == -1-F(1,g)
    coef_m = g*F(k,e) - g*b               # beta = g d0 - g b m = coef_m * m - g h
    ok4 &= coef_m == F(g*L0-1,e)
    if g==1: ok4 &= coef_m == F(L0-1,e)   # row 7e
print('O4 Lemma S algebra:', ok4)
sys.exit(0 if bad1==0 and ok4 and bad3==0 else 1)
