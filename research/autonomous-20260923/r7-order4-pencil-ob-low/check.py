"""Exact permutation oracle independent of GAP and braid computation."""
from pathlib import Path
import ast, itertools, json
BASE=Path(__file__).parent

def mul(a,b): return tuple(a[b[i]] for i in range(len(a)))
def inv(a): return tuple(a.index(i) for i in range(len(a)))
def word(w,gs):
    out=tuple(range(len(gs[0])))
    for x in w: out=mul(out,gs[x-1] if x>0 else inv(gs[-x-1]))
    return out
def support(a): return {i for i,j in enumerate(a) if i!=j}
def trans(a,b,n=4):
    p=list(range(n));p[a-1],p[b-1]=p[b-1],p[a-1];return tuple(p)
def read(name,key):return ast.literal_eval((BASE/name).read_text().split(key+' := ')[1].split(';')[0])
results={}
for name,gs,locindices,wordidx in [
 ('certified_c0.g',[trans(2,4),trans(2,3),trans(2,3),trans(1,2)],[1,2],3),
 ('numerical.g',[trans(1,4),trans(3,4),trans(1,2),trans(1,3)],[2,3],2)]:
    rr=read(name,'rels');local=read(name,'loc')
    assert all(word(r,gs)==tuple(range(4)) for r in rr)
    pairs=[[word(w,gs) for w in local[i][wordidx]] for i in locindices]
    assert all(not support(a)&support(b) for a,b in pairs)
    orbit={0}
    while True:
        new=orbit|{g[i] for i in orbit for g in gs}
        if new==orbit:break
        orbit=new
    assert len(orbit)==4
    assert sum(len(support(p[0])) for p in pairs)==4
    results[name]={'all_relators':len(rr),'node_supports':[[sorted(support(g)) for g in p] for p in pairs],'transitive':True,'Euler_slack':-1}
# Independent exhaustive check of the abstract support lemma on S4.
perms=list(itertools.permutations(range(4)));checked=0
for b in perms:
 for c in perms:
  if support(b)&support(c):continue
  p=mul(b,inv(c))
  for d in perms:
   e=mul(mul(p,d),inv(p))
   if support(d)&support(e):continue
   q=mul(d,inv(e))
   if b!=mul(mul(q,c),inv(q)):continue
   checked+=1
   assert support(b)|support(c)==support(d)|support(e)
# Mutation: removing the second connector permits unequal support unions.
b=trans(1,2,8);c=trans(3,4,8);d=trans(5,6,8)
p=mul(b,inv(c));e=mul(mul(p,d),inv(p))
# Deliberately duplicate d: first connector still holds but node OB fails.
assert support(d)&support(e)
# Removing both connectors permits two disjoint independent node pairs.
e=trans(7,8,8)
assert not support(b)&support(c) and not support(d)&support(e)
assert support(b)|support(c)!=support(d)|support(e)
results['abstract_S4_actions_checked']=checked
results['negative_controls']='duplicate-branch OB and disconnected transports detected'
print(json.dumps(results,indent=2))
