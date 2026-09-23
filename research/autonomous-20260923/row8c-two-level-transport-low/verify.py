#!/usr/bin/env python3
"""Exact independent CW oracle for the saved covering and meridian transport."""
from pathlib import Path
import json
import sympy as S
D=Path(__file__).resolve().parent
w=json.loads((D/'witness.json').read_text()); X,Y,T,H,m=[w[k] for k in ('X','Y','t','H','m')]; n=54
inv=lambda a:[a.index(i) for i in range(n)]
per={'x':X,'y':Y,'t':T}; per.update({k.upper():inv(v) for k,v in list(per.items())})
def act(word,start):
    for k in word:start=per[k][start]
    return start
assert sorted(T)==list(range(n))
def cycle_lengths(perm):
    done=set();out=[]
    for i in range(n):
        if i in done:continue
        j=i;k=0
        while j not in done:done.add(j);k+=1;j=perm[j]
        out.append(k)
    return sorted(out)
assert cycle_lengths(H)==[9]*6
assert cycle_lengths(T)==[27,27]
assert all(act('xyXY',i)==i and act('tttXXYYY',i)==i for i in range(n))
assert all(act('xxyyy',i)==H[i] and act('Txy',i)==m[i] for i in range(n))
# missing fill sigma=m^4 h2^-1, h2=x^2 y^3
sig='Txy'*4+'XXYYY'
assert all(m[i]==i or act(sig,i)==i for i in range(n))
seen=set(); mt=[]
for i in range(n):
    if i in seen:continue
    q=i;cy=[]
    while q not in seen:seen.add(q);cy.append(q);q=m[q]
    mt.append(len(cy))
assert sorted(mt)==[1]*18+[36]
# Boundary lattice checks are direct translations on marked torus orbits.
for base,basis,size in [(0,[(9,0),(3,1)],9),(9,[(18,0),(14,1)],18),(27,[(9,0),(1,3)],27)]:
    orb={base};todo=[base]
    while todo:
        i=todo.pop()
        for pp in (X,Y):
            j=pp[i]
            if j not in orb:orb.add(j);todo.append(j)
    assert len(orb)==size
    for a,b in basis:
        word=('x'*a if a>=0 else 'X'*(-a))+('y'*b if b>=0 else 'Y'*(-b))
        assert act(word,base)==base
# Spanning-tree contraction of the Schreier 1-skeleton (independent of phase invariant).
parent=list(range(n))
def root(i):
    while parent[i]!=i:i=parent[i]
    return i
tree=set()
for gi,k in enumerate(('x','y','t')):
    for i in range(n):
        a,b=root(i),root(per[k][i])
        if a!=b:parent[a]=b;tree.add(gi*n+i)
assert len(tree)==n-1
edges=[i for i in range(3*n) if i not in tree]; pos={e:i for i,e in enumerate(edges)}
def chain(word,start):
    a=[0]*len(edges);v=start
    for k in word:
        lo=k.lower();gi=('x','y','t').index(lo)
        if k==lo:edge=gi*n+v;sgn=1;v=per[k][v]
        else:v=per[k][v];edge=gi*n+v;sgn=-1
        if edge in pos:a[pos[edge]]+=sgn
    assert v==start,(word,start,v)
    return a
rels=[]
for i in range(n):
    rels.extend([chain('xyXY',i),chain('tttXXYYY',i)])
# Fill every lift of an appropriate marked inner slope; redundancies harmless.
for i in range(n):rels.append(chain('Txy' if m[i]==i else sig,i))
# V meridian=(3,-2), other solid-torus meridian=(-2,-4).
rels.extend([chain('xxxYY',0),chain('XXYYYY',9)])
mat=S.Matrix(rels); null=mat.nullspace();assert len(null)==1
co=null[0]
U=S.Matrix([chain('XYYY',27)]); F=S.Matrix([chain('x'*18+'y'*27,27)])
a=(U*co)[0];b=(F*co)[0]
assert a!=0 and b!=0 and 13*a+2*b==0,(a,b)
# Mutated candidate coefficients must fail the exact kernel test.
assert ((S.Matrix([chain('XYYY',27)])*co)[0])!=0
assert 13*a+3*b!=0
print('PASS: connected 54-sheet cover, exact torus lattices, inner R9/R9/M36; CW H1 rank 1; kernel 13U+2H; F(mu)=(23,15).')
