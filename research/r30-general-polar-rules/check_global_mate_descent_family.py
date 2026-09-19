#!/usr/bin/env python3
"""Exact regressions for smooth-family global mate descent.
The all-degree proof is in smooth-family-global-mate-obstruction-20260919.md.
"""
from __future__ import annotations
import json
import sympy as sp

x,y,t,v,sigma,X,p,z=sp.symbols('x y t v sigma X p z')

def jac(P,Q):
    return sp.cancel(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))

def family(n:int,b:int,d=sp.Integer(1)):
    W=x*y**b-1
    H=y**(n+1)*W
    return sp.expand(H**2+2*d*y*W), H, W

def rational_time(n:int,j:int,d=sp.Integer(1)):
    b=(2*j+1)*n
    P,H,W=family(n,b,d)
    V=H+d/y**n
    S=sum(sp.binomial(j,i)*(-p)**(j-i)*v**(2*i+1)/sp.Rational(2*i+1)
          for i in range(j+1))
    R=sp.cancel(-S.subs({p:P,v:V},simultaneous=True)/(2*n*d**(2*j+2)))
    return P,R

def main():
    report={'smooth_family':[], 'global_descent':[], 'local_obstructions':[], 'rational_exactness_systems':0}
    for n,b in [(1,1),(1,2),(1,3),(1,5),(2,1),(2,2),(2,4),(2,6),(3,2),(3,3),(3,9)]:
        d=sp.Integer(2)
        P,H,W=family(n,b,d)
        px,py=sp.diff(P,x),sp.diff(P,y)
        N,D=2*(n+b+1),2*n+2*b+4
        assert sp.Poly(P,x,y).degree_list()==(2,N)
        assert sp.Poly(P,x,y).total_degree()==D
        assert py.subs(y,0)==-2*d
        xc=y**(-b)-d*y**(-b-2*n-1)
        assert sp.cancel(P.subs(x,xc)+d**2*y**(-2*n))==0
        assert sp.cancel(py.subs(x,xc)-2*n*d**2*y**(-2*n-1))==0
        xx=t**b-d*t**(b+2*n+1)+t**(b+n+1)*v
        yy=t**-1
        assert sp.expand(P.subs({x:xx,y:yy},simultaneous=True)-v**2+d**2*t**(2*n))==0
        det=sp.expand(sp.diff(xx,t)*sp.diff(yy,v)-sp.diff(xx,v)*sp.diff(yy,t))
        assert det==t**(b+n-1)
        Phi=sp.expand(sigma**D*P.subs({x:X/sigma,y:1/sigma},simultaneous=True))
        F=sp.diff(Phi,X)
        G=sp.expand(D*Phi-sigma*sp.diff(Phi,sigma)-X*F)
        Res=sp.resultant(F,G,X)
        assert sp.expand(Res-8*n*d**2*sigma**(D+2*n))==0
        Bextra=(D-1)**2-(D+2*n)-N*(N-1)
        assert Bextra==2*n+4*b+3
        zz=y**(2*n+1)*W+d
        assert sp.expand(zz**2-d**2-y**(2*n)*P)==0
        assert sp.cancel((zz-d+y**(2*n+1))/y**(2*n+b+1)-x)==0
        model=sp.Poly(d**2+p*y**(2*n),y,domain=sp.QQ.frac_field(p))
        assert sp.gcd(model,model.diff()).degree()==0
        assert sp.expand(P-y*W*(y**(2*n+1)*W+2*d))==0
        resonance=(b+n)%(2*n)==0
        report['smooth_family'].append({'n':n,'b':b,'primary':D+2*n,
            'B_extra':Bextra,'locally_resonant':resonance})
        if not resonance:
            report['local_obstructions'].append([n,b])
    for n in range(1,6):
        for b in range(1,15):
            exponents=list(range(-b,1))
            dst=list(range(-b-1,2*n))
            A=sp.zeros(len(dst),len(exponents))
            for col,jj in enumerate(exponents):
                for exponent,coefficient in [(jj-1,4*jj),(jj+2*n-1,3*(jj+n))]:
                    if coefficient:
                        A[dst.index(exponent),col]+=coefficient
            rhs=sp.Matrix([sp.Rational(1,2) if exponent==-b-1 else 0 for exponent in dst])
            solvable=A.rank()==A.row_join(rhs).rank()
            assert solvable==((b+n)%(2*n)==0),(n,b)
            report['rational_exactness_systems']+=1
    for n,j in [(1,0),(1,1),(1,2),(2,0),(2,1),(3,0),(3,1)]:
        d=sp.Integer(2)
        b=(2*j+1)*n
        P,R=rational_time(n,j,d)
        assert jac(P,R)==1
        num,den=map(sp.expand,sp.fraction(R))
        denpoly=sp.Poly(den,y)
        assert denpoly.length()==1
        assert denpoly.degree()==b
        lc=sp.cancel((R*y**b)).subs(y,0)
        expected=-1/sp.Rational(2*n*(2*j+1)*d)
        assert sp.expand(lc-expected)==0
        R_W=sp.cancel(R.subs(x,y**(-b)))
        R_L=sp.cancel(R.subs(x,y**(-b)-2*d*y**(-b-2*n-1)))
        assert sp.cancel(R_W+1/(2*n*(2*j+1)*d*y**b))==0
        assert sp.cancel(R_L-1/(2*n*(2*j+1)*d*y**b))==0
        report['global_descent'].append({'n':n,'b':b,'j':j,'exact_J':1,
            'pole_order_y0':b,'leading_pole':str(lc),
            'pole_on_other_zero_fiber_components':False})
    print('PASS smooth-family local/global mate controls; author proof review pending')
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    main()
