import itertools
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
n=6
I=tuple(range(n))
def cyc(*cs):
 p=list(I)
 for cc in cs:
  for a,b in zip(cc,cc[1:]+cc[:1]):p[a]=b
 return tuple(p)
def inv(p):return tuple(p.index(i) for i in I)
def mul(p,q):return tuple(q[p[i]] for i in I)
x=cyc((0,1),(3,4));y=cyc((0,1,2),(3,4,5));d=mul(x,inv(y));active=[i for i in I if d[i]!=i]
# positive words followed left to right
rels=[[1,1,1,3],[1,3,-1,-3],[2,3,-2,-3],[4,4,-3,2,2],[5,5,5,-3,2,2],[4,-5,2,2,2,-3]]
for cc in itertools.permutations(active,3):
 if cc[0]!=min(cc):continue
 ps=[cyc(cc),d,I,x,y];mword=[-2,-1]
 def walk(word,s):
  row=[0]*(5*n)
  for a in word:
   g=abs(a)-1
   if a>0:row[g*n+s]+=1;s=ps[g][s]
   else:s=inv(ps[g])[s];row[g*n+s]-=1
  return s,row
 m=tuple(walk(mword,s)[0] for s in I)
 if any(walk(w,s)[0]!=s for w in rels for s in I):continue
 orbs=[];unseen=set(I)
 while unseen:
  s=min(unseen);o=[];u=s
  while u not in o:o.append(u);unseen.remove(u);u=m[u]
  orbs.append(o)
 if sorted(map(len,orbs))!=[1,1,1,3]:continue
 rows=[walk(w,s)[1] for w in rels for s in I]
 for o in orbs:
  w=mword if len(o)==1 else mword*12+[-3]
  end,row=walk(w,o[0]);assert end==o[0];rows.append(row)
 # spanning tree edges impose gauge, equivalent quotient C1 by im tree
 seen={0};tree=[]
 while len(seen)<n:
  for g,p in enumerate(ps):
   for s in list(seen):
    t=p[s]
    if t not in seen:seen.add(t);tree.append(g*n+s)
 keep=[i for i in range(5*n) if i not in tree]
 mat=S.Matrix([[r[i] for i in keep] for r in rows]);diag=smith_normal_form(mat,domain=ZZ)
 ds=[abs(diag[i,i]) for i in range(len(keep))]
 print(cc,orbs,'H1', [int(z) for z in ds if z!=1])
