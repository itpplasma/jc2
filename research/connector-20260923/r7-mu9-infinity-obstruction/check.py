# Exact supplementary check; no external packages. Run from this directory.
from itertools import combinations, permutations
from collections import Counter
import json,time
N=9
ID=tuple(range(N))
def cyc(xs):
 a=list(ID)
 for x,y in zip(xs,xs[1:]+xs[:1]):a[x]=y
 return tuple(a)
def mul(a,b):return tuple(a[b[i]] for i in range(N))
def inv(a):
 b=[0]*N
 for i,v in enumerate(a):b[v]=i
 return tuple(b)
def conj(a,b):return mul(inv(b),mul(a,b))
def ctype(a):
 seen=set();ls=[]
 for i in range(N):
  if i in seen:continue
  j=i;l=0
  while j not in seen:seen.add(j);l+=1;j=a[j]
  ls.append(l)
 return tuple(sorted(ls,reverse=True))
def canon(T):
 # Transitive marked triples: a root in the first cycle fixes every label.
 out=[]
 for r in range(N):
  if T[0][r]==r:continue
  order=[r];index={r:0}
  for v in order:
   for p in T:
    w=p[v]
    if w not in index:index[w]=len(order);order.append(w)
  if len(order)!=N:raise ValueError('not transitive')
  out.append(tuple(tuple(index[p[v]] for v in order) for p in T))
 return min(out)
def q1(T):
 a,b,c=T
 return (b,conj(a,b),c)
def q2(T):
 a,b,c=T
 return (a,c,conj(b,c))
def y(T):return q2(q1(T))
def power(a,k):
 out=ID
 while k:
  if k&1:out=mul(out,a)
  a=mul(a,a);k//=2
 return out
def ptype(a,b):
 sa={i for i in range(N) if a[i]!=i};sb={i for i in range(N) if b[i]!=i}
 U=len(sa|sb)
 if not sa&sb:return 'node'
 ab=mul(a,b);cur=ID;period=0
 while True:
  period+=1;cur=mul(cur,ab)
  if cur==ID:break
 hits=[2*k+1 for k in range(period) if mul(power(ab,k),a)==mul(b,power(ab,k))]
 if not hits:return 'other'
 return f'U{U}ord{period}n{hits}'
if __name__=='__main__':
 t=time.time();a=cyc((0,1,2,3));cycles=[]
 for C in combinations(range(N),4):
  mask=sum(1<<i for i in C)
  for P in permutations(C[1:]):cycles.append((cyc((C[0],)+P),mask))
 raw=0;classes=set()
 for b,B in cycles:
  for c,C in cycles:
   if (15|B|C)!=511:continue
   if not ((15&B and 15&C) or (15&B and B&C) or (15&C and B&C)):continue
   raw+=1;classes.add(canon((a,b,c)))
 assert raw==51840 and len(classes)==108
 print('raw',raw,'classes',len(classes),'sec',round(time.time()-t,3),flush=True)
 orbs=[];seen=set()
 for T in sorted(classes):
  if T in seen:continue
  orb={T};q=[T]
  for v in q:
   for w in (canon(q1(v)),canon(q2(v))):
    assert w in classes
    if w not in orb:orb.add(w);q.append(w)
  seen|=orb
  types=Counter(ptype(v[0],v[1]) for v in orb)
  fixedy=[v for v in sorted(orb) if canon(y(v))==v]
  # All infinity conjugacy classes fixed by y correspond to possible d coprime 3.
  data={'size':len(orb),'product':ctype(mul(mul(T[0],T[1]),T[2])),'types':dict(types),'y_fixed':len(fixedy),'representative':T,'y_representatives':fixedy}
  orbs.append(data)
  print({k:v for k,v in data.items() if k not in ('representative','y_representatives')},flush=True)
 assert sorted(o['size'] for o in orbs)==[16,28,28,36]
 for o in orbs:
  if 'U6ord3n[3]' in o['types']:
   assert o['product']==(6,3) and o['y_fixed']==0
 # Deliberately weakened hypotheses: these triples survive all braids.
 T0=(a,a,a)
 assert q1(T0)==T0 and q2(T0)==T0
 assert mul(mul(a,a),a)!=ID  # not transitive on nine; support not coprime on four
 # Verify the full-twist convention and centralizer on all 108 marked classes.
 for T in classes:
  C=mul(mul(T[0],T[1]),T[2])
  assert y(y(y(T)))==tuple(conj(g,C) for g in T)
  commuting=[]
  for image in range(N):
   H={0:image};Q=[0];valid=True
   for v in Q:
    for g in T:
     w=g[v];want=g[H[v]]
     if w in H and H[w]!=want:valid=False;break
     if w not in H:H[w]=want;Q.append(w)
    if not valid:break
   if valid and len(H)==N and len(set(H.values()))==N:
    commuting.append(tuple(H[i] for i in range(N)))
  assert commuting==[ID]
 print('centralizer and full-twist checks: 108 classes PASS')
 print('dropped-hypothesis controls: PASS')
 print('sum',sum(d['size'] for d in orbs),'secs',round(time.time()-t,3))
 json.dump({'raw':raw,'classes':len(classes),'orbits':orbs},open('hurwitz9.json','w'),indent=2)
