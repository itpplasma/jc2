"""Explicit planar weighted-dessin family, not a Keller source construction."""
from __future__ import annotations
from collections import Counter
from fractions import Fraction
from math import gcd
from check_retention_atoms import compose, inverse, retention_atoms, centralizer

FACES = ((0,6,7), (0,7,3,8,4,1), (6,2,5,3,7),
         (0,1,2,6), (1,4,5,2), (3,5,4,8,9,8))
TREE = ((0,1),(0,6),(1,2),(1,4),(3,5),(3,7),(3,8),(4,8),(8,9))
LEAF_FACE = {0:3,1:3,2:3,3:1,4:4,5:4,6:0,7:0,8:1,
             9:5,10:0,11:2,12:3,13:4,14:0}


def edge(u,v):
    return tuple(sorted((u,v)))


def seed():
    # White vertices 0..14; black vertices 1000..1034.
    edges = sorted({edge(f[i],f[(i+1)%len(f)]) for f in FACES for i in range(len(f))})
    chords = [e for e in edges if e not in TREE]
    assert len(edges)==14 and len(chords)==5
    subdivision = {e:10+j for j,e in enumerate(chords)}
    white_faces=[]
    for face in FACES:
        row=[]
        for i,u in enumerate(face):
            v=face[(i+1)%len(face)]; row.append(u)
            if edge(u,v) in subdivision:
                row.append(subdivision[edge(u,v)])
        white_faces.append(row)
    parent={9:None}; queue=[9]
    for u in queue:
        for a,b in TREE:
            v=b if a==u else a if b==u else None
            if v is not None and v not in parent:
                parent[v]=u; queue.append(v)
    assert len(parent)==10
    arcs=[]
    for u,v in edges:
        if (u,v) in subdivision:
            w=subdivision[(u,v)]; arcs.extend(((u,w),(v,w)))
        else:
            arcs.append((u,v) if parent[v]==u else (v,u))
    arcs=sorted(arcs)
    blacks={edge(u,v):1000+j for j,(u,v) in enumerate(arcs)}
    weights={}
    for u,v in arcs:
        b=blacks[edge(u,v)]
        weights[edge(u,b)]=1; weights[edge(v,b)]=2
    faces=[]
    for face in white_faces:
        row=[]
        for i,u in enumerate(face):
            row.extend((u,blacks[edge(u,face[(i+1)%len(face)])]))
        faces.append(row)
    next_black=1000+len(arcs)
    for w in range(15):
        for _ in range(2 if w==9 else 1):
            b=next_black;next_black+=1;weights[edge(w,b)]=3
            face=faces[LEAF_FACE[w]]; at=face.index(w)
            face[at:at+1]=[w,b,w]
    assert next_black==1035
    turns={}
    for face in faces:
        for i,v in enumerate(face):
            prev,nxt=face[i-1],face[(i+1)%len(face)]
            if (v,prev) in turns: assert turns[v,prev]==nxt
            turns[v,prev]=nxt
    rotations={}
    for v in {t for e in weights for t in e}:
        neighbors={e[1] if e[0]==v else e[0] for e in weights if v in e}
        start=min(neighbors);row=[start];nxt=turns[v,start]
        while nxt!=start:
            assert nxt not in row
            row.append(nxt);nxt=turns[v,nxt]
        assert set(row)==neighbors
        rotations[v]=row
    bridge=(blacks[edge(8,9)],9)
    assert weights[edge(*bridge)]==1
    return weights, rotations, bridge


def graft(weights,rotations,bridge,index):
    B,W=bridge
    if weights.pop(edge(B,W))!=1:
        raise ValueError("graft requires its specified weight-one bridge")
    w1,w2,w3=2000+3*index,2001+3*index,2002+3*index
    b0,b1,b2,b3,b4,b5,b6=range(-7*(index+1),-7*index)
    data=((B,w1,1),(b0,w1,2),(b0,W,1),(b1,w1,1),(b1,w2,2),
          (b2,w2,2),(b2,w3,1),(b3,w1,3),(b4,w2,3),(b5,w3,3),(b6,w3,3))
    for b,w,n in data:
        assert edge(b,w) not in weights
        weights[edge(b,w)]=n
    rotations[B][rotations[B].index(W)]=w1
    rotations[W][rotations[W].index(B)]=b0
    rotations.update({w1:[B,b0,b1,b3],w2:[b1,b2,b4],w3:[b2,b5,b6],
                      b0:[w1,W],b1:[w1,w2],b2:[w2,w3],b3:[w1],
                      b4:[w2],b5:[w3],b6:[w3]})
    return b0,W


def permutations_for(k):
    if type(k) is not int or k<0:
        raise ValueError("k must be a nonnegative integer")
    weights,rotations,bridge=seed()
    black=set(range(1000,1035))
    for i in range(k):
        bridge=graft(weights,rotations,bridge,i)
        black.update(range(-7*(i+1),-7*i))
    labels={}; n=0
    for e,w in sorted(weights.items()):
        labels[e]=tuple(range(n,n+w));n+=w
    x=list(range(n));y=list(range(n))
    for v,row in rotations.items():
        order=[]
        for neighbor in row:
            copies=labels[edge(v,neighbor)]
            order.extend(copies if v in black else reversed(copies))
        assert len(order)==(3 if v in black else 7)
        perm=x if v in black else y
        for a,b in zip(order,order[1:]+order[:1]):perm[a]=b
    return tuple(x),tuple(y)


def cycles(p):
    unseen=[True]*len(p);out=[]
    for a in range(len(p)):
        if not unseen[a]:
            continue
        row=[];b=a
        while unseen[b]:
            unseen[b]=False;row.append(b);b=p[b]
        if b!=a:
            raise ValueError("invalid cycle closure")
        out.append(tuple(row))
    return out


def report(k,check_atoms=True):
    x,y=permutations_for(k);m=inverse(compose(x,y));mu=len(x)
    cx,cy,cm=cycles(x),cycles(y),cycles(m)
    assert Counter(map(len,cx))=={3:35+7*k}
    assert Counter(map(len,cy))=={7:15+3*k}
    expected=Counter({1:51+11*k,9:5}); expected[9+10*k]+=1
    assert Counter(map(len,cm))==expected, (k,Counter(map(len,cm)),expected)
    seen={0};queue=[0]
    for i in queue:
        for p in (x,y):
            if p[i] not in seen: seen.add(p[i]);queue.append(p[i])
    assert len(seen)==mu
    assert len(cx)+len(cy)+len(cm)-mu==2
    missing=54+10*k;retained=51+11*k
    assert mu==105+21*k and mu==missing+retained
    assert Fraction(mu,21)-(6+k)==-1
    assert 9==10*1-1 and 9+10*k==10*(1+k)-1
    result={'k':k,'mu':mu,'missing':missing,'retained':retained,
            'meridian_cycles':dict(sorted(Counter(map(len,cm)).items())),
            'base_genus':0,'genuine_existing_cones':0,'signed_filling':-1,
            'half_degree_passes':2*missing<=mu,'two_branch_capacity':mu-2*missing}
    R={i for i in range(mu) if m[i]==i}
    if check_atoms:
        atoms,rounds=retention_atoms((x,y),(R,))
        result['atom_size']=len(atoms[0]);result['refinement_rounds']=rounds
    return result


if __name__=='__main__':
    for k in range(8):
        print(report(k))
