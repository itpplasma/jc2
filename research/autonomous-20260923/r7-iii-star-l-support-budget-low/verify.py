"""Independent exact permutation oracle, reading literal six-strand words."""
from pathlib import Path
import re,json
root=Path(__file__).resolve().parent
source=Path('research/coord-20260922/bb6-r7-equal-kappa-strata/L_c1.g').read_text()
rels=source.split('G:=F/[',1)[1].split('];;',1)[0].split(',')
loc=[(int(e),g,h,int(c),int(d)) for e,g,h,c,d in re.findall(r'\[(\d),([^,\[\]]+),([^,\[\]]+),(\d),(\d)\]',source.split('LOC:=',1)[1])]
assert len(rels)==21 and len(loc)==7

def cycle(n,*cs):
 p=list(range(n))
 for c in cs:
  for x,y in zip(c,c[1:]+c[:1]):p[x-1]=y-1
 return tuple(p)
def mul(p,q):return tuple(q[x] for x in p)
def inv(p):return tuple(p.index(x) for x in range(len(p)))
def evaluate(word,images):
 n=len(images[0]);p=tuple(range(n))
 for f in word.split('*'):
  m=re.fullmatch(r'x(\d)\^(-?\d+)',f);assert m,f
  i,k=map(int,m.groups());q=images[i]
  if k<0:q=inv(q)
  for _ in range(abs(k)):p=mul(p,q)
 return p
def supp(p):return {i for i,j in enumerate(p) if i!=j}
def orbits(ps,n):
 remaining=set(range(n));out=[]
 while remaining:
  seed=min(remaining);o={seed};todo=[seed]
  while todo:
   x=todo.pop()
   for p in ps:
    y=p[x]
    if y not in o:o.add(y);todo.append(y)
  remaining-=o;out.append(sorted(o))
 return out

def verify(name,im):
 n=len(im[0]);bad=[i+1 for i,w in enumerate(rels) if evaluate(w,im)!=tuple(range(n))]
 local=[];ex=0;k2=True
 for index,(e,g,h,c,d) in enumerate(loc,1):
  p,q=evaluate(g,im),evaluate(h,im)
  entry={'entry':index,'exponent':e,'pair':[list(x+1 for x in p),list(x+1 for x in q)],'overlap':sorted(x+1 for x in supp(p)&supp(q))}
  if e==3:
   details=[]
   for o in orbits([p,q],n):
    if len(o)==1:continue
    lens=[len(t) for t in orbits([p],n) if set(t)<=set(o) and len(t)>1]
    if len(set(lens))!=1:k2=False
    else:
     delta=len(o)-lens[0];ex+=delta;details.append({'orbit':[x+1 for x in o],'nontrivial_cycle_lengths':lens,'excess_lower_bound':delta})
   entry['cusp_orbits']=details
  local.append(entry)
 support=[len(supp(im[2])),len(supp(im[0]))]
 result={'name':name,'degree':n,'bad_relators':bad,'transitive':len(orbits(im,n))==1,'both_active':all(support),'support_sizes':support,'support_sum':sum(support),'node_disjoint':all(not l['overlap'] for l in local if l['exponent']==2),'K2':k2,'cusp_excess_lower_bound':ex,'budget_left_lower_bound':sum(support)+ex,'budget_right':n-1,'local':local}
 return result
im9=[cycle(9,[3,4]),cycle(9,[1,9]),cycle(9,[2,3],[4,5,7,6]),cycle(9,[1,2],[5,8,6,9]),cycle(9,[2,3],[4,5,7,6]),cycle(9,[2,5])]
im6=[cycle(6,[3,4]),cycle(6,[1,6]),cycle(6,[2,3],[4,5]),cycle(6,[1,2],[5,6]),cycle(6,[2,3],[4,5]),cycle(6,[2,5])]
results=[verify('counteraction_degree9',im9),verify('positive_K1_degree6',im6)]
for r in results:
 assert not r['bad_relators'] and r['transitive'] and r['both_active'] and r['node_disjoint'] and r['K2']
assert results[0]['support_sum']==8 and results[0]['degree']==9
assert results[0]['budget_left_lower_bound']>8
mut=im9.copy();mut[0]=cycle(9,[3,8]);negative=verify('mutated_first_generator',mut)
assert negative['bad_relators'];results.append(negative)
root.joinpath('oracle.json').write_text(json.dumps(results,indent=2)+'\n')
for r in results:print({k:v for k,v in r.items() if k!='local'})
