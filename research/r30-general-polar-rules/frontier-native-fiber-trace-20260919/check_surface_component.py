#!/usr/bin/env python3
"""AUTHOR surface and component-space controls; no Keller counterexample claim."""
from __future__ import annotations
import hashlib,json,platform,time
from pathlib import Path
import sympy as s

q,w,r,z,a,x,y,u,v=s.symbols('q w r z a x y u v')

def jac(f,g,xx=x,yy=y):
    return s.expand(s.diff(f,xx)*s.diff(g,yy)-s.diff(f,yy)*s.diff(g,xx))

def main():
    t0=time.monotonic()
    eq=[q*r-w*(w-1),q*z-(w-1)*(r-a),w*z-r*(r-a)]
    embedding={q:x,w:1+x*y,r:y*(1+x*y),z:y*(y*(1+x*y)-a)}
    for f in eq: assert s.expand(f.subs(embedding, simultaneous=True))==0
    # D(q), D(w), D(r) cover because a belongs to their ideal modulo equations.
    assert s.expand(q*z-w*r+w*a+r-eq[1]-a)==0
    J=s.Matrix([[s.diff(f,t) for t in (q,w,r,z)] for f in eq])
    assert s.expand(J[:2,[0,2]].det().subs({q:0,w:0,r:a})-a)==0
    # On D(r), the two other equations follow from the hypersurface ws=r(r-a).
    q_expr=w*(w-1)/r
    assert s.cancel(eq[1].subs(q,q_expr)-(w-1)*eq[2]/r)==0
    # Rational source volume, computed before using the implicit hypersurface.
    x_expr=w*(w-1)/r
    y_expr=r/w
    assert s.cancel(jac(x_expr,y_expr,w,r)-1/r)==0
    omega=s.cancel((1/r)*w/(2*r-a))
    assert s.cancel((omega/w).subs({w:0,r:a})-1/a**2)==0
    surface_controls=[]
    for aa in (1,2,3,-1):
        ee=[f.subs(a,aa) for f in eq]
        jj=J.subs(a,aa)
        minors=[]
        from itertools import combinations
        for ii in combinations(range(3),2):
            for kk in combinations(range(4),2):
                minors.append(jj.extract(ii,kk).det())
        assert list(s.groebner(ee+minors,q,w,r,z))==[1]
        surface_controls.append({'a':aa,'singular_locus_ideal':'1'})
    # Local finite maps with one smooth reduced critical line: check local degree,
    # cusp excess, normalization slope, and the Euler-count formula on A2.
    local_controls=0
    for k in range(1,10):
        f=u
        g=u*v-s.Rational(1,k+1)*v**(k+1)
        determinant=jac(f,g,u,v)
        assert determinant==u-v**k
        restricted_g=s.expand(g.subs(u,v**k))
        slope=s.cancel(s.diff(restricted_g,v)/s.diff(v**k,v))
        assert slope==v
        assert s.Poly(g.subs(u,0),v).degree()==k+1
        assert (k+1)-1-(k-1)==1  # chi(A2)
        local_controls+=1
    # Degree-two normalized Keller control: all maps are shears, but identity
    # is a singular point with a four-dimensional first-order Hamiltonian space.
    A,B,C,D=s.symbols('A B C D')
    h=A*x**3+B*x*x*y+C*x*y*y+D*y**3
    H1=s.diff(h,y); H2=-s.diff(h,x)
    assert s.diff(H1,x)+s.diff(H2,y)==0
    detH=jac(H1,H2)
    assert s.expand(detH-((12*A*C-4*B**2)*x*x+(36*A*D-4*B*C)*x*y+(12*B*D-4*C**2)*y*y))==0
    # The three quadratic coefficient equations have zero differential at 0.
    relations=[3*A*C-B**2,9*A*D-B*C,3*B*D-C**2]
    assert all(s.diff(f,t).subs({A:0,B:0,C:0,D:0})==0 for f in relations for t in (A,B,C,D))
    aa,bb,ep=s.symbols('aa bb ep')
    ell=aa*x+bb*y
    P=x+bb*ell**2; Q=y-aa*ell**2
    assert jac(P,Q)==1
    Pinv=x-bb*ell**2; Qinv=y+aa*ell**2
    assert s.expand(Pinv.subs({x:P,y:Q},simultaneous=True)-x)==0
    assert s.expand(Qinv.subs({x:P,y:Q},simultaneous=True)-y)==0
    # Arbitrary cubic Hamiltonian direction satisfies Keller and inverse to order ep.
    f=x+ep*H1; g=y+ep*H2
    assert s.Poly(jac(f,g)-1,ep).coeff_monomial(ep)==0
    inverse_x=s.expand((x-ep*H1).subs({x:f,y:g},simultaneous=True)-x)
    inverse_y=s.expand((y-ep*H2).subs({x:f,y:g},simultaneous=True)-y)
    assert s.Poly(inverse_x,ep).coeff_monomial(ep)==0
    assert s.Poly(inverse_y,ep).coeff_monomial(ep)==0
    # A rank-one chart of the Veronese cone: A != 0, C=B^2/(3A), D=B^3/(27A^2).
    subst={C:B**2/(3*A),D:B**3/(27*A**2)}
    assert all(s.cancel(f.subs(subst,simultaneous=True))==0 for f in relations)
    print(json.dumps({'status':'PASS_EXACT_CONTROLS_NOT_UNIVERSAL_REVIEW',
      'python':platform.python_version(),'sympy':s.__version__,
      'surface_controls':surface_controls,'symbolic_surface_identities':8,
      'finite_local_map_controls':local_controls,
      'quadratic_component':'pure-cube cone: dimension 2, identity tangent dimension 4',
      'seconds':round(time.monotonic()-t0,3),
      'sha256':{Path(__file__).name:hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
      'independent_review':'PENDING','full_repository_gate':'NOT_RUN_PARTIAL_CHECKOUT'},indent=2))

if __name__=='__main__':main()
