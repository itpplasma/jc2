#!/usr/bin/env python3
"""Cross-check over F_P (finite scan, not proof): for each b in F_P*, the
deck-involution conditions ord(q o sigma - q)>=N on q in span(t..t^10) for
p=t^2+t^3+b t^4 have kernel dimension >2 (i.e. beyond span(p,p^2)) iff
N<=15, or N=17 and 20b+3=0. Independent of the H(p) matrices."""
P=2003; n=21
def mul(A,B):
    C=[0]*n
    for i,x in enumerate(A):
        if x:
            for j in range(n-i): C[i+j]=(C[i+j]+x*B[j])%P
    return C
def sigma(bv):
    S=[0,P-1]+[0]*(n-2)
    for k in range(2,n):
        if k+1>=n: break
        T=S[:k]+[0]*(n-k)
        T2=mul(T,T); T3=mul(T2,T); T4=mul(T3,T)
        pk={3:1,4:bv}.get(k+1,0)
        val=(T2[k+1]+T3[k+1]+bv*T4[k+1]-pk)%P
        S[k]=val*pow(2,P-2,P)%P
    return S
def rank(M):
    M=[r[:] for r in M]; r=0; cols=len(M[0])
    for c in range(cols):
        piv=next((i for i in range(r,len(M)) if M[i][c]),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],P-2,P)
        M[r]=[x*inv%P for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f=M[i][c]; M[i]=[(x-f*y)%P for x,y in zip(M[i],M[r])]
        r+=1
    return r
special=(-3*pow(20,P-2,P))%P
bad={15:0,17:[],19:[]}
for bv in range(1,P):
    S=sigma(bv); cols=[]; Sk=[1]+[0]*(n-1)
    for k in range(1,11):
        Sk=mul(Sk,S); col=Sk[:]; col[k]=(col[k]-1)%P; cols.append(col)
    for N in (15,17,19):
        M=[[cols[k][m] for k in range(10)] for m in range(N)]
        kd=10-rank(M)
        if N==15 and kd!=3: bad[15]+=1
        if N in (17,19) and kd>2: bad[N].append(bv)
print('P',P,'special b=-3/20 mod P =',special)
print('N=15 kernel!=3 count',bad[15],'| N=17 kernel>2 at b=',bad[17],'| N=19 kernel>2 at b=',bad[19])
