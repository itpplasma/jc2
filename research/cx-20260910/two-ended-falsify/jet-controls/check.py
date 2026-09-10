"""Exact behavioral checks of finite-order and original-polynomial controls."""
import json
import sympy as s

x, y, X, U = s.symbols('x y X U')
rows=[]
for L in range(1,6):
    for p in range(2,4):
        a=L*p+1
        basis=[a*i for i in range(L)]
        trace=lambda k: L*X**(k//L) if k%L==0 else 0
        gram=s.Matrix(L,L,lambda i,j: trace(basis[i]+basis[j]))
        gramdet=s.expand(gram.det())
        disc_order=s.Poly(gramdet,X).degree()
        gaps=[k for k in range(L*a) if not any(k-a*j>=0 and (k-a*j)%L==0 for j in range(L))]
        assert disc_order==L-1+2*len(gaps)
        assert len(gaps)==L*p*(L-1)//2
        assert (max(gaps)+1 if gaps else 0)==L*p*(L-1)
        F=U**L-X**a
        for r in (1,2):
            delta=s.rem(s.diff(F*(F-X**r),U),F,U)
            # Compute multiplication on the selected order's R-basis.
            mat=s.zeros(L)
            for j in range(L):
                rem=s.Poly(s.rem(delta*U**j,F,U),U)
                for i in range(L): mat[i,j]=rem.nth(i)
            norm=s.factor(mat.det())
            N=s.Poly(norm,X).degree()
            e=N-disc_order
            assert e==L*r
            rows.append(dict(L=L,p=p,r=r,d=len(gaps),N=N,e=e))

polynomial_controls=[]
for alpha,beta,p,q in ((1,2,2,3),(1,3,2,3),(2,3,2,3),(1,4,3,5)):
    ell=beta-alpha
    H=y**ell*(x*y+1)**alpha
    P,Q=H**p+x,H**q+y
    bracket=s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))
    assert bracket.subs({x:0,y:0})==1 and bracket!=1
    assert s.expand(bracket-(1+p*H**(p-1)*s.diff(H,x)+q*H**(q-1)*s.diff(H,y)))==0
    assert P.subs(y,0)==x and Q.subs(y,0)==0
    for poly,d in ((P,p),(Q,q)):
        for (i,j),coeff in s.Poly(poly,x,y).terms():
            assert 0<=i<=alpha*d and 0<=j<=beta*d and j-i<=ell*d
    polynomial_controls.append(dict(alpha=alpha,beta=beta,p=p,q=q,jacobian_at_origin=1,constant_jacobian=False))
print(json.dumps(dict(finite_order_controls=rows,polynomial_controls=polynomial_controls),indent=2))
