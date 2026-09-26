# Independent invariants via Fox calculus on the mu-sheeted cover of the presentation complex.
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import invariant_factors
from itertools import combinations
def canon(tab,base):
    lab={base:0}; order=[base]; k=0
    while k<len(order):
        i=order[k]; k+=1
        for col in range(6):
            j=tab[i][col]
            if j not in lab: lab[j]=len(order); order.append(j)
    return tuple(tuple(lab[tab[i][col]] for col in range(6)) for i in order)
cls={}
for line in open(__import__("sys").argv[1] if len(__import__("sys").argv)>1 else "subs8.txt"):
    v=list(map(int,line.split())); n=v[0]
    if n<2: continue
    tab=[v[1+6*i:7+6*i] for i in range(n)]
    key=min(canon(tab,b) for b in range(n)); cls.setdefault(key,tab)
code={'a':0,'A':1,'b':2,'B':3,'c':4,'C':5}
RELS=["cbcbcBCBCB","CBAbcbCBabcB","CBabcBabCBAb"]
def H1(tab,extra_loops):
    n=len(tab); E=[(g,i) for g in range(3) for i in range(n)]; eid={e:k for k,e in enumerate(E)}
    # spanning tree by BFS
    seen={0}; tree=set(); q=[0]
    while q:
        i=q.pop(0)
        for g in range(3):
            j=tab[i][2*g]
            if j not in seen: seen.add(j); tree.add(eid[(g,i)]); q.append(j)
            j2=tab[i][2*g+1]
            if j2 not in seen: seen.add(j2); tree.add(eid[(g,j2)]); q.append(j2)
    assert len(seen)==n and len(tree)==n-1
    rows=[]
    for r in RELS:
        for s in range(n):
            vec=[0]*len(E); c=s
            for ch in r:
                x=code[ch]; g=x//2
                if x%2==0: vec[eid[(g,c)]]+=1; c=tab[c][x]
                else: c=tab[c][x]; vec[eid[(g,c)]]-=1
            assert c==s
            rows.append(vec)
    for i in extra_loops:
        vec=[0]*len(E); vec[eid[(0,i)]]=1; rows.append(vec)
    keep=[k for k in range(len(E)) if k not in tree]
    M=Matrix([[r[k] for k in keep] for r in rows])
    f=[abs(x) for x in invariant_factors(M,domain=ZZ)]
    rank=len([x for x in f if x!=0]); free=len(keep)-rank
    tors=[x for x in f if x not in (0,1)]
    return free,tors
def compose(p,q): return tuple(q[p[i]] for i in range(len(p)))
for key,tab in sorted(cls.items(),key=lambda kv:len(kv[0])):
    n=len(tab); a=tuple(tab[i][0] for i in range(n)); b=tuple(tab[i][2] for i in range(n)); c=tuple(tab[i][4] for i in range(n))
    fix=[i for i in range(n) if a[i]==i]
    # finite image P by closure; centralizer of a
    P={a,b,c}; fr=[a,b,c]
    while fr:
        nf=[]
        for x in fr:
            for y in (a,b,c):
                z=compose(x,y)
                if z not in P: P.add(z); nf.append(z)
        fr=nf
    Cen=[x for x in P if compose(x,a)==compose(a,x)]
    orb=[]; left=set(fix)
    while left:
        s=left.pop(); o={s}; st=[s]
        while st:
            u=st.pop()
            for x in Cen:
                if x[u] not in o: o.add(x[u]); st.append(x[u])
        orb.append(sorted(o)); left-=o
    cyc=sorted([len(set(sum(([a]*0),[]))) for _ in []])
    free,tors=H1(tab,[])
    t1=H1(tab,fix) if fix else None
    subs_t1={R:H1(tab,list(R)) for k in range(1,len(fix)+1) for R in combinations(fix,k)} if fix else {}
    print(f"mu={n} |P|={len(P)} Fix={len(fix)} C_P-orbits on Fix={[len(o) for o in orb]} b1={free} tors={tors} "
          f"T1ab(R=Fix)={t1} anyR_T1ab_trivial={any(v==(0,[]) for v in subs_t1.values())}")
