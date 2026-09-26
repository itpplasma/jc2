from itertools import combinations,product
from collections import Counter
import json

def make(a,b,c,offset):
    pts=[(i,j) for j in range(c) for i in range(a)]
    ids={p:offset+k for k,p in enumerate(pts)}
    def red(x,y):
        q,r=divmod(y,c); return ((x-q*b)%a,r)
    return pts,ids,lambda x,y:ids[red(x,y)]
X=[];Y=[];H=[];labels=[]
for a,b,c in [(9,3,1),(18,14,1),(9,1,3)]:
    pts,ids,idx=make(a,b,c,len(X))
    for x,y in pts:
        X.append(idx(x+1,y));Y.append(idx(x,y+1));H.append(idx(x+2,y+3));labels.append((a,b,c,x,y))
XY=[Y[X[i]] for i in range(54)]
cycles=[];where={}
for i in range(54):
    if i in where:continue
    cy=[];j=i
    while j not in where:
        where[j]=(len(cycles),len(cy));cy.append(j);j=H[j]
    assert j==i and len(cy)==9
    cycles.append(cy)
assert len(cycles)==6
p=[];ps=[]
for cy in cycles:
    j,s=where[XY[cy[0]]];p.append(j);ps.append(s)
print('quotient_xy',p,ps)
count=Counter();witness=None
for pair in combinations(range(1,6),2):
    tri1=(0,)+pair; tri2=tuple(i for i in range(6) if i not in tri1)
    for a,b in product([0,1],repeat=2):
        T1=tri1 if a==0 else (tri1[0],tri1[2],tri1[1]); T2=tri2 if b==0 else (tri2[0],tri2[2],tri2[1]); trips=(T1,T2)
        tau={T[i]:T[(i+1)%3] for T in trips for i in range(3)}
        # fixed m fibre-cycles require tau[j]=p[j] and matching phase.
        fixed_candidates=[j for j in range(6) if tau[j]==p[j]]
        if len(fixed_candidates)<2:continue
        for ss in product(range(9),repeat=4):
            shifts={}
            for k,T in enumerate(trips):
                shifts[T[0]]=ss[2*k];shifts[T[1]]=ss[2*k+1];shifts[T[2]]=(1-ss[2*k]-ss[2*k+1])%9
            if sum(shifts[j]==ps[j] for j in fixed_candidates)!=2:continue
            t=[0]*54
            for j in range(6):
                for k,i in enumerate(cycles[j]):t[i]=cycles[tau[j]][(k+shifts[j])%9]
            inv=[0]*54
            for i,j in enumerate(t):inv[j]=i
            m=[XY[inv[i]] for i in range(54)]
            if any((m[i]!=i and m[m[m[m[i]]]]!=H[i]) for i in range(54)):continue
            seen=set();lens=[]
            for i in range(54):
                if i in seen:continue
                cy=[];j=i
                while j not in seen:seen.add(j);cy.append(j);j=m[j]
                lens.append(len(cy))
            if sorted(lens)!=[1]*18+[36]:continue
            # connectivity of x,y,t
            reach={0};todo=[0]
            while todo:
                i=todo.pop()
                for perm in (X,Y,t):
                    j=perm[i]
                    if j not in reach:reach.add(j);todo.append(j)
            if len(reach)!=54:continue
            count['survivors']+=1
            if witness is None:witness={'X':X,'Y':Y,'t':t,'H':H,'m':m,'labels':labels}
print(dict(count))
if witness:
    with open('research/autonomous-20260923/row8c-two-level-transport-low/witness.json','w') as f:json.dump(witness,f)
