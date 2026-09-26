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


rels=[[1,1,1,3],[1,3,-1,-3],[2,3,-2,-3],[4,4,-3,2,2],[5,5,5,-3,2,2],[4,-5,2,2,2,-3]]
n=4;ident=tuple(range(n));x=cycle(n,(0,1));y=cycle(n,(0,1,2));d=product(x,inverse(y));m1=[-2,-1]
active=[i for i in range(n) if d[i]!=i]+[3]
results=[]
for triple in itertools.permutations(active,3):
 if triple[0]!=min(triple):continue
 cv=Cover([cycle(n,triple),d,ident,x,y]);orbs=cv.orbits(m1)
 print(triple, [(a,cv.homology(rels,[(m1 if len(o)==1 else m1*a+[-3],o[0]) for o in orbs])) for a in [10,12,14]])
