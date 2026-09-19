#!/usr/bin/env python3
"""Exact controls for the separable formal criterion and source-degree pole bound.
No normalization package or unrestricted source theorem is asserted by this run.
Imports the exact principal cokernel compiler, whose hash belongs in the receipt.
"""
from __future__ import annotations
import json
import sympy as sp
from check_resonant_obstruction_compiler import t, v, z, jac, formal_compile

u,p,sigma,X,x,y = sp.symbols('u p sigma X x y')

def order(expr, var):
    expr=sp.cancel(expr)
    num,den=sp.fraction(expr)
    if num==0:
        raise ValueError('finite valuation requested for zero')
    def poly_order(f):
        return min(m[0] for m,c in sp.Poly(f,var).terms() if c!=0)
    return poly_order(num)-poly_order(den)

def boundary(P,D,param_x,param_y):
    """Fibre point y=1/sigma: evaluate the actual projective derivative."""
    assert sp.cancel(P.subs({x:param_x,y:param_y},simultaneous=True)-p)==0
    Sig=sp.cancel(1/param_y)
    XX=sp.cancel(param_x/param_y)
    Phi=sp.expand(sigma**D*(P.subs({x:X/sigma,y:1/sigma},simultaneous=True)-p))
    F=sp.diff(Phi,X)
    F_branch=sp.cancel(F.subs({sigma:Sig,X:XX},simultaneous=True))
    n=order(Sig,u)
    d=order(F_branch,u)
    assert n>0 and d>=0
    Px=sp.diff(P,x)
    eta_direct=sp.cancel(sp.diff(param_y,u)/Px.subs({x:param_x,y:param_y},simultaneous=True))
    eta_chart=sp.cancel(-Sig**(D-3)*sp.diff(Sig,u)/F_branch)
    assert sp.cancel(eta_direct-eta_chart)==0
    ord_eta=order(eta_direct,u)
    assert ord_eta==(D-2)*n-1-d
    E=max(-ord_eta-1,0)
    assert E==max(d-(D-2)*n,0)
    return {'n':n,'d':d,'eta_order':ord_eta,'E':E}

def main():
    counts={}
    positive=negative=0
    for b,r,q in [(2,2,1),(2,3,2),(3,2,2),(3,4,1),(4,3,2)]:
        h=b*q-1
        # phi in K[[t^b]]: complete formal theorem predicts compatibility.
        phi=t**b+t**(2*b)
        Q,fail=formal_compile(v**r+phi,t**h,b,r,extra=2*b*r+2)
        assert fail is None
        positive+=1
        # phi not in K[[t^b]]; first forbidden coefficient is nonzero.
        for j in range(1,b):
            phi=t**b+t**(b+j)
            Q,fail=formal_compile(v**r+phi,t**h,b,r,extra=r*j)
            assert fail is not None
            assert fail['weight']==r*h+r*j
            negative+=1
    counts['separable_compatible_truncations']=positive
    counts['separable_incompatible_exact_rows']=negative

    # A MIXED perturbation can cancel the pure-t obstruction.  Do not apply
    # the separable theorem or the native moment outside their hypotheses.
    B=t**3+(v+t**2)**2
    h=5
    from check_resonant_obstruction_compiler import leading_primitive
    exact=sp.expand(leading_primitive(3,2,2).subs(v,v+t**2))
    assert jac(B,exact)==t**h
    _,fail=formal_compile(B,t**h,3,2,extra=10)
    assert fail is None
    counts['mixed_term_cancellation_control']=1

    # b=1 formal and rational solutions still need not descend globally.
    B=t+t**2*v
    R=1/t
    Qloc=v/(1+t*v)
    assert sp.cancel(jac(B,R)-1)==0
    assert sp.cancel(jac(B,Qloc)-1)==0
    assert sp.cancel(Qloc+1/B-R)==0  # equality up to a function of B
    trunc=sp.series(Qloc,t,0,7).removeO()
    defect=sp.expand(jac(B,trunc)-1)
    assert all(i>=7 for (i,j),c in sp.Poly(defect,t,v).terms() if c)
    counts['b1_formal_vs_polynomial_control']=1
    # Formal solvability need not give rational exactness even in resonance.
    # On B=p, w=1/t, Z=v*w^2, eta=-t*dt/(2*v)=dw/(2*w*Z).
    # The two branches Z(0)=+/-i have nonzero residues.
    _,fail=formal_compile(v**2+t**2+t**4,t,2,2,extra=16)
    assert fail is None
    w,Z=sp.symbols('w Z')
    eta=sp.cancel(-(1/w)*sp.diff(1/w,w)/(2*(Z/w**2)))
    assert eta==1/(2*Z*w)
    assert sp.cancel((v**2+t**2+t**4-p).subs(
        {t:1/w,v:Z/w**2},simultaneous=True)*w**4
        -(Z**2+1+w**2-p*w**4))==0
    assert 1/(2*sp.I)!=0 and 1/(-2*sp.I)!=0
    counts['formal_but_nonrational_residue_control']=1

    rows=[]
    # Coordinate polynomial of high degree, unique branch at infinity.
    for D in range(2,9):
        P=y+x**D
        data=boundary(P,D,1/u,p-u**(-D))
        assert data=={'n':D,'d':(D-1)**2,'eta_order':-2,'E':1}
        assert data['E']<=D*(D-1)
        rows.append({'family':'coordinate','D':D,**data})
    # Smooth submersion P=x+x^m(y-x), with two infinity branches after
    # determinant-one linear source change from x+x^m*y.
    for m in range(2,7):
        D=m+1
        P=x+x**m*(y-x)
        near_zero=boundary(P,D,u,u+(p-u)/u**m)
        near_inf=boundary(P,D,1/u,1/u+(p-1/u)*u**m)
        assert near_zero=={'n':m,'d':m*m-1,'eta_order':-m,'E':m-1}
        assert near_inf=={'n':1,'d':0,'eta_order':m-2,'E':0}
        assert near_zero['E']+near_inf['E']<=D*(D-1)
        R=1/((m-1)*x**(m-1))
        J=sp.diff(P,x)*sp.diff(R,y)-sp.diff(P,y)*sp.diff(R,x)
        assert sp.cancel(J-1)==0
        rows.append({'family':'smooth_two_end','D':D,'branches':[near_zero,near_inf]})
    # Hyperbola: E=0, but eta has simple poles, so not exact.
    P=x*(y-x)
    a=boundary(P,2,u,u+p/u)
    b=boundary(P,2,1/u,1/u+p*u)
    assert a==b=={'n':1,'d':0,'eta_order':-1,'E':0}
    rows.append({'family':'hyperbola','D':2,'branches':[a,b]})
    counts['actual_projective_branch_controls']=7+10+2
    print(json.dumps({'status':'PASS exact controls', 'counts':counts,
        'pole_rows':rows,
        'limits':'finite controls; author proofs and source hypotheses require independent review'},indent=2))

if __name__=='__main__':
    main()
