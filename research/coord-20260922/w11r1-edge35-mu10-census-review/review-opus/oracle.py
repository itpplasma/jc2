# Independent reviewer oracle: numpy, no orbit reduction, class built by BFS conjugation,
# g2 prefiltered by relators supported on {g1,g2}, g3 vectorized over the whole class.
import sys, numpy as np, time
def conj_class(g):
    n=len(g); gens=[np.array([1,0]+list(range(2,n))), np.array(list(range(1,n))+[0])]
    start=tuple(g); seen={start}; fr=[start]
    while fr:
        x=np.array(fr.pop())
        for s in gens:
            si=np.argsort(s); y=tuple(s[x[si]])   # s x s^-1 as maps i -> s(x(s^-1 i))
            if y not in seen: seen.add(y); fr.append(y)
    return np.array(sorted(seen))
def cyc(n, parts):
    p=list(range(n)); i=0
    for L in parts:
        for k in range(L): p[i+k]=i+(k+1)%L
        i+=L
    return np.array(p)
# convention: word evaluated as a right action: point x -> x^w, apply letters left to right
def act(word, G):   # G: dict gen -> array (m,n) of permutations; returns (m,n) image of each point
    m,n=next(iter(G.values())).shape; cur=np.tile(np.arange(n),(m,1))
    for gi,e in word:
        P=G[gi] if e>0 else G[-gi]
        for _ in range(abs(e)): cur=np.take_along_axis(P,cur,axis=1)
    return cur
def parse(r): return [(r[i],r[i+1]) for i in range(0,len(r),2)]
def run(rels, n, parts, label):
    t=time.time(); g1=cyc(n,parts); C=conj_class(g1); m=len(C); Cinv=np.argsort(C,axis=1)
    idm=np.arange(n)
    supp=[set(abs(a) for a,_ in w) for w in rels]
    r12=[w for w,s in zip(rels,supp) if 3 not in s]; r3=[w for w,s in zip(rels,supp) if 3 in s]
    G={1:np.tile(g1,(m,1)),-1:np.tile(np.argsort(g1),(m,1)),2:C,-2:Cinv}
    ok2=np.ones(m,bool)
    for w in r12: ok2&=(act(w,G)==idm).all(1)
    g2s=np.nonzero(ok2)[0]; count=0; sols=[]
    for j in g2s:
        H={1:G[1],-1:G[-1],2:np.tile(C[j],(m,1)),-2:np.tile(Cinv[j],(m,1)),3:C,-3:Cinv}
        ok=np.ones(m,bool)
        for w in r3: ok&=(act(w,H)==idm).all(1)
        for k in np.nonzero(ok)[0]:
            # transitivity by union-find
            par=list(range(n))
            def f(a):
                while par[a]!=a: a=par[a]
                return a
            for P in (g1,C[j],C[k]):
                for a in range(n): par[f(a)]=f(P[a])
            if len({f(a) for a in range(n)})==1: count+=1; sols.append((j,k))
    print(f"{label}: n={n} type={parts} |class|={m} g2 passing {{g1,g2}}-relators={len(g2s)} transitive raw sols (g1 fixed)={count} time={time.time()-t:.1f}s")
    return C,sols
if __name__=="__main__":
    import ast
    rels=[parse(ast.literal_eval(l)) for l in open(sys.argv[1]) if l.strip().startswith('[')]
    n=int(sys.argv[2]); parts=[int(x) for x in sys.argv[3].split(',')]
    C,sols=run(rels,n,parts,sys.argv[1])
    if len(sys.argv)>4 and sols:  # image order of first few solutions
        from itertools import product
        for (j,k) in sols[:3]:
            gens=[tuple(cyc(n,parts)),tuple(C[j]),tuple(C[k])]; grp={tuple(range(n))}; fr=list(grp)
            while fr:
                x=fr.pop()
                for g in gens:
                    y=tuple(g[i] for i in x)
                    if y not in grp: grp.add(y); fr.append(y)
            print("  image order", len(grp))
