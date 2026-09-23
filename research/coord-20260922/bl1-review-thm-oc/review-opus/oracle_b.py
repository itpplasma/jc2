"""Fresh-reviewer oracle B (pure Python, GF(p) and Z), different code path from check_o.py / check_oc.py.
(B1) OC(c) constant-term obstruction by exhaustive monomial pairs of v_N-weights (-6,-9) under four exponent regimes
     (plane: i,j>=0; u-Laurent; f-Laurent; torus). Torus control: P=f^-11 u^-2, Q=f^12 u^3 (J const, F_* v_N = 3 v_c).
(B2) (O) by the sqrt route of bb7 s.1: Q from ONE global linear solve (not level integration), then the Step-1 loop
     with s=sqrt(P) as a truncated series, checking each in(R) is a pure u-power, v(R)=23, in R=-(k/2alpha) f/u; then
     P*Nm = P(Q-g0-g2P)^2-(g_-1+g1P+g3P^2)^2 as an EXACT polynomial: v(P*Nm) must be -72, i.e. v(Nm)=-34.
     Limits: GF(1000003); P = alpha u^2 + 6 random terms of weight in (-34,30] (so the Q support fits the box); 5 seeds + graded."""
import random, math
wt=lambda m:4*m[0]-19*m[1]
# (B1)
def const_possible(ireg,jreg):
    box=[(i,j) for i in range(-80,81) for j in range(-25,26) if ireg(i) and jreg(j)]
    A=[m for m in box if wt(m)==-6]; B=[m for m in box if wt(m)==-9]
    return [(a,b,a[0]*b[1]-a[1]*b[0]) for a in A for b in B if a[0]+b[0]==1 and a[1]+b[1]==1 and a[0]*b[1]-a[1]*b[0]]
nn=lambda x:x>=0; al=lambda x:True
for name,ir,jr in (("plane",nn,nn),("u-Laurent",nn,al),("f-Laurent",al,nn),("torus",al,al)):
    r=const_possible(ir,jr); print(f"(B1) {name:9s}: constant J from weight(-6,-9) pair possible: {bool(r)}",r[:2])
P0,Q0=(-11,-2),(12,3); det=P0[0]*Q0[1]-P0[1]*Q0[0]
print("(B1) torus control J(f^-11u^-2,f^12u^3) = const",det,"; v_N(P),v_N(Q) =",wt(P0),wt(Q0),
      "; v_N(P^a Q^b)/v_c(P^a Q^b) = 3 for all (a,b):",all(wt((a*P0[0]+b*Q0[0],a*P0[1]+b*Q0[1]))==3*(-2*a-3*b) for a in range(-3,4) for b in range(-3,4)))
# (B2)
p=1000003
def add(A,B,s=1):
    C=dict(A)
    for m,c in B.items(): C[m]=(C.get(m,0)+s*c)%p
    return {m:c for m,c in C.items() if c}
def mul(A,B,W=None):
    C={}
    for m,a in A.items():
        for n,b in B.items():
            k=(m[0]+n[0],m[1]+n[1])
            if W is None or wt(k)<=W: C[k]=(C.get(k,0)+a*b)%p
    return {m:c for m,c in C.items() if c}
sc=lambda A,s:{m:c*s%p for m,c in A.items() if c*s%p}
def jac(A,B):
    C={}
    for (a,b),x in A.items():
        for (c,d),y in B.items():
            v=(a*d-b*c)*x*y%p
            if v: k=(a+c-1,b+d-1); C[k]=(C.get(k,0)+v)%p
    return {m:c for m,c in C.items() if c}
v=lambda A:min(wt(m) for m in A)
init=lambda A:{m:c for m,c in A.items() if wt(m)==v(A)}
def series(delta,coef,W):   # sum_n coef(n) delta^n truncated at weight W (delta has weights >=1)
    S={(0,0):coef(0)%p}; D={(0,0):1}
    for n in range(1,W+60):
        D=mul(D,delta,W)
        if not D: break
        S=add(S,sc(D,coef(n)))
    return S
def binom_half(e):          # coefficients of (1+x)^e, e in 1/2 Z, mod p
    def cf(n):
        num,den=1,1
        for r in range(n): num=num*((e[0]-r*e[1]))%p; den=den*(e[1]*(r+1))%p
        return num*pow(den,p-2,p)%p
    return cf
def run(seed,graded=False):
    R_=random.Random(seed); W=80
    alpha=pow(R_.randint(2,999),2,p); ra=int(math.isqrt(alpha)) if int(math.isqrt(alpha))**2==alpha else None
    k=R_.randint(1,p-1); beta=R_.randint(1,p-1)
    P={(0,2):alpha}
    if not graded:
        cand=[(i,j) for i in range(0,7) for j in range(-2,4) if -34<wt((i,j))<=30]   # >=4 above in P keeps the Q support (<=20 levels) inside the box
        for m in R_.sample(cand,6): P[m]=R_.randint(1,p-1)
    Qbox=[(i,j) for i in range(0,300) for j in range(-2,40) if -57<wt((i,j))<=23]
    base=jac(P,{(0,3):beta}); cols=[jac(P,{m:1}) for m in Qbox]
    rows=sorted({m for c in cols+[base] for m in c if wt(m)<=0}|{(0,0)})
    rix={m:r for r,m in enumerate(rows)}; n=len(Qbox)
    M=[[0]*(n+1) for _ in rows]
    for c,col in enumerate(cols):
        for m,x in col.items():
            if m in rix: M[rix[m]][c]=x
    for m in rows: M[rix[m]][n]=((k if m==(0,0) else 0)-base.get(m,0))%p
    piv=[];r=0                                   # reduced row echelon mod p
    for c in range(n):
        pr=next((i for i in range(r,len(M)) if M[i][c]),None)
        if pr is None: continue
        M[r],M[pr]=M[pr],M[r]; iv=pow(M[r][c],p-2,p); M[r]=[x*iv%p for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]: f_=M[i][c]; M[i]=[(x-f_*y)%p for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
    if any(M[i][n] for i in range(r,len(M))): return f"seed {seed}: INCONSISTENT box (rows {len(M)}, cols {n})", False
    x=[R_.randint(0,p-1) if c not in piv else 0 for c in range(n)]
    for i,c in enumerate(piv): x[c]=(M[i][n]-sum(M[i][cc]*x[cc] for cc in range(n) if cc!=c and cc not in piv))%p
    Q=add({(0,3):beta},{Qbox[c]:x[c] for c in range(n) if x[c]})
    JQ=jac(P,Q); bad=[m for m in JQ if wt(m)<=0 and not (m==(0,0) and JQ[m]==k)]
    assert not bad and JQ.get((0,0))==k, "J check failed"
    # s = sqrt(P) = sqrt(alpha) u (1+delta)^(1/2); s^-1 likewise
    sa=next(y for y in range(1,p) if y*y%p==alpha) if ra is None else ra
    delta=sc({(i,j-2):c for (i,j),c in P.items() if (i,j)!=(0,2)},pow(alpha,p-2,p))
    s1=mul({(0,1):sa},series(delta,binom_half((1,2)),W),W)
    sm1=mul({(0,-1):pow(sa,p-2,p)},series(delta,binom_half((-1,2)),W),W)
    spow={-1:sm1,0:{(0,0):1},1:s1}; spow[2]=P; spow[3]=mul(P,s1,W)
    Rr=dict(Q); g={}; pure=True
    while v(Rr)<23:
        I=init(Rr)
        if len(I)!=1 or list(I)[0][0]!=0: pure=False; break
        (m,cf),=I.items(); j=m[1]; lead=list(init(spow[j]).values())[0]
        g[j]=cf*pow(lead,p-2,p)%p; Rr=add(Rr,sc(spow[j],g[j]),-1)
        Rr={mm:c for mm,c in Rr.items() if wt(mm)<=W-40}
    inR=init(Rr); expect={(1,-1):(-k*pow(2*alpha,p-2,p))%p}
    G=lambda j:{(0,0):g.get(j,0)} if g.get(j,0) else {}
    A1=add(add(Q,G(0),-1),sc(P,g.get(2,0)),-1)
    B1=add(add(G(-1),sc(P,g.get(1,0))),sc(mul(P,P),g.get(3,0)))
    PNm=add(mul(P,mul(A1,A1)),mul(B1,B1),-1)
    vals=(v(P),v(Q),v(PNm)-v(P))
    return (f"seed {seed}{' graded' if graded else ''}: #Qterms {len(Q)} pure-u in R steps {pure} steps {sorted(g)} v(R)={v(Rr)} "
            f"inR ok {inR==expect} g3!=0 {bool(g.get(3))} v(P),v(Q),v(Nm)={vals} gcd {math.gcd(*[abs(z) for z in vals])}"), \
           (pure and v(Rr)==23 and inR==expect and vals==(-38,-57,-34))
ok=True
for sd,gr in ((0,True),(1,False),(2,False),(3,False),(17,False),(99,False)):
    msg,good=run(sd,gr); print("(B2)",msg); ok&=good
print("ALL","PASS" if ok else "FAIL")
