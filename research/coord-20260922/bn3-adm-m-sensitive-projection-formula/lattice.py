# Boundary lattices of SNC completions: source A^2 carrying E_m (m=1,2,3), target carrying E'_k.
# alpha(D) := (M^{-1})_{DD} = <Z_D,Z_D>, Z_D the boundary class dual to D (model independent).
# Route 1: toric self-intersections + free blowups, exact sympy inverse.
# Route 2: tree formula alpha = b^2 * alpha_normalised, alpha(mono(x:-1,y:s)) = -s (s>=-1 side
#          of root), free blowup lowers alpha(ord) by 1 (checked against route 1).
import sympy as sp
def toric(rays):   # rays cyclic, counterclockwise; returns self-intersections
    n=len(rays); si=[]
    for i in range(n):
        a,b,c=rays[i-1],rays[i],rays[(i+1)%n]
        s=[a[0]+c[0],a[1]+c[1]]
        k=s[0]//b[0] if b[0] else s[1]//b[1]
        assert s[0]==k*b[0] and s[1]==k*b[1]
        si.append(-k)
    return si
def model(rays, inf_idx):
    si=toric(rays); names=[str(rays[i]) for i in inf_idx]
    n=len(inf_idx); M=sp.zeros(n,n)
    for a in range(n):
        M[a,a]=si[inf_idx[a]]
        for b in range(n):
            if a!=b and abs(inf_idx[a]-inf_idx[b]) in (1,len(rays)-1): M[a,b]=1
    return names,M
def blow_free(names,M,on,new):
    i=names.index(on); n=len(names); N=sp.zeros(n+1,n+1)
    N[:n,:n]=M; N[i,i]-=1; N[n,n]=-1; N[i,n]=N[n,i]=1
    return names+[new],N
def alpha(names,M,a,b=None):
    Mi=M.inv(); return Mi[names.index(a),names.index(b or a)]
out=[]
for m in (1,2,3):
    rays=[(1,0),(0,1)]+[(-j,j+1) for j in range(1,m+1)]+[(-1,1),(-1,0),(-1,-1)]
    inf=list(range(2,len(rays)))
    names,M=model(rays,inf)
    names,M=blow_free(names,M,str((-m,m+1)),'E'); names,M=blow_free(names,M,'E','M')
    d=M.det(); sig=sum(1 for e in M.eigenvals(multiple=True) if e>0)
    D0=str((-m,m+1))
    r=dict(m=m,det=d,npos=sig,
      selfint={k:M[names.index(k),names.index(k)] for k in ['(-1, -1)','(-1, 0)','(-1, 1)',D0,'E','M']},
      alpha={k:alpha(names,M,k) for k in ['(-1, -1)','(-1, 0)','(-1, 1)',D0,'E','M']},
      alphaEM=alpha(names,M,'E','M'))
    # route 2
    r2={'L':1,'D10':0,'D11':-1,'D0':-m*(m+1),'E':-m*(m+1)-1,'M':-m*(m+1)-2,'EM':-m*(m+1)-1}
    print('SOURCE m=%d'%m, r); print('   route2', r2)
rays=[(1,0),(0,1),(-1,-1),(-2,-3),(-1,-2),(0,-1)]
names,M=model(rays,[2,3,4,5]); prev='(-2, -3)'
for k in range(1,8):
    names,M=blow_free(names,M,prev,"E'%d"%k); prev="E'%d"%k
print('TARGET det',M.det(),'npos',sum(1 for e in M.eigenvals(multiple=True) if e>0))
print('   alpha L',alpha(names,M,'(-1, -1)'),'E0',alpha(names,M,'(-2, -3)'),
      {k:alpha(names,M,"E'%d"%k) for k in range(1,8)}, ' route2: 6-k')
print('   selfint', {n:M[i,i] for i,n in enumerate(names)})
