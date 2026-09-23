# Minimal toric chains from L_inf=(-1,-1) to D0_m=(-m,m+1) (then E_m = free point on D0_m) and the Lemma C
# chain (-1,-1)->(0,-1)->(1,-1)->(2,-1)->(3,-1)=E (a1=a2=0). Rays (v(x),v(y)); a=p+q; self-intersection from
# u_prev+u_next=-(D^2)u (toric), before blowing up E/M. Checks adjacency det=+-1 (regular fan).
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def chain(rays,nxt):
    out=[]
    for i,r in enumerate(rays):
        prev=rays[i-1] if i>0 else None
        if prev is None: out.append((r,r[0]+r[1],'-')); continue
        n=rays[i+1] if i+1<len(rays) else nxt
        s=(prev[0]+n[0],prev[1]+n[1]); k=s[0]//r[0] if r[0] else s[1]//r[1]
        assert (k*r[0],k*r[1])==s; out.append((r,r[0]+r[1],-k))
    assert all(abs(det(rays[i],rays[i+1]))==1 for i in range(len(rays)-1))
    return out
for m in range(1,7):
    rays=[(-1,-1),(-1,0),(-1,1),(-m,m+1)]
    print('E_%d chain (ray,a,selfint):'%m, chain(rays,(-(m-1),m) if m>1 else (0,1)), '+ E free on D0: a=2')
print('Lemma C (a1=a2=0) chain:', chain([(-1,-1),(0,-1),(1,-1),(2,-1),(3,-1)],(1,0)))
