import sys, itertools
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ng_models import *
E6 = closure_relators(3, [1,2]*4)      # T(3,4) = closure of (s1 s2)^4, meridian x1
A2 = closure_relators(2, [1,1,1])      # trefoil, meridian x1
def local_homs(rels, n, block, M, mu):
    """all homs x1->M, x2..xn -> Sym(block) (any elements), satisfying rels"""
    perms=[]
    for img in itertools.permutations(block):
        p=list(range(mu))
        for i,j in zip(block,img): p[i]=j
        perms.append(tuple(p))
    out=[]
    for xs in itertools.product(perms, repeat=n-1):
        gens=(M,)+xs
        if all(evalw(r,gens,mu)==ident(mu) for r in rels): out.append(gens)
    return out
def torus_homs_uv(block, M, mu, p=3, q=4):
    perms=[]
    for img in itertools.permutations(block):
        pp=list(range(mu))
        for i,j in zip(block,img): pp[i]=j
        perms.append(tuple(pp))
    cnt=0
    for U in perms:
        for V in perms:
            Up=ident(mu); Vq=ident(mu)
            for _ in range(p): Up=comp(Up,U)
            for _ in range(q): Vq=comp(Vq,V)
            if Up==Vq and comp(U,pinv(V))==M: cnt+=1
    return cnt
def check_model(name, mu, M, local_gens, rels, Ls, k=1):
    N=len(Ls); ok=True
    rl = all(evalw(r,local_gens,mu)==ident(mu) for r in rels)
    K = gen_group(list(local_gens), mu)
    w=len(supp(M)); d=mu-w
    sK=set().union(*[supp(g) for g in local_gens]); delta=len(sK)-w
    D=d-delta
    star=[]; comm=[]
    for L in Ls:
        Mp=comp(comp(L,M),pinv(L))
        star.append(len(supp(M)&supp(Mp))==0); comm.append(comp(M,Mp)==comp(Mp,M))
    orbs=orbits(list(local_gens)+list(Ls), mu)
    trans = len(orbs)==1
    Kab = all(comp(g,h)==comp(h,g) for g in local_gens for h in local_gens)
    img = gen_group(list(local_gens)+list(Ls), mu) if mu <= 5 else None
    # chi of the degree-mu etale locus by stratification (one unibranch point, N nodes, A^1 normalisation)
    n_cusp = mu-len(sK)
    n_node = [len(set(range(mu))-supp(M)-supp(comp(comp(L,M),pinv(L)))) for L in Ls]
    chi = mu*N + d*(1-2*N-k) + sum(n_node) + n_cusp
    idt4 = (w+delta == mu-1)
    print(f"{name}: mu={mu} N={N} localrels={rl} x1->M={local_gens[0]==M} |rho(K)|={len(K)} K_nonabelian={not Kab}"
          f" w={w} d={d} delta={delta} D={D} identity(4),u=0:{idt4} (*)={all(star)} [M,M']=1:{all(comm)}"
          f" transitive={trans} |image|={len(img) if img else 'not enumerated'} chi(X_rho)={chi} n_node={n_node} n_cusp={n_cusp}")
    return rl and all(star) and all(comm) and trans and D==1 and idt4 and chi==D
def fmt(p): # cycle notation 0-based
    seen=set(); cs=[]
    for i in range(len(p)):
        if i in seen or p[i]==i: continue
        c=[i]; j=p[i]
        while j!=i: c.append(j); j=p[j]
        seen|=set(c); cs.append('('+' '.join(map(str,c))+')')
    return ''.join(cs) or '()'
if __name__=='__main__':
    print("E6 relators (braid closure (s1s2)^4):", len(E6), [len(r) for r in E6])
    # --- N1 (0-based: sheets 1..4 -> 0..3)
    mu=4; M=cyc(mu,(2,3)); L=cyc(mu,(0,2),(1,3))
    homs=[h for h in local_homs(A2,2,[1,2,3],M,mu) if len(gen_group(list(h),mu))==6]
    print("N1 trefoil homs x1->M with image S_3 on {1,2,3}:", len(homs))
    h=homs[0]; print(" chosen: x1=",fmt(h[0])," x2=",fmt(h[1])," L=",fmt(L))
    r1=check_model("N1",mu,M,h,A2,[L])
    # --- F_s
    blk=[1,2,3,4]; mu=5; Mb=cyc(mu,(1,4))
    allh=local_homs(E6,3,blk,Mb,mu)
    s4=[h for h in allh if len(gen_group(list(h),mu))==24]
    print("E6 homs x1->(a a') into Sym(block):",len(allh)," with image S_4:",len(s4),
          " torus <u,v|u^3=v^4>, uv^-1->(a a') count:", torus_homs_uv(blk,Mb,mu))
    U=cyc(mu,(1,2,3)); V=cyc(mu,(1,2,3,4))
    print(" w6r1 block: U^3=V^4:", comp(comp(U,U),U)==comp(comp(V,V),comp(V,V)), " UV^-1 = (a a'):", comp(U,pinv(V))==Mb,
          " <U,V> = image of some E6 hom:", any(gen_group(list(h),mu)==gen_group([U,V],mu) for h in s4))
    phi=s4[0]
    print(" chosen block hom (a,b,b',a')=(1,2,3,4):", [fmt(g) for g in phi])
    res=[]
    for s in range(1,5):
        mu=4*s+1
        A=lambda j:4*j-3; B=lambda j:4*j-2; Bp=lambda j:4*j-1; Ap=lambda j:4*j
        def lift(g):
            p=list(range(mu))
            for j in range(1,s+1):
                off=4*(j-1)
                for t in range(1,5): p[off+t]=g[t]+off
            return tuple(p)
        gens=tuple(lift(g) for g in phi)
        M=cyc(mu,*[(A(j),Ap(j)) for j in range(1,s+1)])
        cycles=[]
        for j in range(1,s): cycles+= [(A(j),B(j+1)),(Ap(j),Bp(j+1))]
        cycles+=[(A(s),0),(Ap(s),Bp(1))]
        L=cyc(mu,*cycles)
        if s<=2: print(f" F_{s}: x1..x3=",[fmt(g) for g in gens]," M=",fmt(M)," L=",fmt(L))
        for N in (1,2,3):
            res.append(check_model(f"F_{s}",mu,M,gens,E6,[L]*N))
    print("ALL N1/F_s CHECKS PASS:", r1 and all(res))

    assert r1 and all(res), "NG control failed"
