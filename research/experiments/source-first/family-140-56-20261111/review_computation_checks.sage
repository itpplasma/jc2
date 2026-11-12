# Reviewer checks of the identities behind the systems (independent of identities.sage and normal_form.sage).
import random, sys
random.seed(int(7))
R.<x,y>=PolynomialRing(QQ)
gens=[y,x*y,x^2*y,x^3*y-x]
Xp=x^3*y-x; zp=x^2*y
J=lambda f,g: f.derivative(x)*g.derivative(y)-f.derivative(y)*g.derivative(x)

# 1. dX ^ dz = x^2 (z-1) dx ^ dy
print('1. J(X,z) == x^2(z-1):', J(Xp,zp)==x^2*(zp-1))

# 2. A_{<=d}: span of generator products of degree <= D, restricted to y-degree <= d; dimension vs (d+1)^2 + d(d+1)/2
def prods(D):
    out=[]
    for e in WeightedIntegerVectors if False else []: pass
    from itertools import product as itp
    for e in itp(range(D+1),repeat=4):
        if 0<sum(e)<=D: out.append(prod(g^k for g,k in zip(gens,e)))
    return [R(1)]+out
def span(polys):
    mons=sorted(set(mm for p in polys for mm in p.monomials()))
    M=matrix(QQ,[[p.monomial_coefficient(mm) for mm in mons] for p in polys])
    return M.row_space(), mons
for d in range(1,5):
    Vd,mons=span(prods(d)); Vbig,monsb=span(prods(d+2))
    # elements of span_{<=d+2} with y-degree <= d
    low=[i for i,mm in enumerate(monsb) if mm.degree(y)<=d]; high=[i for i in range(len(monsb)) if i not in low]
    B=Vbig.basis_matrix()
    K=B.matrix_from_columns(high).left_kernel().basis_matrix()
    sub=(K*B).matrix_from_columns(low).rank() if K.nrows() else 0
    print('2. d=%d: dim span(products deg<=d) = %d, claimed basis size (with 1) = %d, dim{y-deg<=d} inside span(products deg<=%d) = %d'%(
        d, Vd.dimension(), (d+1)^2+d*(d+1)//2, d+2, sub))

# 3. delta_c maps the generators into A (numerical c0, c1), and the chart Jacobian
F=R.fraction_field()
for trial in range(3):
    c0=QQ(random.randint(-9,9)); c1=QQ(random.randint(1,9))
    z1=zp+(c0+c1*Xp)*Xp^2
    xq=F(Xp)/(z1-1); yq=F(z1)*(z1-1)^2/F(Xp)^2
    imgs=[R(g(x=xq,y=yq)) for g in gens]
    Vb,monsb=span(prods(max(i.degree(y) for i in imgs)))
    inA=all(vector(QQ,[i.monomial_coefficient(mm) if mm in i.monomials() else 0 for mm in monsb]) in Vb and set(i.monomials())<=set(monsb) for i in imgs)
    jq=R(J(xq,yq)) if J(xq,yq).denominator()==1 else J(xq,yq)
    jc=(1-(c0+c1*Xp)*x^2*(zp-1))(x=xq,y=yq)
    print('3. c=(%s,%s): delta_c(generators) in A: %s; J_xy(x\',y\') * j_c(x\',y\') == 1: %s'%(c0,c1,inA,F(jq)*jc==1))

# 4. Lemma 1 on random elements of A: (-2,7)-weight in (x,y) == (1,3)-weight in (X,z); usual degree == (4,3)-weight;
#    leading forms correspond under X -> x^3 y, z -> x^2 y.  Laurent form uses y = X^-2 (z-1)^2 z, xy = X^-1 (z-1) z, x^2y = z.
L.<X,z>=LaurentPolynomialRing(QQ)
lgens=[X^-2*(z-1)^2*z, X^-1*(z-1)*z, z, X]
def wt(f,wv,ring_vars):
    ex=[tuple(e) for e in f.exponents()]; vals=[sum(a*b for a,b in zip(e,wv)) for e in ex]; mx=max(vals)
    return mx,[e for e,v in zip(ex,vals) if v==mx]
ok=True
for trial in range(40):
    es=[tuple(random.randint(0,3) for _ in range(4)) for _ in range(random.randint(1,6))]
    cfs=[random.randint(-5,5) or 1 for _ in es]
    f=sum(c*prod(g^k for g,k in zip(gens,e)) for c,e in zip(cfs,es)); fl=sum(c*prod(g^k for g,k in zip(lgens,e)) for c,e in zip(cfs,es))
    if f.is_constant(): continue
    w1,lead1=wt(f,(-2,7),None); w2,lead2=wt(fl,(1,3),None)
    d1,_=wt(f,(1,1),None); d2,lead4=wt(fl,(4,3),None)
    img=sorted((3*a+2*k,a+k) for a,k in lead2)
    ok&=(w1==w2 and d1==d2 and sorted(lead1)==img)
    # leading coefficients agree
    ok&=all(f.monomial_coefficient(x^(3*a+2*k)*y^(a+k))==fl.monomial_coefficient(X^a*z^k) for a,k in lead2)
print('4. Lemma 1 on 40 random elements of A: weights, degrees and leading forms agree:', ok)

# 5. GGHV F11 corner data with m_G=2 and x <-> y: endpoints (2,0),(14,42) on 7i-2j=14 -> y^2 and x^42 y^14;
#    in (X,z): (3a+2k, a+k) = (42,14) -> (14,0); (0,2) -> (-4,6); weights
for (i,j) in [(2,0),(14,42)]:
    p,q=j,i   # exponents of x and y after the exchange
    a,k=matrix(ZZ,[[3,2],[1,1]]).solve_right(vector(ZZ,[p,q]))
    print('5. GGHV point (%d,%d): 7i-2j=%d; x^%d y^%d; (a,k)=(%d,%d); (1,3)-weight %d, (4,3)-weight %d'%(i,j,7*i-2*j,p,q,a,k,a+3*k,4*a+3*k))

# 6. Degenerate members used as positive controls: Q=R^2, P=R^5 with kappa=0 satisfy region, A-membership, normalisation
Lw.<Xw,w>=LaurentPolynomialRing(QQ)
PR.<t>=QQ[]
def columns_in_zprime(f,F1):
    # f in (X,w); w = z' - F1 X; return {a: polynomial in t = z'}
    cols={}
    for c,e in zip(f.coefficients(),f.exponents()):
        a,k=e[0],e[1]
        for i in range(k+1):
            cols[a+i]=cols.get(a+i,PR(0))+c*binomial(k,i)*(-F1)^i*t^(k-i)
    return cols
for F1 in [0,1]:
    if F1==0: Rr=Xw^-2*(w-1)^2*w                                     # = y
    else: Rr=Xw^-2*(w^3-2*w^2+w)+Xw^-1*(-w+1)                     # solved by hand from the region and Lemma 2(b)
    cols=columns_in_zprime(Rr,F1)
    good=all(cp % ((t-1)^(-a)*t^ceil(-a/2))==0 for a,cp in cols.items() if a<0)
    for d,(pw,v) in [(2,(2,4)),(5,(5,10))]:
        G_=Rr^pw
        okreg=all(5*e[0]+4*e[1]<=v for e in G_.exponents())
        nrm=G_.monomial_coefficient(Xw^(-2*d)*w^(3*d))
        print('6. f1=%d: R in A: %s; R^%d supported in 5a+4k<=%d: %s; coefficient of X^%d w^%d = %s'%(F1,good,pw,v,okreg,-2*d,3*d,nrm))
