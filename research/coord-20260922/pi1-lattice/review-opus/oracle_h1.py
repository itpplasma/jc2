# Independent oracle: H_1 of the branched cover Sigma of S^3 over T(3,4) = <x,y|x^3=y^4>,
# via coker of the lifted 2-cell boundary matrix (no spanning tree), own SNF (sympy).
import sys, re
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
def orbs(gens, n):
    seen=[-1]*n; out=[]
    for p in range(n):
        if seen[p]>=0: continue
        O=[p]; seen[p]=len(out); k=0
        while k<len(O):
            q=O[k]; k+=1
            for g in gens:
                r=g[q]
                if seen[r]<0: seen[r]=len(out); O.append(r)
        out.append(O)
    return out
def inv(g): r=[0]*len(g); [r.__setitem__(g[i],i) for i in range(len(g))]; return r
def lift(word, p, G, n):  # word: list of (gen, +-1); cells e_{g,q}: q -> G[g][q]
    v=[0]*(len(G)*n)
    for g,e in word:
        if e==1: v[g*n+p]+=1; p=G[g][p]
        else: p=inv(G[g])[p]; v[g*n+p]-=1
    return v,p
def H1(cols, n, ng):
    M=Matrix(cols).T
    S=smith_normal_form(M, domain=ZZ)
    d=[abs(S[i,i]) for i in range(min(S.shape)) if S[i,i]!=0]
    free=ng*n-len(d)-(n-1)
    return sorted([x for x in d if x!=1])+[0]*free
X_=[(0,1)]; Y_=[(1,1)]
REL=X_*3+[(1,-1)]*4; MER=[(1,-1),(0,1)]; H=Y_*4
def perm_of(word,G,n): return [lift(word,p,G,n)[1] for p in range(n)]
res={}
for line in open(sys.argv[1]):
    t=line.replace('[',' ').replace(']',' ').replace(',',' ').split()
    k,mu,tag=int(t[0]),int(t[1]),t[-1]
    if mu>40: continue
    v=[int(a)-1 for a in t[2:-1]]
    X,Y,s1,s2,s3=[v[i*mu:(i+1)*mu] for i in range(5)]
    G=[X,Y]
    m=perm_of(MER,G,mu); assert m==s1
    h=perm_of(H,G,mu)
    assert perm_of(REL,G,mu)==list(range(mu))
    c=len(orbs([s1],mu)); nc=len(orbs([s1,s2],mu)); nn=len(orbs([s1,s3],mu))
    s=mu-3*c+2*nc+nn-1
    per=orbs([m,h],mu)
    ram=sum(1 for O in per if m[O[0]]!=O[0])
    chi= (1<=s) and ram<=s<=len(per)
    cols=[lift(REL,p,G,mu)[0] for p in range(mu)]
    for O in orbs([m],mu):
        w,e=lift(MER*len(O),O[0],G,mu); assert e==O[0]; cols.append(w)
    h1=H1(cols,mu,2)
    extra=[]
    for O in per:
        p=O[0]
        # generators of stabilizer lattice {(i,j): m^i h^j p = p}
        q=p; ordh=0
        while True:
            q=h[q]; ordh+=1
            if q==p: break
        for j in range(1,ordh+1):
            q=p
            for _ in range(j): q=h[q]
            for i in range(mu+1):
                if q==p:
                    w,e=lift(H*j+MER*i,p,G,mu); assert e==p; extra.append(w); break
                q=m[q]
    gm=H1(cols+extra,mu,2)
    res[k]=(mu,s,ram,len(per),chi,h1,gm)
    print(k,mu,'s=',s,'s0=',ram,'#per=',len(per),'chi=',chi,'H1=',h1,'genmax=',gm)
pass_gm=[k for k in res if res[k][6]==[]]
print('genmax passers',pass_gm,'chi fails',sum(1 for k in res if not res[k][4]),
      'chi&genmax',[k for k in pass_gm if res[k][4]])
