"""Fresh literal-word/action replay for the full-budget (L) census."""
from pathlib import Path
import ast, re, json
root=Path(__file__).resolve().parents[1]
source=Path('research/coord-20260922/bb6-r7-equal-kappa-strata/L_c1.g').read_text()
relblock=source.split('G:=F/[',1)[1].split('];;',1)[0]
relators=relblock.split(',')
locblock=source.split('LOC:=',1)[1].split('];;',1)[0]
local=[(int(e),g,h) for e,g,h in re.findall(r'\[(\d),([^,\[\]]+),([^,\[\]]+),\d,\d\]',locblock)]
assert len(relators)==21 and len(local)==7

def ident(n): return tuple(range(n))
def compose(p,q): return tuple(q[p[i]] for i in range(len(p)))
def inverse(p): return tuple(p.index(i) for i in range(len(p)))
def word(w, images):
    value=ident(len(images[0]))
    for term in w.split('*'):
        m=re.fullmatch(r'x(\d)\^(-?\d+)',term); assert m, term
        j,e=map(int,m.groups()); q=images[j]
        for _ in range(abs(e)): value=compose(value, q if e>0 else inverse(q))
    return value
def support(p): return {i for i,x in enumerate(p) if i!=x}
def comps(gens,n):
    unseen=set(range(n)); out=[]
    while unseen:
        start=next(iter(unseen)); reached={start}; todo=[start]
        while todo:
            a=todo.pop()
            for g in gens:
                b=g[a]
                if b not in reached: reached.add(b); todo.append(b)
        unseen-=reached; out.append(reached)
    return out
def cycles(g,o):
    todo=set(o); lengths=[]
    while todo:
        x=next(iter(todo)); c=[]; y=x
        while y in todo: todo.remove(y); c.append(y); y=g[y]
        lengths.append(len(c))
    return lengths
raw=(root/'actions.log').read_text()
actions=re.findall(r'ACTION (\d+) (\[.*?\])(?=\s*(?:ACTION|COUNTS))',raw,re.S)
assert len(actions)==33
summary={}
for k,(d,txt) in enumerate(actions,1):
    n=int(d); images=[tuple(x-1 for x in p) for p in ast.literal_eval(txt)]
    assert len(images)==6 and all(len(p)==n and sorted(p)==list(range(n)) for p in images)
    assert all(word(r,images)==ident(n) for r in relators), f'relator failure action {k}'
    assert len(comps(images,n))==1, f'not transitive action {k}'
    c,dmer=images[2],images[0]
    assert support(c) and support(dmer), f'inactive action {k}'
    supports=[]; excess=0; cusp_seen=False
    for e,gword,hword in local:
        g,h=word(gword,images),word(hword,images)
        if e==2:
            assert not support(g)&support(h), f'node condition action {k}'
        if e==3:
            cusp_seen=True
            for o in comps([g,h],n):
                if len(o)==1: continue
                nontriv=[m for m in cycles(g,o) if m>1]
                assert nontriv and len(set(nontriv))==1, f'K2 action {k}'
                excess += len(o)-nontriv[0]
    assert cusp_seen
    s=len(support(c))+len(support(dmer))
    assert s+excess>n-1, f'budget survivor action {k}'
    bucket=summary.setdefault(n,{'actions':0,'pairs':set(),'minimum_margin':None})
    bucket['actions']+=1; bucket['pairs'].add((s,excess))
    margin=s+excess-(n-1)
    bucket['minimum_margin']=margin if bucket['minimum_margin'] is None else min(bucket['minimum_margin'],margin)
print(json.dumps({n:{'actions':v['actions'],'support_excess_pairs':sorted(v['pairs']),'minimum_margin':v['minimum_margin']} for n,v in sorted(summary.items())},indent=2))
