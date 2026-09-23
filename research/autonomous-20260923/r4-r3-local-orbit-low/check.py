#!/usr/bin/env python3
"""Exact S8 falsifier and independent F3-linear behavioral oracle."""
import itertools, json
from collections import Counter

def compose(a,b): return tuple(a[j] for j in b)
def cycles(a):
    seen=set(); out=[]
    for i in range(len(a)):
        if i in seen: continue
        j=i; c=[]
        while j not in seen: seen.add(j);c.append(j);j=a[j]
        out.append(c)
    return out

def orbit(gens,start=0):
    seen={start}; todo=[start]
    while todo:
        i=todo.pop()
        for g in gens:
            if g[i] not in seen: seen.add(g[i]);todo.append(g[i])
    return seen

def braid(a,b):return compose(compose(a,b),a)==compose(compose(b,a),b)
a=(1,2,0,4,5,3,6,7)
b=(0,6,3,7,1,5,4,2)
assert sorted(map(len,cycles(b)))==[1,1,3,3]
assert braid(a,b) and len(orbit([a,b]))==8
# Negative control: equal generators obey braid but are intransitive.
assert braid(a,a) and len(orbit([a,a]))==3
# Deliberately changed b remains the same type but fails braid.
mut=tuple([b.index(i) for i in range(8)])
assert sorted(map(len,cycles(mut)))==[1,1,3,3] and not braid(a,mut)
counts=Counter()
for q in itertools.permutations(range(8)):
    if sorted(map(len,cycles(q)))==[1,1,3,3] and braid(a,q):
        counts[len(orbit([a,q]))]+=1
assert counts[8]==18
# Independent representation: 2x2 matrices over F3, no permutation composition.
def mm(A,B):return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2))%3 for i in range(2) for j in range(2))
A=(1,1,0,1);B=(1,0,2,1);I=(1,0,0,1)
assert mm(mm(A,B),A)==mm(mm(B,A),B)
G={I};todo=[I]
while todo:
    M=todo.pop()
    for T in [A,B]:
        N=mm(T,M)
        if N not in G:G.add(N);todo.append(N)
vectors={(M[0],M[2]) for M in G}
assert len(G)==24 and vectors==set(itertools.product(range(3),repeat=2))-{(0,0)}
for T in [A,B]:
    assert mm(mm(T,T),T)==I and T!=I
    assert sum(((T[0]*x+T[1]*y)%3,(T[2]*x+T[3]*y)%3)==(x,y) for x,y in vectors)==2
# Saturation of VOB's numerical threshold on eleven anonymous sheets.
a11=a+(8,9,10);b11=b+(8,9,10)
ts=[]
for j in [8,9,10]:
    p=list(range(11));p[0],p[j]=p[j],p[0];ts.append(tuple(p))
assert len(orbit([a11,b11]+ts))==11
assert len(orbit([a11,b11]+ts[:2]))==10
print(json.dumps({'status':'PASS','fixed_a_braid_solutions_by_orbit_of_1':dict(sorted(counts.items())), 'matrix_group_order':len(G),'matrix_orbit_size':len(vectors),'eleven_sheet_transitive':True},sort_keys=True))
