#!/usr/bin/env python3
"""Independent reviewer oracle for bn2 C45 (pure Fraction arithmetic, own bracket, own elimination).
(A) Laurent auxiliary: F = c X^-2 + sum_k h_k X^(3k+1) Y^(k+1) (all eta=(-1,3) weight-2 Laurent
    monomials with Y-exp <= 12) solving [F,l]=l for l=Y^2 q(X^3 Y); report c, deg h, st(F), kernel dim.
(B) E1 shear residue with beta4 != 0 and lambda != 0 (truncated Laurent series in z, own code).
(C) Strip geometry: support of H lies in -6 <= i-3j <= 2; top-form u-exponents and 6Z^2 test."""
from fractions import Fraction as Fr
import random, sys
def pmul(a,b):
    r={}
    for (i,j),x in a.items():
        for (k,l),y in b.items():
            r[(i+k,j+l)]=r.get((i+k,j+l),0)+x*y
    return {k:v for k,v in r.items() if v!=0}
def br(a,b):  # [A,B]=A_X B_Y - A_Y B_X on Laurent monomial dicts
    r={}
    for (i,j),x in a.items():
        for (k,l),y in b.items():
            co=x*y*(i*l-j*k)
            if co: r[(i+k-1,j+l-1)]=r.get((i+k-1,j+l-1),0)+co
    return {k:v for k,v in r.items() if v!=0}
def upoly(roots_mult):  # univariate poly in t as list
    p=[Fr(1)]
    for r,m in roots_mult:
        for _ in range(m):
            p=[ (p[i-1] if i>0 else 0) - r*(p[i] if i<len(p) else 0) for i in range(len(p)+1)]
    return p
def face(q):  # Y^2 q(X^3 Y)
    return {(3*k,2+k):c for k,c in enumerate(q) if c!=0}
def solve(rows, ncols):  # rows: list of (coeffs list, rhs); returns (consistent, solution, kernel_dim)
    M=[list(r)+[b] for r,b in rows]; piv=[]; r=0
    for c in range(ncols):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; iv=1/M[r][c]; M[r]=[x*iv for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
    ok=all(any(x!=0 for x in row[:-1]) or row[-1]==0 for row in M)
    sol=[Fr(0)]*ncols
    for i,c in enumerate(piv): sol[c]=M[i][-1]
    return ok,sol,ncols-len(piv)
def aux(q,K=12):
    l=face(q); basis=[{(-2,0):Fr(1)}]+[{(3*k+1,k+1):Fr(1)} for k in range(K+1)]
    imgs=[br(b,l) for b in basis]; keys=sorted(set(l)|set().union(*imgs))
    rows=[([im.get(key,0) for im in imgs], l.get(key,0)) for key in keys]
    ok,sol,kd=solve(rows,len(basis))
    if not ok: return ok,None,None,kd
    c=sol[0]; h=sol[1:]; deg=max([k for k,x in enumerate(h) if x!=0],default=-1)
    return ok,c,deg,kd
print("(A) face q=(t-1)^16 (t-1/9)^6 [author's rational point]:")
ok,c,deg,kd=aux(upoly([(Fr(1),16),(Fr(1,9),6)])); print("    solvable",ok,"c",c,"deg h",deg,"st(F)",(3*deg+1,deg+1),"kernel",kd)
print("(A) face q=(t-1)^22 [bn1 oracle face]:")
ok,c,deg,kd=aux(upoly([(Fr(1),22)])); print("    solvable",ok,"c",c,"deg h",deg,"st(F)",(3*deg+1,deg+1),"kernel",kd)
random.seed(7); bad=0
for trial in range(5):
    r=[Fr(random.randint(-9,9),random.randint(1,9)) for _ in range(3)]
    q=upoly([(Fr(1),16)]+[(x,2) for x in r]); ok,c,deg,kd=aux(q)
    print(f"(A) random s1 roots {[str(x) for x in r]}: solvable {ok}"+(f" deg h {deg}" if ok else ""))
# (B) truncated series in z; coefficients are dicts over symbols -> use sympy only as coefficient field
import sympy as sp
L,lam,b0,b1,b2,b3,b4=sp.symbols('L lam b0 b1 b2 b3 b4'); N=6
def smul(a,b):
    r=[0]*N
    for i in range(N):
        for j in range(N-i): r[i+j]+=a[i]*b[j]
    return [sp.expand(x) for x in r]
# series in z with offset: represent z^e * sum a_k z^k ; here all needed objects are z^1*(...) or z^2*(...)
inv=[(-lam)**k for k in range(N)]                  # 1/(1+lam z)
Xm1=[0]+inv[:N-1]                                    # X^-1 = z/(1+lam z)
Xm2=[0,0]+smul(inv,inv)[:N-2]                        # X^-2
u=[0,-b4,-b3,L-b2,-b1,-b0]                           # u = z^3 L - z^5 beta(1/z), coefficients of z^0..z^5
c1=-b4; c2=-(b3+lam*b4)
Z=[sp.expand(u[k]-c1*Xm1[k]-c2*Xm2[k]) for k in range(N)]
print("(B) Z coefficients z^0..z^3:",Z[:4])
print("    target res L-b2-2 lam b3-lam^2 b4, difference:",sp.expand(Z[3]-(L-b2-2*lam*b3-lam**2*b4)))
# (C) strip: eta face value 6 => i-3j>=-6 ; v_omega=2 => i-3j<=2 ; top degree 90
top=[j for j in range(0,25) if -6<=90-4*j<=2]; print("(C) top-form u-exponents allowed:",top,"; in 6Z:",[j for j in top if j%6==0])
print("    points (i,j) in 6Z^2 with i-3j=2:",any((i-3*j)==2 for i in range(-12,120,6) for j in range(0,30,6)))
