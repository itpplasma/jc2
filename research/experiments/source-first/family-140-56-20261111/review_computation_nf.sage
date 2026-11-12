# Independent reconstruction of the normal-form systems of Theorem 8 (reviewer code, not the author's).
# Formulation used here (does not reuse normal_form.sage):
#   * P, Q are Laurent polynomials sum u_(a,k) X^a w^k, w = z' - f1 X, supported in the region of Theorem 8:
#       Q: (3m-1) a + 2m k <= 2m,   P: (3m-1) a + 2m k <= 2(3m-1),   a >= -2d - EXTRA, k >= 0, (a,k) != (0,0).
#   * membership in A is imposed column by column in (X, z'): column -j (j > 0) divisible by (z'-1)^j z'^ceil(j/2)
#     (Lemma 2(b)); cross-checked separately against the span of products of the four generators.
#   * normalisation: coefficient of X^(-2d) w^(3d) equal to 1 (mu_P = mu_Q = 1).
#   * Keller condition in the chart written as a Laurent bracket:
#       [P,Q]_(X,w) = kap * ((w + f1 X - 1) X^-2 - c0 - c1 X)
#     (derived from [P,Q]_(X,z) = kap (z-1) X^-2 and z' = z + c(X) X^2; the (x,y) Jacobian is not used).
# Usage: sage review_computation_nf.sage m case mode [extra] [outprefix]
#   case: f1=0 | f1=1 | f1=1,c1=0 (auxiliary) ; mode: keller | kap0 | planted
import sys, time, random
m=int(sys.argv[1]); case=sys.argv[2]; mode=sys.argv[3]
EXTRA=int(sys.argv[4]) if len(sys.argv)>4 else 0
out=sys.argv[5] if len(sys.argv)>5 else None
F1=QQ(0) if case.startswith('f1=0') else QQ(1)

def region(d,v):
    pts=[]
    for a in range(-2*d-EXTRA, v//(3*m-1)+1):
        kmax=floor((v-(3*m-1)*a)/(2*m))
        for k in range(0,kmax+1):
            if (a,k)!=(0,0): pts.append((a,k))
    return pts

def linear_family(d,v):
    pts=region(d,v); n=len(pts); idx={p:i for i,p in enumerate(pts)}
    # columns in z' coordinates: X^a (z'-F1 X)^k = sum_i binom(k,i) (-F1)^i X^(a+i) z'^(k-i)
    col={}
    for (a,k),t in idx.items():
        for i in range(k+1):
            cf=binomial(k,i)*(-F1)^i
            if cf==0: continue
            col.setdefault(a+i,{}).setdefault(k-i,[0]*n)
            col[a+i][k-i][t]+=cf
    rows=[]; rhs=[]
    for c,polys in col.items():
        if c>=0: continue
        j=-c
        degs=sorted(polys)
        for r in range(ceil(j/2)):            # divisible by z'^ceil(j/2)
            if r in polys: rows.append(polys[r]); rhs.append(0)
        for s in range(j):                     # s-th derivative at z'=1 vanishes
            row=[0]*n
            for r in degs:
                f=falling_factorial(r,s)
                if f: row=[row[t]+f*polys[r][t] for t in range(n)]
            rows.append(row); rhs.append(0)
    nrm=[0]*n; nrm[idx[(-2*d,3*d)]]=1; rows.append(nrm); rhs.append(1)
    M=matrix(QQ,rows); b=vector(QQ,rhs)
    u0=M.solve_right(b); K=M.right_kernel_matrix()
    return pts,u0,K

dQ,dP=m,3*m-1
ptsQ,uQ,KQ=linear_family(dQ,2*m)
ptsP,uP,KP=linear_family(dP,2*(3*m-1))
nP,nQ=KP.nrows(),KQ.nrows()
names=['p%d'%i for i in range(nP)]+['q%d'%i for i in range(nQ)]+['c0','c1','c1inv','kap','kinv']
S=PolynomialRing(QQ,names,order='degrevlex'); G=S.gens_dict(); gs=S.gens()
L=LaurentPolynomialRing(S,['X','w']); X,w=L.gens()
def build(pts,u0,K,par):
    cf=vector(S,u0)+vector(S,par)*K.change_ring(S)
    return sum(cf[i]*X^a*w^k for i,(a,k) in enumerate(pts))
P=build(ptsP,uP,KP,gs[:nP]); Q=build(ptsQ,uQ,KQ,gs[nP:nP+nQ])
def br(f,g): return f.derivative(X)*g.derivative(w)-f.derivative(w)*g.derivative(X)
kap,c0,c1,c1inv,kinv=G['kap'],G['c0'],G['c1'],G['c1inv'],G['kinv']
if mode=='planted':
    random.seed(int(20261111))
    val={v:S(random.randint(int(-7),int(7))) for v in gs[:nP+nQ]}
    sub=lambda F: sum(c.subs(val)*mon for c,mon in zip(F.coefficients(),F.monomials()))
    RHS=kap*br(sub(P),sub(Q))
else:
    RHS=kap*((w+F1*X-1)*X^-2-c0-c1*X)
D=br(P,Q)-RHS
E=[e for e in D.coefficients() if e!=0]
if mode=='kap0': E+=[kap]
else: E+=[kap*kinv-1]
if case=='f1=0': E+=[c1-1,c1inv-1]
elif case=='f1=1': E+=[c1*c1inv-1]
elif case in ('f1=1,c1=0','f1=0,c1=0'): E+=[c1,c1inv]
info='m=%d degrees (%d,%d) %s mode=%s extra=%d: region points P %d Q %d; free coefficients P %d, Q %d; %d unknowns, %d equations'%(
    m,28*(3*m-1),28*m,case,mode,EXTRA,len(ptsP),len(ptsQ),nP,nQ,S.ngens(),len(E))
print(info); sys.stdout.flush()
if out:
    vs=','.join(names)
    with open(out+'.m2','w') as fh:
        fh.write('R=QQ[%s,MonomialOrder=>GRevLex];\nI=ideal(%s);\n'%(vs,',\n'.join(str(e) for e in E)))
        fh.write('t0=cpuTime(); G=gb I; t1=cpuTime();\n')
        fh.write('print("%s: M2 gb over QQ is unit ideal: "|toString(gens G == matrix{{1_R}})|" ("|toString(t1-t0)|" s cpu)");\nexit 0\n'%info.split(':')[0])
    for p in [65521, 1073741789]:
        Sp=S.change_ring(GF(p)); Ep=[Sp(e) for e in E]; Ep=[e for e in Ep if e!=0]   # msolve rejects coefficients = 0 mod p
        with open(out+'_p%d.ms'%p,'w') as fh:
            fh.write(vs+'\n%d\n'%p+',\n'.join(str(e) for e in Ep)+'\n')
    with open(out+'.sing','w') as fh:
        fh.write('ring R=0,(%s),dp;\noption(redSB);\nideal I=%s;\nint t0=timer;\nideal G=slimgb(I);\n'%(vs,',\n'.join(str(e) for e in E)))
        fh.write('print("%s: Singular slimgb over Q is unit ideal: "+string(size(G)==1 && deg(G[1])==0)+" ("+string(timer-t0)+" s)");\nquit;\n'%info.split(':')[0])
    with open(out+'.mpl','w') as fh:
        fh.write('with(Groebner):\nE:=[%s]:\nV:=[%s]:\n'%(',\n'.join(str(e) for e in E),vs))
        fh.write('t0:=time(): G:=Basis(E,tdeg(op(V))): printf("%s: Maple Basis over Q = [1]: %%a (%%.1f s)\\n", evalb(G=[1]), time()-t0);\n'%info.split(':')[0])
