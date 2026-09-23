# Independent reviewer oracle (no GAP, no sympy, no Reidemeister-Schreier):
# build the N-sheeted covering 2-complex of the presentation complex of
# <a,b | w1 = w2> directly (vertices = sheets, edges e_{x,s}, one 2-cell per sheet),
# add one meridian 1-cycle per <a>-orbit and per <b>-orbit (branched filling),
# and read H_1 of the branched cover from a hand-written integer Smith form:
# coker(d2') = H_1 (+) Z^(N-1) since im d1 is free of rank N-1 (connected cover).
from itertools import permutations
def snf_diag(M):
    A=[r[:] for r in M]; m=len(A); n=len(A[0]) if m else 0; d=[]; t=0
    while t<min(m,n):
        piv=None
        for i in range(t,m):
            for j in range(t,n):
                if A[i][j] and (piv is None or abs(A[i][j])<abs(A[piv[0]][piv[1]])): piv=(i,j)
        if piv is None: break
        i,j=piv; A[t],A[i]=A[i],A[t]
        for r in A: r[t],r[j]=r[j],r[t]
        while True:
            p=A[t][t]; done=True
            for i in range(t+1,m):
                q=A[i][t]//p
                if q: A[i]=[x-q*y for x,y in zip(A[i],A[t])]
                if A[i][t]: done=False
            for j in range(t+1,n):
                q=A[t][j]//p
                if q:
                    for r in A: r[j]-=q*r[t]
                if A[t][j]: done=False
            if done:
                bad=[(i,j) for i in range(t+1,m) for j in range(t+1,n) if A[i][j]%p]
                if not bad: break
                i,j=bad[0]; A[t]=[x+y for x,y in zip(A[t],A[i])]; continue
            best=None
            for i in range(t,m):
                if A[i][t] and (best is None or abs(A[i][t])<abs(A[best[0]][best[1]])): best=(i,t)
            for j in range(t,n):
                if A[t][j] and (best is None or abs(A[t][j])<abs(A[best[0]][best[1]])): best=(t,j)
            i,j=best; A[t],A[i]=A[i],A[t]
            for r in A: r[t],r[j]=r[j],r[t]
        d.append(abs(A[t][t])); t+=1
    return d
def h1(N,pa,pb,w1,w2):
    # right action: sheet s, letter x -> P_x[s]; relator r = w1 w2^-1
    word=[(c,1) for c in w1]+[(c,-1) for c in reversed(w2)]
    P={'a':pa,'b':pb}; inv={k:[v.index(i) for i in range(N)] for k,v in P.items()}
    idx=lambda x,s:(0 if x=='a' else N)+s
    cols=[]
    for s in range(N):
        v=[0]*(2*N); cur=s
        for x,e in word:
            if e==1: v[idx(x,cur)]+=1; cur=P[x][cur]
            else: cur=inv[x][cur]; v[idx(x,cur)]-=1
        assert cur==s; cols.append(v)
    for x in 'ab':
        seen=set()
        for s in range(N):
            if s in seen: continue
            v=[0]*(2*N); c=s
            while c not in seen: seen.add(c); v[idx(x,c)]+=1; c=P[x][c]
            cols.append(v)
    M=[[cols[j][i] for j in range(len(cols))] for i in range(2*N)]
    d=[x for x in snf_diag(M) if x]
    free=2*N-len(d)-(N-1)
    return tuple(sorted(x for x in d if x>1)), free
def alt(n,f,g): return ''.join(f if i%2==0 else g for i in range(n))
def orbits_transitive(N,pa,pb):
    S={0}; st=[0]
    while st:
        s=st.pop()
        for p in (pa,pb):
            if p[s] not in S: S.add(p[s]); st.append(p[s])
    return len(S)==N
def comp(p,q): return tuple(q[p[i]] for i in range(len(p)))  # s.(pq)
def word_perm(N,w,P):
    r=tuple(range(N))
    for c in w: r=comp(r,P[c])
    return r
def reps(N,n,pred):
    out=[]
    for pa in permutations(range(N)):
        if not pred(pa): continue
        for pb in permutations(range(N)):
            if not pred(pb): continue
            P={'a':pa,'b':pb}
            if word_perm(N,alt(n,'a','b'),P)==word_perm(N,alt(n,'b','a'),P) and orbits_transitive(N,pa,pb):
                out.append((pa,pb))
    return out
def ctype(p):
    seen=set(); L=[]
    for i in range(len(p)):
        if i in seen: continue
        k=0; j=i
        while j not in seen: seen.add(j); j=p[j]; k+=1
        L.append(k)
    return sorted(L)
# calibration on known manifolds
tr=lambda p: ctype(p)==[1,1,2] if len(p)==3 else ctype(p)==[1,2]
print("calib 2-fold cover of T(2,5) = L(5,1):", {h1(2,pa,pb,alt(5,'a','b'),alt(5,'b','a')) for pa,pb in [((1,0),(1,0))]} )
print("calib 3-fold irregular dihedral cover of trefoil = S^3:", {h1(3,pa,pb,'aba','bab') for pa,pb in reps(3,3,lambda p: ctype(p)==[1,2])})
c3=(1,2,0); print("calib 3-fold cyclic cover of trefoil (Z/2+Z/2):", h1(3,c3,c3,'aba','bab'))
three=lambda p: ctype(p)==[1,3]
for n in list(range(3,52,2)):
    R=reps(4,n,three)
    res={ h for h in (h1(4,pa,pb,alt(n,'a','b'),alt(n,'b','a')) for pa,pb in R)}
    print(f"n={n}: reps={len(R)} H1(torsion,free)={sorted(res)}")
