"""Independent reviewer oracle: permutation reps + abelianised Reidemeister-Schreier.
Perms are lists p with i^p=p[i]; right action; compose(a,b): a first, then b."""
def compose(a,b): return [b[a[i]] for i in range(len(a))]
def inv(a):
    r=[0]*len(a)
    for i,j in enumerate(a): r[j]=i
    return r
def pw(a,k):
    n=len(a); r=list(range(n)); b=a if k>=0 else inv(a); k=abs(k)
    for _ in range(k): r=compose(r,b)
    return r
def word_perm(word,P):
    n=len(next(iter(P.values()))); r=list(range(n))
    for g,e in word: r=compose(r,pw(P[g],e))
    return r
def orbits(gens,n):
    seen=[-1]*n; orbs=[]
    for s in range(n):
        if seen[s]>=0: continue
        o=[s]; seen[s]=len(orbs); st=[s]
        while st:
            i=st.pop()
            for g in gens:
                for j in (g[i],inv(g)[i]):
                    if seen[j]<0: seen[j]=len(orbs); o.append(j); st.append(j)
        orbs.append(sorted(o))
    return orbs
def cycles(a):
    n=len(a); seen=[False]*n; out=[]
    for s in range(n):
        if seen[s]: continue
        c=[];j=s
        while not seen[j]: seen[j]=True; c.append(j); j=a[j]
        out.append(c)
    return out
class RS:
    """Abelianised Schreier generators for the stabiliser of sheet 0."""
    def __init__(self,P,rels):
        self.P=P; names=sorted(P); n=len(P[names[0]]); self.n=n
        tree=set(); seen={0}; q=[0]
        while q:
            i=q.pop(0)
            for g in names:
                j=P[g][i]
                if j not in seen: seen.add(j); tree.add((i,g)); q.append(j)
                ji=inv(P[g])[i]
                if ji not in seen: seen.add(ji); tree.add((ji,g)); q.append(ji)
        assert len(seen)==n, "not transitive"
        self.var={}
        for i in range(n):
            for g in names:
                if (i,g) not in tree: self.var[(i,g)]=len(self.var)
        self.rows=[]
        for w in rels:
            for i in range(n): self.rows.append(self.trace(w,i))
    def trace(self,w,i):
        v=[0]*len(self.var); s=i
        for g,e in w:
            for _ in range(abs(e)):
                if e>0:
                    if (i,g) in self.var: v[self.var[(i,g)]]+=1
                    i=self.P[g][i]
                else:
                    i=inv(self.P[g])[i]
                    if (i,g) in self.var: v[self.var[(i,g)]]-=1
        assert i==s, "word not closed at sheet"
        return v
def invariants(rows,ncols):
    """Abelian invariants of Z^ncols / rowspan: (free rank, torsion list)."""
    M=[r[:] for r in rows if any(r)]; diag=[]
    col=0
    while M and col<ncols:
        # find nonzero with minimal abs in submatrix
        best=None
        for i,r in enumerate(M):
            for j in range(ncols):
                if r[j] and (best is None or abs(r[j])<abs(M[best[0]][best[1]])): best=(i,j)
        if best is None: break
        i,j=best
        while True:
            p=M[i][j]; done=True
            for k,r in enumerate(M):
                if k!=i and r[j]:
                    qq=r[j]//p; M[k]=[a-qq*b for a,b in zip(r,M[i])]
                    if M[k][j]: done=False
            for jj in range(ncols):
                if jj!=j and M[i][jj]:
                    qq=M[i][jj]//p
                    for r in M: r[jj]-=qq*r[j]
                    if M[i][jj]: done=False
            if done: break
            best=None
            for k,r in enumerate(M):
                for jj in range(ncols):
                    if r[jj] and (best is None or abs(r[jj])<abs(M[best[0]][best[1]])): best=(k,jj)
            i,j=best
        diag.append(abs(M[i][j])); M.pop(i)
        for r in M: r[j]=0
        M=[r for r in M if any(r)]
    rank=ncols-len(diag)
    # diag entries may not divide each other; torsion group = prod Z/d
    tors=sorted(d for d in diag if d>1)
    return rank,tors
