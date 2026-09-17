#!/usr/bin/env python3
"""R25 raw first-native-boundary and terminal-origin controls.

Exact scope only: (u,v;r,s)=(2,3;2,3), delta=4, terminal order n=6.
Not an unrestricted JC2 proof.
"""
from __future__ import annotations
import hashlib, json
from pathlib import Path
import sympy as S

W,A,B,beta,b,c=S.symbols("W A B beta b c")
checks=[]
def ck(name,q): checks.append({"name":name,"pass":bool(q)})
def vec(p,d=4):
    p=S.Poly(S.expand(p),W)
    return S.Matrix([p.nth(i) for i in range(d+1)])
def same_span(a,basis,d=4):
    M=S.Matrix.hstack(*[vec(p,d) for p in a])
    N=S.Matrix.hstack(*[vec(p,d) for p in basis])
    return M.rank()==N.rank()==S.Matrix.hstack(M,N).rank()
def coeff(i,k,power,a,c3):
    q=i-2*k; e=i-k; d=power-q
    if d<0: return S.S.Zero
    out=S.S.Zero
    for n2 in range(d//2+1):
        for n3 in range(d//3+1):
            rem=d-2*n2-3*n3
            if rem<0 or rem%4: continue
            n4=rem//4; m=n2+n3+n4
            out += (S.binomial(e,m)*S.factorial(m)/
                    (S.factorial(n2)*S.factorial(n3)*S.factorial(n4))*
                    a**n2*c3**n3*W**n4)
    return S.expand(out)
def fresh(imax,kmax,a,c3,n=6):
    mons=[(i,k) for i in range(imax+1) for k in range(kmax+1)]
    rows=[]
    for pwr in range(min(i-2*k for i,k in mons),n):
        ps=[S.Poly(coeff(i,k,pwr,a,c3),W) for i,k in mons]
        dm=max((p.degree() if not p.is_zero else -1) for p in ps)
        rows += [[p.nth(j) for p in ps] for j in range(dm+1)]
    ns=S.Matrix(rows).nullspace()
    imgs=[S.expand(sum(v[j]*coeff(*mons[j],n,a,c3)
                       for j in range(len(mons)))) for v in ns]
    imgs=[p for p in imgs if p!=0]
    dm=max(S.Poly(p,W).degree() for p in imgs)
    I=S.Matrix([[S.Poly(p,W).nth(j) for p in imgs] for j in range(dm+1)])
    return [S.expand(sum(q[j]*W**j for j in range(q.rows)))
            for q in I.columnspace()]
def T_rank(VP,VQ,shift=0):
    Ap=2*(W-shift); Bp=3*beta*(W-shift)**2+b
    imgs=[S.expand(u*Bp) for u in VP]+[S.expand(-Ap*v) for v in VQ]
    M=S.Matrix.hstack(*[vec(p,4) for p in imgs])
    return M.rank(),M

P0=fresh(4,6,0,0); Q0=fresh(6,9,0,0)
ck("raw_constant_P",same_span(P0,[W,W**2]))
ck("raw_constant_Q",same_span(Q0,[1,W,W**2,W**3]))
r0,M0=T_rank([W,W**2],[1,W,W**2,W**3],0)
ck("centered_rank4",r0==4)
astar=S.symbols("astar", nonzero=True)
F6=3*astar*S.diff(S.Rational(3,2)*beta*astar*W,W)
ck("centered_F6",S.factor(F6-S.Rational(9,2)*beta*astar**2)==0)
rc,Mc=T_rank([W,W**2],[1,W,W**2,W**3],c)
ck("shifted_rank5_generic",rc==5)
minor=S.factor(Mc[:,[1,2,3,4,5]].det())
ck("shifted_minor",S.factor(minor-16*b*c**2)==0)

PA=fresh(4,6,A,0); QA=fresh(6,9,A,0)
ePA=[W-2*A**2,(W-2*A**2)*(W+A**2)]
eQA=ePA+[1,(W-A**2)**3]
ck("t2_P",same_span(PA,ePA)); ck("t2_Q",same_span(QA,eQA))
rA,MA=T_rank(ePA,eQA,0)
ck("t2_rank5",rA==5)
ck("t2_minor",S.factor(MA[:,[0,2,3,4,5]].det()+32*A**2*b)==0)
PB=fresh(4,6,0,B); QB=fresh(6,9,0,B)
ck("t3_P",same_span(PB,[1,W**2]))
ck("t3_Q",same_span(QB,[1,W,W**2,W**3]))
ck("t3_rank5",T_rank([1,W**2],[1,W,W**2,W**3],0)[0]==5)
PAB=fresh(4,6,A,B); QAB=fresh(6,9,A,B)
q2=W**2-4*A**2*W+4*A**4+3*A*B**2
ck("generic_P",same_span(PAB,[1,q2]))
ck("generic_Q",same_span(QAB,[1,W,W**2,W**3]))
ck("generic_rank5",T_rank([1,q2],[1,W,W**2,W**3],0)[0]==5)

x,y,t=S.symbols("x y t")
def direct(f,prefix):
    z=prefix+t**4*W
    return S.series(f.subs({x:t*z,y:t**-2/z},simultaneous=True),
                    t,0,7).removeO().expand()
w0=[(x**2*(x**2*y-1),W,4,6),
    (y*(x**2*y-1)**2,W**2,4,6),
    (x**6,1,6,9),
    (y**3*(x**2*y-1)**3,W**3,6,9)]
for j,(f,target,ix,iy) in enumerate(w0):
    po=S.Poly(S.expand(f),x,y)
    ck(f"w{j}_rect",all(i<=ix and k<=iy for (i,k),cc in po.terms() if cc))
    s=direct(f,1)
    ck(f"w{j}_lower",all(s.coeff(t,n)==0 for n in range(-20,6)))
    ck(f"w{j}_t6",S.expand(s.coeff(t,6)-target)==0)

bad=[q for q in checks if not q["pass"]]
rep={"status":"FAIL" if bad else "PASS","checks":len(checks),
     "passed":len(checks)-len(bad),"failed":bad,
     "scope":"raw delta=4 first-native boundary plus terminal-origin control"}
rep["checker_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
print(f"{rep['status']}: {rep['passed']}/{rep['checks']} exact checks")
Path(__file__).with_name("first-native-cokernel-verification.json").write_text(
    json.dumps(rep,indent=2)+"\n")
raise SystemExit(bool(bad))
