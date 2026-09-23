"""Independent reviewer oracle (pure Python, GF(p), no sympy). Different code path from check_node.py:
exact Laurent-polynomial arithmetic in t along generic ARCS, not blow-up charts.
A: v_N via arc x'=a t^4, y'=q0+b t (the (4,1) divisor after 4 blow-ups along Gamma at q0), random beta,c.
   Includes hostile P built to cancel in (x',y'') (P = y''-stuff, P=beta~(f), P = (y''-beta~)^k etc.).
B: v_E3 via arc x'=t, y'=y0 generic.  C: Lemma N(a) residues + Jacobian of random weight -6/-9 forms.
D: twig recursion vs intersection-matrix solve.  E: Q1/Q2 on random Keller automorphisms (sanity only)."""
import random
from fractions import Fraction
p=1000003; random.seed(7)
def rnd(): return random.randrange(1,p)
# Laurent polys in t: dict exp->coef mod p
def add(A,B):
    C=dict(A)
    for e,c in B.items():
        C[e]=(C.get(e,0)+c)%p
        if C[e]==0: del C[e]
    return C
def mul(A,B):
    C={}
    for e1,c1 in A.items():
        for e2,c2 in B.items():
            C[e1+e2]=(C.get(e1+e2,0)+c1*c2)%p
    return {e:c for e,c in C.items() if c}
def pw(A,n):
    R={0:1}
    for _ in range(n): R=mul(R,A)
    return R
def sc(A,s): return {e:c*s%p for e,c in A.items() if c*s%p}
def ordt(A): return min(A) if A else None
def evalP(P,F,U):  # P: dict (i,j)->coef
    tot={}; Fp=[{0:1}]; Up=[{0:1}]
    mi=max(i for i,j in P); mj=max(j for i,j in P)
    for _ in range(mi): Fp.append(mul(Fp[-1],F))
    for _ in range(mj): Up.append(mul(Up[-1],U))
    for (i,j),c in P.items(): tot=add(tot,sc(mul(Fp[i],Up[j]),c))
    return tot
def polyf(coefs,X):  # sum coefs[k] X^k
    R={}; Xk={0:1}
    for k,c in enumerate(coefs):
        if c: R=add(R,sc(Xk,c))
        Xk=mul(Xk,X)
    return R
inv=lambda x: pow(x,p-2,p)
def arcs(beta,c):
    a,b,y0=rnd(),rnd(),rnd()
    q0=beta[0]
    # N arc
    X={4:a}; Yminus={1:b}  # y'-q0
    bt=[0]+beta[1:]         # beta~
    num=add(Yminus, sc(polyf(bt,X),p-1))
    U_N=mul(num,{-20:inv(c*pow(a,5,p)%p)})
    # E3 arc
    X3={1:1}; num3=add({0:(y0-q0)%p}, sc(polyf(bt,X3),p-1))
    U_3=mul(num3,{-5:inv(c)})
    return (X,U_N),(X3,U_3)
def vmono(P,w): return min(w[0]*i+w[1]*j for (i,j) in P)
fails=0; trials=0
for tr in range(60):
    deg=random.randint(1,9); beta=[rnd()]+[rnd() if random.random()<.6 else 0 for _ in range(deg)]
    c=rnd(); kind=tr%4
    if kind==0:   # random sparse
        P={(i,j):rnd() for i in range(9) for j in range(4) if random.random()<.3} or {(0,1):1}
    else:         # hostile: P = (c f^5 u + beta~(f))^k * g(f) + extra : cancels in (x',y'') coordinates
        k=random.randint(1,3); base={(5,1):c}
        for m,bm in enumerate(beta[1:],1):
            if bm: base[(m,0)]=(base.get((m,0),0)+bm)%p
        P={(0,0):1}
        for _ in range(k):
            Q={}
            for (i1,j1),c1 in P.items():
                for (i2,j2),c2 in base.items(): Q[(i1+i2,j1+j2)]=(Q.get((i1+i2,j1+j2),0)+c1*c2)%p
            P={e:v for e,v in Q.items() if v}
        if kind==2: P={(i,0):v for (i,j),v in {(m,0):bm for m,bm in enumerate(beta[1:],1) if bm}.items()} or {(1,0):1}
        if kind==3: P[(0,1)]=(P.get((0,1),0)+rnd())%p  # add u (L0-nonconstant)
    (XN,UN),(X3,U3)=arcs(beta,c)
    oN=ordt(evalP(P,XN,UN)); o3=ordt(evalP(P,X3,U3)); trials+=1
    if (oN,o3)!=(vmono(P,(4,-19)),vmono(P,(1,-5))): fails+=1; print('A/B FAIL',tr,kind,oN,vmono(P,(4,-19)),o3,vmono(P,(1,-5)))
print('A/B arc valuations: trials',trials,'fails',fails)
# model P=g^2,Q=g^3, g=f^4 u - l0 f, generic beta
l0=rnd(); g={(4,1):1,(1,0):p-l0}
P2=evalP(g,{1:1},{0:1}) # dummy
def pmul(A,B):
    C={}
    for (i1,j1),c1 in A.items():
        for (i2,j2),c2 in B.items(): C[(i1+i2,j1+j2)]=(C.get((i1+i2,j1+j2),0)+c1*c2)%p
    return {e:v for e,v in C.items() if v}
G2=pmul(g,g); G3=pmul(G2,g); beta=[rnd(),rnd(),rnd()]; c=rnd()
(XN,UN),(X3,U3)=arcs(beta,c)
print('model: (pN,qN)=',(-ordt(evalP(G2,XN,UN)),-ordt(evalP(G3,XN,UN))),'(p3,q3)=',(-ordt(evalP(G2,X3,U3)),-ordt(evalP(G3,X3,U3))))
# C: Lemma N(a). Monomials of weight w in C[f,u] under (4,-19); Jacobian of random forms of weights -6,-9.
def mons(w,J=40): return [(i,j) for j in range(J) for i in [(w+19*j)//4] if i>=0 and 4*i-19*j==w]
m6,m9=mons(-6),mons(-9)
print('C: weight -6 j mod 4:',sorted({j%4 for i,j in m6}),'min j',min(j for i,j in m6),'| weight -9 j mod 4:',sorted({j%4 for i,j in m9}),'min j',min(j for i,j in m9))
def jac(A,B):
    C={}
    for (i1,j1),c1 in A.items():
        for (i2,j2),c2 in B.items():
            k=(i1*j2-j1*i2)%p
            if k and i1+i2>=1 and j1+j2>=1:
                e=(i1+i2-1,j1+j2-1); C[e]=(C.get(e,0)+k*c1*c2)%p
    return {e:v for e,v in C.items() if v}
bad=0
for _ in range(200):
    A={m:rnd() for m in random.sample(m6,3)}; B={m:rnd() for m in random.sample(m9,3)}
    Jc=jac(A,B)
    if Jc and (min(j for i,j in Jc)<4 or any(4*i-19*j!=0 for i,j in Jc)): bad+=1
    if (0,0) in Jc: bad+=1
print('C: J(in P,in Q) weight-0 and u-degree>=4 (never constant): 200 trials, fails',bad)
# D: twig solve from intersection matrix (Fractions), E1..E3 rows, unknowns p2,p3,pN given p1, z
def twig(p1,z):
    # (div P).E_i=0 with ord=-p: E1: p1*1 -p2*... use M v = z where v=(-p1,-p2,-p3,-pN), Mbar ord 0
    # row E1: -1*(-p1) + (-p2) + 0 + z1 =0 ; row E2: (-p1)+2 p2... solve sequentially from matrix
    E=[[-1,1,0,0],[1,-2,1,0],[0,1,-4,1]]  # coefficients on (ordE1,ordE2,ordE3,ordN) for E1,E2,E3 rows
    # unknowns ordE2,ordE3,ordN; ordE1=-p1
    import itertools
    o1=Fraction(-p1); o=[o1,None,None,None]
    o[1]=-(E[0][0]*o1+z[0])/E[0][1]
    o[2]=-(E[1][0]*o[0]+E[1][1]*o[1]+z[1])/E[1][2]
    o[3]=-(E[2][1]*o[1]+E[2][2]*o[2]+z[2])/E[2][3]
    return [-x for x in o]
okD=all(twig(2,z)[2:]==[2+2*z[0]+z[1],6+7*z[0]+4*z[1]+z[2]] and twig(3,z)[2:]==[3+2*z[0]+z[1],9+7*z[0]+4*z[1]+z[2]]
        for z in [(a,b,c) for a in range(4) for b in range(4) for c in range(4)])
print('D: twig formulas p3,pN and q3,qN match matrix solve on z in [0,3]^3:',okD)
# E: sanity (not a proof): random tame automorphisms over GF(p); d=deg_u P(0,u) => pN>=19d, p3>=5d.
def compose_tri(A,B,coefs):  # B + sum coefs[k] A^k
    R=dict(B); Ak={(0,0):1}
    for k,c in enumerate(coefs):
        if c:
            for e,v in Ak.items(): R[e]=(R.get(e,0)+c*v)%p
        Ak=pmul(Ak,A)
    return {e:v for e,v in R.items() if v}
badE=0; nE=0
for _ in range(40):
    A,B={(1,0):1},{(0,1):1}
    for s in range(random.randint(1,3)):
        co=[0]+[rnd() if random.random()<.5 else 0 for _ in range(random.randint(1,3))]
        if random.random()<.5: A=compose_tri(B,A,co)
        else: B=compose_tri(A,B,co)
    for F in (A,B):
        d=max([j for (i,j) in F if i==0]+[0])
        if d>=1:
            nE+=1
            if -vmono(F,(4,-19))<19*d or -vmono(F,(1,-5))<5*d: badE+=1
    if max(j for (i,j) in A if i==0 or True)==0: pass
print('E: component bound checks',nE,'fails',badE)
