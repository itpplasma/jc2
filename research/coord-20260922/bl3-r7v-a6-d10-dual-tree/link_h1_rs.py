# Independent cross-check of link_h1.g (no GAP): Reidemeister-Schreier on the coset graph of a
# transitive 3-cycle rep of T(2,n) = <a,b | (ab..a, n letters) = (ba..b, n letters)> into S_4,
# abelianised, plus branched-cover relations (a^l traced from every coset, l = a-cycle length);
# H_1 via Smith normal form (sympy). Every transitive rep is processed. Exact.
from itertools import permutations
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy import ZZ
P=list(permutations(range(4)))
def order3(p): return sorted(len(c) for c in cycles(p))==[1,3]
def cycles(p):
    seen=set(); out=[]
    for i in range(4):
        if i in seen: continue
        c=[]; j=i
        while j not in seen: seen.add(j); c.append(j); j=p[j]
        out.append(c)
    return out
def act(i,word,pa,pb):          # right action, word = list of ('a'|'b', +-1)
    for g,e in word:
        p = pa if g=='a' else pb
        if e==1: i=p[i]
        else: i=p.index(i)
    return i
def rel_word(n):
    w1=[('a' if k%2==0 else 'b',1) for k in range(n)]
    w2=[('b' if k%2==0 else 'a',1) for k in range(n)]
    return w1+[(g,-1) for g,_ in reversed(w2)]
def h1(n,pa,pb):
    # spanning tree by BFS from coset 0
    tree=set(); seen={0}; fr=[0]
    while fr:
        nf=[]
        for i in fr:
            for g,p in (('a',pa),('b',pb)):
                j=p[i]
                if j not in seen: seen.add(j); tree.add((i,g)); nf.append(j)
                k=p.index(i)
                if k not in seen: seen.add(k); tree.add((k,g)); nf.append(k)
        fr=nf
    if len(seen)<4: return None
    gens=[(i,g) for i in range(4) for g in 'ab' if (i,g) not in tree]
    idx={s:k for k,s in enumerate(gens)}
    def trace(i,word):
        v=[0]*len(gens)
        for g,e in word:
            p = pa if g=='a' else pb
            if e==1:
                if (i,g) in idx: v[idx[(i,g)]]+=1
                i=p[i]
            else:
                j=p.index(i)
                if (j,g) in idx: v[idx[(j,g)]]-=1
                i=j
        return v,i
    rows=[]
    R=rel_word(n)
    for i in range(4):
        v,j=trace(i,R); assert j==i; rows.append(v)
        l=next(len(c) for c in cycles(pa) if i in c)
        v,j=trace(i,[('a',1)]*l); assert j==i; rows.append(v)
    S=smith_normal_form(Matrix(rows),domain=ZZ)
    d=[abs(S[k,k]) for k in range(min(S.shape))]
    free=len(gens)-sum(1 for x in d if x!=0)
    return tuple(sorted(x for x in d if x not in (0,1))), free
for n in (3,9,15,21,27,33,39,5,7):
    res=set()
    for pa in P:
        for pb in P:
            if not(order3(pa) and order3(pb)): continue
            R=rel_word(n)
            if any(act(i,R,pa,pb)!=i for i in range(4)): continue
            r=h1(n,pa,pb)
            if r is not None: res.add(r)
    print("n=%d: H_1 torsion, free rank over all transitive reps:"%n, sorted(res))
