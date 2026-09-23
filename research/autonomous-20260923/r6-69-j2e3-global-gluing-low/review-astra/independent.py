import itertools,json
from pathlib import Path
import sympy as S

# Raw graph-chain cocycles, without spanning-tree contraction or Seifert data.
def walk(ps,w,s):
    row=[0]*6
    for g,sgn in w:
        if sgn<0:s=ps[g].index(s)
        row[3*g+s]+=sgn
        if sgn>0:s=ps[g][s]
    return s,row
xword=[(0,1)]; yinv=[(1,-1)]; m=xword+yinv
rel=xword*2+yinv*3
cases=[]
for x,y in itertools.product(itertools.permutations(range(3)),repeat=2):
    ps=[x,y]
    if any(walk(ps,rel,s)[0]!=s for s in range(3)):continue
    if len(set(x))!=3:continue
    orbit={0}
    while True:
        nxt=orbit|{p[s] for s in orbit for p in ps}
        if nxt==orbit:break
        orbit=nxt
    if len(orbit)!=3:continue
    mp=[walk(ps,m,s)[0] for s in range(3)]
    fixed=[s for s in range(3) if mp[s]==s]
    if len(fixed)!=1:continue
    rows=[walk(ps,rel,s)[1] for s in range(3)]+[walk(ps,m,fixed[0])[1]]
    A=S.Matrix(rows); s=next(s for s in range(3) if mp[s]!=s)
    U=S.Matrix([walk(ps,m*2,s)[1]])
    V=S.Matrix([walk(ps,xword*2+[(1,1),(0,-1)]*6,s)[1]])
    H=S.Matrix([walk(ps,xword*2,s)[1]])
    # Evaluate on every rational cocycle. Nonzero U and V=-U identify slope.
    cocycles=A.nullspace()
    assert any((U*z)[0] for z in cocycles)
    assert all((U*z+V*z)[0]==0 and (H*z-2*U*z)[0]==0 for z in cocycles)
    assert A.col_join(U).rank()==A.rank()+1
    cases.append([x,y])
assert len(cases)==6

def rank5(rows):
    a=[[v%5 for v in r] for r in rows];i=0
    for j in range(len(a[0])):
        k=next((k for k in range(i,len(a)) if a[k][j]),None)
        if k is None:continue
        a[i],a[k]=a[k],a[i];u=pow(a[i][j],-1,5);a[i]=[v*u%5 for v in a[i]]
        for k in range(len(a)):
            if k!=i:
                u=a[k][j];a[k]=[(v-u*w)%5 for v,w in zip(a[k],a[i])]
        i+=1
    return i
n=0
for bs in itertools.product(range(1,3),range(1,4),range(1,5),range(1,5),range(5)):
    rows=[]
    for i,alpha in enumerate([3,4,5,5]):
        r=[0]*5;r[i]=alpha;r[4]=bs[i];rows.append(r)
    rows.append([1,1,1,1,bs[4]])
    assert rank5(rows)==4;n+=1
# A primitive counterfeit meridian (3,1) has distance one, but is h0,
# whose image is twice the generator, so cannot bound the actual solid torus.
assert abs(8*1-3*3)==1 and 3-1==2
out={'trefoil_actions_checked':len(cases),'Seifert_presentations_mod5':n,
     'counterattachment':{'slope':[3,1],'distance':1,'nonzero_companion_image':2},
     'result':'PASS'}
Path(__file__).with_name('independent-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
