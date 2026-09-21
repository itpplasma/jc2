"""Exact combinatorial E8 ribbon-face search/certificate (no group enumeration)."""
from itertools import product

def red(w):
    o=[]
    for x in w:
        if o and o[-1]==-x:o.pop()
        else:o.append(x)
    return tuple(o)
def inv(w): return tuple(-x for x in reversed(w))
def mul(*ws): return red(sum((list(w) for w in ws),[]))
def subst(w,ims):
    return red(sum((list(ims[x-1] if x>0 else inv(ims[-x-1])) for x in w),[]))

# Crossing vertices: zp,zb,ba,zc,cd,de,ef = 0,...,6.
# Curves: z,a,d,f | p,b,c,e = 0,...,7.
ends={1:(0,1),2:(1,3),3:(3,0),4:(0,0),5:(1,2),6:(2,1),
      7:(2,2),8:(3,4),9:(4,3),10:(4,5),11:(5,4),
      12:(5,6),13:(6,5),14:(6,6)}
core={0:(1,2,3),1:(7,),2:(10,11),3:(14,),
      4:(4,),5:(5,6),6:(8,9),7:(12,13)}
owner={0:0,1:0,2:0,3:0,4:1,5:1,6:1,7:1}
edge_owner={e:v for v,es in core.items() for e in es}
at={0:(0,4),1:(0,5),2:(1,5),3:(0,6),4:(2,6),5:(2,7),6:(3,7)}
labels={3:1,7:2,11:3,14:4,4:5,6:6,9:7,13:8}
def word(es): return red(labels[abs(e)]*(1 if e>0 else -1) for e in es if abs(e) in labels)
def endpoint(e,initial=False):
    a,b=ends[abs(e)]
    if e<0:a,b=b,a
    return a if initial else b
def cycle(v,x,sgn=1):
    es=core[v] if sgn==1 else inv(core[v])
    i=next(i for i,e in enumerate(es) if endpoint(e,True)==x)
    return es[i:]+es[:i]

rots=[]
for x,(av,bv) in at.items():
    Aout=next(e for e in core[av] if endpoint(e,True)==x)
    Ain=next(e for e in core[av] if endpoint(e)==x)
    Bout=next(e for e in core[bv] if endpoint(e,True)==x)
    Bin=next(e for e in core[bv] if endpoint(e)==x)
    rots.append((Aout,Bout,-Ain,-Bin))
sigma={r[i]:r[(i+1)%4] for r in rots for i in range(4)}
boundary=[]; cur=1
while cur not in boundary:
    boundary.append(cur); cur=sigma[-cur]
assert cur==1 and len(boundary)==28

def marking(bd,index,flip=-1):
    edge=bd[index]; v=edge_owner[abs(edge)]
    sgn=(1 if edge>0 else -1)*flip; start=endpoint(edge,True)
    tail=word(bd[:index]); es=cycle(v,start,sgn)
    q=mul(tail,word(es),inv(tail)); other=1-owner[v]; ins=[]
    if flip==-1:
        w=at[start][other]; ts=-sgn if other==0 else sgn
        ins.extend(cycle(w,start,ts))
    for j,e in enumerate(es):
        ins.append(e)
        if flip==-1 and j==len(es)-1:continue
        x=endpoint(e); w=at[x][other]; ts=-sgn if other==0 else sgn
        ins.extend(cycle(w,x,ts))
    return q,mul(tail,word(ins),inv(tail))

def contains(gs,target):
    # Stallings folding, copied from the independently inspectable E6 probe.
    par=[0]; edges=[]
    def fresh():par.append(len(par));return len(par)-1
    def root(x):
        while par[x]!=x:par[x]=par[par[x]];x=par[x]
        return x
    for w in gs:
        x=0
        for j,a in enumerate(w):
            y=0 if j==len(w)-1 else fresh(); edges += [(x,a,y),(y,-a,x)]; x=y
    while True:
        tr={}; changed=False
        for x,a,y in edges:
            x,y=root(x),root(y); key=(x,a)
            if key in tr and root(tr[key])!=y:par[y]=root(tr[key]);changed=True
            else:tr[key]=y
        if not changed:break
    tr={(root(x),a):root(y) for x,a,y in edges};x=root(0)
    for a in target:
        if (x,a) not in tr:return False
        x=tr[x,a]
    return x==root(0)

leaves={4:0,1:5,3:7} # leaf curve -> neighbour curve
found=None
for cut in range(28):
    bd=boundary[cut:]+boundary[:cut]
    flags=[[j for j,e in enumerate(bd) if edge_owner[abs(e)]==v] for v in range(8)]
    opts=[[marking(bd,j) for j in js] for js in flags]
    for choice in product(*opts):
        qs=[x[0] for x in choice]; ims=[x[1] for x in choice]; modes=[]
        for leaf,nei in leaves.items():
            if ims[leaf]==mul(qs[leaf],inv(qs[nei])):modes.append(1)
            elif ims[leaf]==mul(qs[nei],qs[leaf]):modes.append(-1)
            else:break
        if len(modes)!=3:continue
        if not all(contains(qs,(i,)) for i in range(1,9)):continue
        found=(bd,[flags[v][opts[v].index(choice[v])] for v in range(8)],qs,ims,modes)
        break
    if found:break
assert found
bd,chosen,qs,opp,modes=found
print('boundary',boundary)
print('cut boundary',bd)
print('flags',chosen,'modes',modes)
print('q=',qs)
print('opposite=',opp)

# Explicit inverse substitution: raw (z,a,d,f,p,b,c,e) in q=(Z,A,D,F,P,B,C,E).
raw=[(2,3,4,-1,-4,-3,-2),(6,2,-6),(2,7,3,-7,-2),
     (2,7,3,-4,-3,-7,-2),(2,3,4,1,5,-1,-4,-3,-2),
     (6,),(2,7,-2),(2,7,3,-8,-3,-7,-2)]
ident=[(i,) for i in range(1,9)]
assert [subst(w,raw) for w in qs]==ident
assert [subst(w,qs) for w in raw]==ident

# Inverse geometric positive multitwists in the q basis.
T=[subst(opp[i],raw) if i<4 else (i+1,) for i in range(8)]
S=[(i+1,) if i<4 else subst(opp[i],raw) for i in range(8)]
assert S==[(1,),(2,),(3,),(4,),(1,5),
 (2,3,4,1,-4,-3,-2,6,-2),(3,4,1,-4,-3,7,-3),(3,8,-4)]
assert T==[(-4,-3,-7,-2,-6,2,3,4,1,-5),(6,2),(7,3,-8),(8,4),
 (5,),(6,),(7,),(8,)]
Si=[(1,),(2,),(3,),(4,),(-1,5),
 (2,3,4,-1,-4,-3,-2,6,2),(3,4,-1,-4,-3,7,3),(-3,8,4)]
Ti=[(-4,-3,7,-2,6,2,3,4,1,5),(-6,2),(-7,3,8),(-8,4),
 (5,),(6,),(7,),(8,)]
for a,b in ((S,Si),(Si,S),(T,Ti),(Ti,T)):
    assert [subst(w,a) for w in b]==ident

delta=subst(word(boundary),raw)
assert subst(delta,S)==delta and subst(delta,T)==delta
# Leaf identities and the long-arm / triangular carrier word identities.
assert S[4]==(1,5)                 # Z=S(P)P^-1
assert T[1]==(6,2)                 # B=T(A)A^-1
assert T[3]==(8,4)                 # E=T(F)F^-1
assert S[7]==(3,8,-4)              # D=S(E)F E^-1
assert T[2]==(7,3,-8)              # C=T(D)E D^-1
# S(C)D C^-1 = D F Z F^-1 D^-1.
assert mul(S[6],(3,),(-7,))==(3,4,1,-4,-3)
# A^-1 S(B) A B^-1 A = D F Z F^-1 D^-1.
assert mul((-2,),S[5],(2,),(-6,),(2,))==(3,4,1,-4,-3)

# Mutations: wrong leaf sign and dropped long-arm whisker fail exact checks.
assert S[4] != (-1,5)
bad=list(S); bad[6]=(4,1,-4,7,-3)
assert subst(delta,bad)!=delta
assert [subst(w,S) for w in S]!=ident
print('PASS: one face; mutual basis inverses; S,T inverse automorphisms')
print('PASS: boundary fixed; three leaves; long arm and triangular arrow')
print('PASS: wrong sign, dropped whisker, and wrong inverse rejected')
print('boundary in q basis:',delta)
