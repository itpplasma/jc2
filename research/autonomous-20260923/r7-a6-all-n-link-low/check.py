"""Exact corroboration; universal proof is the block identity in proof.md."""
from itertools import permutations
import contextlib, io, runpy
P={'a':(0,2,3,1),'b':(1,3,2,0)}
def chain(w,s):
    v=[0]*8
    for x in w:
        v[(0 if x=='a' else 4)+s]+=1
        s=P[x][s]
    return v
R=[]; V=[]
for i in range(4):
    R.append([a-b for a,b in zip(chain('aba',i),chain('bab',i))])
    V.append([a-b for a,b in zip(chain('ababab',i),chain('bababa',i))])
assert R==[[1,0,0,0,0,0,-1,0],[0,1,1,-1,0,-2,1,0],[1,0,0,0,0,0,-1,0],[-1,0,0,2,-1,1,0,-1]]
v=[1,1,1,-3,1,-3,1,1]
assert V==[[0]*8,v,[0]*8,[-x for x in v]]
with contextlib.redirect_stdout(io.StringIO()):
    oracle=runpy.run_path('research/coord-20260922/bl3-r7v-a6-d10-dual-tree/review-opus/cover_chain_oracle.py')
pred=lambda p:oracle['ctype'](p)==[1,3]
r3=oracle['reps'](4,3,pred); r9=oracle['reps'](4,9,pred)
assert set(r3)==set(r9) and len(r3)==24
conjugates=set()
for s in permutations(range(4)):
    inv=[s.index(i) for i in range(4)]
    conjugates.add(tuple(tuple(s[p[inv[i]]] for i in range(4)) for p in P.values()))
assert conjugates==set(r3)
results={oracle['h1'](4,a,b,oracle['alt'](45,'a','b'),oracle['alt'](45,'b','a')) for a,b in r3}
assert results=={((30,),0)}
print('PASS: universal block tables; 24 unique-conjugacy representations at both uniform residue cases; independent n=45 H1=Z/30, free rank 0')
