# Normal-form systems for the family of degrees 28(3m-1, m) (result.md, Theorem 8 and section 4).
# Chart delta_c of Y = Spec A, A = C[y, xy, x^2 y, x^3 y - x], c = c0 + c1 X, X = x^3 y - x, z = x^2 y:
#   J_{x,y}(P,Q) = kap * j_c,   j_c = 1 - (c0 + c1 X) x^2 (z - 1),
#   P, Q in A, deg_y Q = m, deg_y P = 3m-1, top y-degree parts mu X^-2d (z - f1 X)^3d (d = m, 3m-1), mu = mu' = 1,
#   and after z -> z + f1 X the Laurent supports satisfy  a + sigma k <= v  (sigma = 2m/(3m-1), Lemma 9).
# Case 'f1=0': c1 = 1 (torus).  Case 'f1=1': f1 = 1 (torus), c1 free with c1 != 0.
# A basis of {f in A : deg_y f <= d}: x^j y^i (j <= 2i, i <= d) and X^a z^l (a >= 1, a + l <= d).

def nf_setup(m):
    dP,dQ=3*m-1,m
    aQ,kQ=-2*m,3*m
    rr=QQ(3*m-1)/m
    sig=QQ(2-(1+rr)*aQ)/((1+rr)*kQ-1)
    wa,wk=sig.denominator(),sig.numerator()
    vQ=wa*aQ+wk*kQ; vP=rr*vQ
    return dP,dQ,sig,wa,wk,vQ,vP

def nf_basis(d, top=False):
    B=[('m',i,j) for i in range(d+1) for j in range(2*i+1) if (i,j)!=(0,0) and (not top or i==d)]
    B+=[('X',a,l) for a in range(1,d+1) for l in range(d+1-a) if (not top or a+l==d)]
    return B

def nf_lead_index(b,d):
    # l such that the (1,1)-leading Laurent monomial of b (y-degree d) is X^(l-2d) z^(3d-l)
    return b[2] if b[0]=='m' else 2*d+b[1]

def nf_system(m, case):
    dP,dQ,sig,wa,wk,vQ,vP=nf_setup(m)
    F1=QQ(0) if case=='f1=0' else QQ(1)
    R2=PolynomialRing(QQ,['Xl','zl']); Xl,zl=R2.gens(); N=2*dP
    def lau(b):
        if b[0]=='m':
            i,j=b[1],b[2]; return Xl^(N+j-2*i)*zl^i*(zl-1)^(2*i-j)
        return Xl^(N+b[1])*zl^b[2]
    def top(d): return [(binomial(3*d,nf_lead_index(b,d))*(-F1)^nf_lead_index(b,d),b) for b in nf_basis(d,True)]
    def solve_support(d,v):
        Bl=[b for b in nf_basis(d) if b not in nf_basis(d,True)]
        sh=lambda F: F.subs({zl:zl+F1*Xl})
        T0=sh(sum(c*lau(b) for c,b in top(d))); cols=[sh(lau(b)) for b in Bl]
        mons=sorted(set(tuple(e) for F in [T0]+cols for e in F.exponents() if wa*(e[0]-N)+wk*e[1]>v))
        M=matrix(QQ,[[F.monomial_coefficient(Xl^e[0]*zl^e[1]) for F in cols] for e in mons])
        rhs=vector(QQ,[-T0.monomial_coefficient(Xl^e[0]*zl^e[1]) for e in mons])
        return Bl, M.solve_right(rhs), M.right_kernel_matrix()
    BP,solP,KP=solve_support(dP,vP); BQ,solQ,KQ=solve_support(dQ,vQ)
    names=['s%d'%i for i in range(KP.nrows())]+['t%d'%i for i in range(KQ.nrows())]+['c0','c1','c1inv','kap','kinv']
    S=PolynomialRing(QQ,names,order='degrevlex'); gg=S.gens(); G_=S.gens_dict()
    cP=vector(S,solP)+vector(S,gg[:KP.nrows()])*KP.change_ring(S)
    cQ=vector(S,solQ)+vector(S,gg[KP.nrows():KP.nrows()+KQ.nrows()])*KQ.change_ring(S)
    T=PolynomialRing(S,['x','y']); x,y=T.gens()
    z=x^2*y; X=x^3*y-x
    def elt(b): return y^b[1]*x^b[2] if b[0]=='m' else X^b[1]*z^b[2]
    P=sum(c*elt(b) for c,b in top(dP))+sum(cP[i]*elt(b) for i,b in enumerate(BP))
    Q=sum(c*elt(b) for c,b in top(dQ))+sum(cQ[i]*elt(b) for i,b in enumerate(BQ))
    jc=1-(G_['c0']+G_['c1']*X)*x^2*(z-1)
    J=P.derivative(x)*Q.derivative(y)-P.derivative(y)*Q.derivative(x)-G_['kap']*jc
    E=list(J.coefficients())+[G_['kap']*G_['kinv']-1]
    E+=[G_['c1']-1,G_['c1inv']-1] if case=='f1=0' else [G_['c1']*G_['c1inv']-1]
    info='m=%d (degrees (%d,%d)), case %s: sigma=%s, weight (%d,%d), v(Q)=%s, v(P)=%s; free coefficients P %d of %d, Q %d of %d'%(
        m,28*(3*m-1),28*m,case,sig,wa,wk,vQ,vP,KP.nrows(),len(BP),KQ.nrows(),len(BQ))
    return S,[e for e in E if e!=0],info,(P,Q)
