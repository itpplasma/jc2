#!/usr/bin/env python3
"""Exact cellular H1 of the full six-sheet cover and its marked fillings.
Independent of the Seifert cone/determinant obstruction; no search cutoff.
Right actions: words traverse letters in the displayed order.
"""
import itertools, json
from pathlib import Path
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

def cycle(n,*cycles):
    p=list(range(n))
    for cc in cycles:
        for a,b in zip(cc,cc[1:]+cc[:1]):p[a]=b
    return tuple(p)
def inverse(p):return tuple(p.index(i) for i in range(len(p)))
def product(p,q):return tuple(q[p[i]] for i in range(len(p)))
def inverse_word(w):return [-a for a in reversed(w)]
class Cover:
    def __init__(self,ps):
        self.ps=ps;self.n=len(ps[0]);self.inv=[inverse(p) for p in ps]
    def walk(self,w,s):
        row=[0]*(len(self.ps)*self.n)
        for a in w:
            g=abs(a)-1
            if a>0:row[g*self.n+s]+=1;s=self.ps[g][s]
            else:s=self.inv[g][s];row[g*self.n+s]-=1
        return s,row
    def orbits(self,w):
        p=tuple(self.walk(w,s)[0] for s in range(self.n));unseen=set(range(self.n));ans=[]
        while unseen:
            s=min(unseen);o=[]
            while s not in o:o.append(s);unseen.remove(s);s=p[s]
            ans.append(o)
        return ans
    def columns(self):
        seen={0};tree=[]
        while len(seen)<self.n:
            prev=len(seen)
            for g,p in enumerate(self.ps):
                for s in list(seen):
                    if p[s] not in seen:seen.add(p[s]);tree.append(g*self.n+s)
            assert len(seen)>prev,'disconnected cover'
        return [i for i in range(len(self.ps)*self.n) if i not in tree]
    def matrix(self,rels,fillings):
        loops=[(r,s) for r in rels for s in range(self.n)]+fillings
        rows=[]
        for w,s in loops:
            end,row=self.walk(w,s)
            if end!=s:raise ValueError('nonclosed marked lift')
            rows.append(row)
        keep=self.columns()
        return S.Matrix([[r[i] for i in keep] for r in rows])
    def homology(self,rels,fillings):
        mat=self.matrix(rels,fillings);diag=smith_normal_form(mat,domain=ZZ)
        ds=[abs(int(diag[i,i])) for i in range(mat.cols)]
        return {'free_rank':ds.count(0),'torsion':[z for z in ds if z>1]}

# Companion calibration uses its raw two-generator trefoil CW complex.
t=Cover([cycle(3,(0,1)),cycle(3,(0,1,2))]);m=[1,-2];h=[1,1]
orbits=t.orbits(m);fixed=next(o[0] for o in orbits if len(o)==1)
double=next(o[0] for o in orbits if len(o)==2)
comp=t.homology([[1,1,-2,-2,-2]],[(m,fixed)])
assert comp=={'free_rank':1,'torsion':[]}
mat=t.matrix([[1,1,-2,-2,-2]],[(m,fixed)]);keep=t.columns()
ns=mat.nullspace();assert len(ns)==1
v=ns[0];v*=S.ilcm(*[a.q for a in v]);v/=S.igcd(*list(v))
def evaluate(w):
    end,row=t.walk(w,double);assert end==double
    return int((S.Matrix([[row[i] for i in keep]])*v)[0])
U=evaluate(m*2);V=evaluate(h+inverse_word(m)*6);H=evaluate(h)
assert abs(U)==1 and V==-U and H==2*U
assert evaluate(m*2+h+inverse_word(m)*6)==0
assert evaluate(m*2+inverse_word(h+inverse_word(m)*6))!=0

# Target full cable/companion presentation; no Seifert filling orders used.
rels=[[1,1,1,3],[1,3,-1,-3],[2,3,-2,-3],
      [4,4,-3,2,2],[5,5,5,-3,2,2],[4,-5,2,2,2,-3]]
n=6;ident=tuple(range(n));x=cycle(n,(0,1),(3,4));y=cycle(n,(0,1,2),(3,4,5))
d=product(x,inverse(y));active=[i for i in range(n) if d[i]!=i];m1=[-2,-1]
results=[]
for triple in itertools.permutations(active,3):
    if triple[0]!=min(triple):continue
    cv=Cover([cycle(n,triple),d,ident,x,y]);orbs=cv.orbits(m1)
    assert sorted(map(len,orbs))==[1,1,1,3]
    def fills(exponent):
        return [(m1 if len(o)==1 else m1*exponent+[-3],o[0]) for o in orbs]
    actual=cv.homology(rels,fills(12));assert actual=={'free_rank':0,'torsion':[35]}
    changed=cv.homology(rels,fills(9));assert changed!=actual
    try:cv.homology(rels,fills(11))
    except ValueError:rejected=True
    else:rejected=False
    assert rejected
    results.append({'cone_cycle':triple,'meridian_orbits':orbs,'actual_H1':actual,
                    'changed_cap_exponent_9_H1':changed,'exponent_11_nonclosed':rejected})
assert len(results)==8
# Identity cone is not another valid attachment: wrong missing orbit profile.
bad=Cover([ident,d,ident,x,y]);bad_profile=sorted(map(len,bad.orbits(m1)))
assert bad_profile!=[1,1,1,3]
# Degree-one cover filled by the meridian is the base source sphere.
base=Cover([(0,)]*5);positive=base.homology(rels,[(m1,0)])
assert positive=={'free_rank':0,'torsion':[]}
out={'arithmetic':'exact ZZ and QQ; all 8 normalized attachments',
     'companion_H1':comp,'companion_U_V_h_images':[U,V,H],
     'results':results,'mutated_identity_cone_orbits':bad_profile,
     'degree_one_meridian_filling_H1':positive}
path=Path(__file__).with_name('oracle-results.json');path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'attachments':len(results),'all_actual_H1':'Z/35',
                  'companion_U_V_h':[U,V,H],'changed_cap_H1':results[0]['changed_cap_exponent_9_H1'],
                  'positive_and_mutated_controls':'PASS','output':str(path)},indent=2))
