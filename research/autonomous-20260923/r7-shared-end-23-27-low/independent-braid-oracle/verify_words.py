"""Exact sufficient direct-product criterion on independent oracle presentations.
This verifies a consequence of a numerically obtained presentation, not its topology.
"""
import ast, json
from pathlib import Path
D=Path(__file__).parent

def red(w):
    r=[]
    for a in w:
        if r and r[-1]==-a:r.pop()
        else:r.append(a)
    return r

def cyclic(w):
    w=red(w)
    while len(w)>1 and w[0]==-w[-1]:w=w[1:-1]
    inv=[-a for a in w[::-1]]
    return min(tuple(v[i:]+v[:i]) for v in [w,inv] for i in range(len(v))) if w else ()

def check(rels, mer):
    parts=[{abs(w[0]) for w in m if len(w)==1} for m in mer]
    assert not parts[0]&parts[1]
    allgens={abs(a) for r in rels for a in r}|{abs(a) for m in mer for w in m for a in w}
    assert parts[0]|parts[1]==allgens
    canon={cyclic(r) for r in rels}
    for a in parts[0]:
        for b in parts[1]:
            assert cyclic([a,b,-a,-b]) in canon
    for i,m in enumerate(mer):
        for w in m:
            assert red([a for a in w if abs(a) in parts[1-i]])==[]
    return [sorted(p) for p in parts]

out={}
for name in ['A2A6','A1A6']:
    txt=(D/('words_'+name+'.txt')).read_text()
    r,m=txt.split('MERIDIANS=')
    rels=ast.literal_eval(r.removeprefix('RELS=').strip())
    mer=ast.literal_eval(m.strip())
    parts=check(rels,mer)
    # Deliberate mutation: remove every cross-commutator relator.
    bad=[r for r in rels if len(r)!=4]
    try: check(bad,mer)
    except AssertionError: mutation_rejected=True
    else: mutation_rejected=False
    assert mutation_rejected
    out[name]={'cross_commuting_normal_closures':True,'generator_parts':parts,'deleted_cross_relators_rejected':True}
print(json.dumps(out,indent=2))
