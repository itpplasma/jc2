# Review (proof lens), 2026-11-11.  Part 1: every solution of the enumerator with max degree < 100 and the
# (140,56) solution, each printed equation (8)-(15) of Orevkov (jci-e pp. 12-13) re-checked literally.
# Part 2: an independent solver of the printed system that does not use the derived relation m1 = m x d1 d2 R1,
# compared with family.solutions(N) for N <= 40.  Run: python3 -I review_proof_orevkov.py  (about 75 s)
import sys
from fractions import Fraction as F
from math import gcd
sys.dont_write_bytecode=True
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'orevkov_degrees.py')).read().split("if __name__=='__main__':")[0])
def check(s):
    R1,R2,D1,D2,Dt1,Dt2,d1,d2=s['R1'],s['R2'],s['D1'],s['D2'],s['Dt1'],s['Dt2'],s['d1'],s['d2']
    Q2,Qt2,S1,S2,x,n1,n2,m1,m2=s['Q2'],s['Qt2'],s['S1'],s['S2'],s['x'],s['n1'],s['n2'],s['m1'],s['m2']
    k0,k1,k1p,k2,m,n,a=s['k0'],s['k1'],s['k1p'],s['k2'],s['m'],s['n'],s['a']
    m1p=k1+k0; m2p=k2+1
    eq={'8':gcd(D1,R1)==1 and gcd(D2,R2)==1,'9':-Q2==R2-R1*D1*D2,'10':-x*Qt2==S1-S2*Dt1*Dt2,
        '11':D1==d1*Dt1 and D2==d2*Dt2 and F(Qt2,Q2)==F(n1,m2)==F(n2,m1p) and F(S2)==F(n2,m)==F(n,m2p),
        '12':k0*R1==d1+k1*D1==m1p+k1p==m1 and d2+k2*D2==m2,'14':F(Dt1*S1,x)==F(n1,m1)*R1*D1 and F(Dt2*Qt2*S2,S1)==F(n2,m2)*Q2*D2,
        '15':x==a+n,'R>1':R1>1 and R2>1,'k1p>0':k1p>0}
    return eq
out=[]
for DP in range(2,100):
    for DQ in range(2,100):
        out+=with_degrees(DP,DQ)
out+=with_degrees(140,56)
for s in out:
    print((s['degP'],s['degQ']),'N',s['N'],{k:s[k] for k in ['m','x','a','n','d1','d2','R1','R2','D1','D2','Dt1','Dt2','S1','S2','k0','k1','k1p','k2','m1','n1','m2','n2','Q2','Qt2']})
    print('   equations:',check(s))

# ---- part 2
def divs(n): return [d for d in range(1,n+1) if n%d==0]
def indep(N):
    out=set()
    for m1 in divs(N):
        n1=N//m1
        for R1 in divs(m1):
            if R1<2: continue
            k0=m1//R1
            for d1 in divs(m1):
                T=m1//d1-1
                if T<1: continue
                for Dt1 in divs(T):
                    k1=T//Dt1; D1=d1*Dt1
                    if gcd(D1,R1)!=1: continue
                    m1p=k1+k0; k1p=m1-m1p
                    if k1p<0: continue
                    for S1 in range(1,4*N+1):
                        xn=S1*m1; xd=n1*R1*d1
                        if xn%xd: continue
                        x=xn//xd
                        for k2 in range(1,x):
                            for S2 in range(1,x):
                                n=S2*(k2+1); a=x-n
                                if a<1: break
                                for mm in range(1,n1*m1p//S2+1):
                                    n2=mm*S2
                                    if (n1*m1p)%n2: continue
                                    m2=n1*m1p//n2
                                    for d2 in divs(m2):
                                        u=m2//d2-1
                                        if u<1 or u%k2: continue
                                        Dt2=u//k2; D2=d2*Dt2
                                        t=S2*Dt1*Dt2-S1
                                        if t<=0 or t%x: continue
                                        Qt2=t//x
                                        Q2=F(Qt2*m2,n1)
                                        if Q2.denominator!=1: continue
                                        Q2=int(Q2); R2=R1*D1*D2-Q2
                                        if R2<2 or gcd(D2,R2)!=1: continue
                                        if F(Dt1*S1,x)!=F(n1,m1)*R1*D1: continue
                                        if F(Dt2*Qt2*S2,S1)!=F(n2,m2)*Q2*D2: continue
                                        degP=k0*Dt1*Dt2+a*D1*D2; degQ=k1*Dt1*Dt2+Dt2+a*R1*D2
                                        out.add((degP,degQ,mm,x,a,n,d1,d2,R1,Dt1,Dt2,S1,S2,k2))
    return out
tot=0; diff=0
for N in range(1,41):
    A=indep(N)
    B=set((s['degP'],s['degQ'],s['m'],s['x'],s['a'],s['n'],s['d1'],s['d2'],s['R1'],s['Dt1'],s['Dt2'],s['S1'],s['S2'],s['k2']) for s in fam.solutions(N))
    tot+=len(A)
    if A!=B:
        diff+=1; print('N',N,'only independent:',sorted(A-B)[:5],'only family.py:',sorted(B-A)[:5])
print('N<=40: independent solutions',tot,'; values of N with a difference:',diff)
