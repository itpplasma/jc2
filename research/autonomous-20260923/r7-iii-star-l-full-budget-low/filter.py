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

raw=root.joinpath('actions.log').read_text()
actions=re.findall(r'ACTION (\d+) (\[.*?\])(?=\s*(?:ACTION|COUNTS))',raw,re.S)
assert len(actions)==33,len(actions)
results=[]
import ast,collections
for i,(degree,data) in enumerate(actions):
 im=[tuple(x-1 for x in p) for p in ast.literal_eval(data)]
 assert all(len(p)==int(degree) for p in im)
 r=verify(f'action_{i+1}',im)
 assert not r['bad_relators'] and r['transitive'] and r['both_active'] and r['node_disjoint']
 r['images']=[list(x+1 for x in p) for p in im]
 results.append(r)
root.joinpath('results.json').write_text(json.dumps(results,indent=2)+'\n')
summary={}
for n in sorted(set(r['degree'] for r in results)):
 rr=[r for r in results if r['degree']==n]
 summary[n]={'node_pass':len(rr),'K2_pass':sum(r['K2'] for r in rr),'budget_pass':sum(r['K2'] and r['budget_left_lower_bound']<=r['budget_right'] for r in rr),'support_excess_pairs':sorted(set((r['support_sum'],r['cusp_excess_lower_bound']) for r in rr)),'minimum_budget_violation':min(r['budget_left_lower_bound']-r['budget_right'] for r in rr)}
print(json.dumps(summary,indent=2))
root.joinpath('summary.json').write_text(json.dumps(summary,indent=2)+'\n')
# Behavioral controls: reviewed support-only counteraction must pass K1/K2
# and fail K3; corrupting its first generator must fail actual group relators.
control=[cycle(9,[3,4]),cycle(9,[1,9]),cycle(9,[2,3],[4,5,7,6]),cycle(9,[1,2],[5,8,6,9]),cycle(9,[2,3],[4,5,7,6]),cycle(9,[2,5])]
c=verify('reviewed_degree9_control',control)
assert not c['bad_relators'] and c['node_disjoint'] and c['K2']
assert c['support_sum']==8 and c['cusp_excess_lower_bound']==3 and c['budget_left_lower_bound']==11
control[0]=cycle(9,[3,8]);m=verify('mutated_relator_control',control)
assert m['bad_relators']==[3,4,5]
print('Behavioral controls PASS: reviewed K1/K2 action rejected by K3; mutation rejected by relators 3,4,5')
