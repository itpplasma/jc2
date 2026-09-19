#!/usr/bin/env python3
"""Exact controls for an all-degree smooth retained-chart family.
The mathematical proof is in capacity-saturation-family-20260919.md.
"""
from __future__ import annotations
import json
import sympy as sp
x,y,t,v,sigma,X,s,z=sp.symbols('x y t v sigma X s z')

def family(n, d=sp.Integer(1)):
    W=x*y**(2*n)-1
    return sp.expand(y**(2*n+2)*W**2+2*d*y*W)

def primary(P,D):
    phi=sp.expand(sigma**D*P.subs({x:X/sigma,y:1/sigma},simultaneous=True))
    f=sp.diff(phi,X)
    g=sp.expand(D*phi-sigma*sp.diff(phi,sigma)-X*f)
    return sp.factor(sp.resultant(f,g,X))

def main():
    rows=[]
    for n in [1,2,3,5]:
        d=sp.Integer(2)
        P=family(n,d)
        px,py=sp.diff(P,x),sp.diff(P,y)
        N,D=6*n+2,6*n+4
        assert sp.Poly(P,x,y).degree_list()==(2,N)
        assert sp.Poly(P,x,y).total_degree()==D
        assert py.subs(y,0)==-2*d
        center=y**(-2*n)-d*y**(-4*n-1)
        assert sp.cancel(P.subs(x,center)+d**2*y**(-2*n))==0
        assert sp.cancel(py.subs(x,center)-2*n*d**2*y**(-2*n-1))==0
        K=(3*n+1)*x*y**(4*n+1)-(n+1)*y**(2*n+1)-n*d
        assert sp.expand(y**(4*n+2)*py-K*px-2*n*d**2*y**(2*n+1))==0
        R=sp.cancel((py+2*d)**2/y**(2*n+1))
        assert sp.denom(R)==1
        A=-R*K/(8*n*d**4)
        B=R*y**(4*n+2)/(8*n*d**4)-(py+4*d)/(4*d**2)
        assert sp.expand(A*px+B*py)==1
        xx=t**(2*n)-d*t**(4*n+1)+t**(3*n+1)*v
        yy=t**-1
        pull=sp.expand(P.subs({x:xx,y:yy},simultaneous=True))
        assert pull==v**2-d**2*t**(2*n)
        det=sp.diff(xx,t)*sp.diff(yy,v)-sp.diff(xx,v)*sp.diff(yy,t)
        assert sp.expand(det-t**(3*n-1))==0
        res=primary(P,D)
        assert sp.expand(res-8*n*d**2*sigma**(8*n+4))==0
        I=8*n+4
        Bextra=(D-1)**2-I-N*(N-1)
        assert Bextra==10*n+3
        assert Bextra==(N-1)+2*(n+1)+2*n
        assert (3*n)%(2*n)!=0
        rows.append({'n':n,'rectangle':[2,N],'u_plus_v':3*n+2,
                     'primary_order':I,'attained_B_extra':Bextra,
                     'gradient_bezout':True,'mate_resonance':False})
    # Direct opposite-chart resultants independently verify the small cases.
    for n in [1,2]:
        P=family(n)
        Psi=sp.expand(s**2*P.subs(x,1/s))
        H=sp.expand(2*Psi-s*sp.diff(Psi,s))
        By=sp.diff(Psi,y)
        res=sp.Poly(sp.resultant(H,By,y),s)
        order=min(m[0] for m,c in res.terms())
        assert order==10*n+3
    print('PASS capacity saturation family controls; author review pending')
    print(json.dumps({'family_controls':rows,'direct_opposite_resultants':2},indent=2))

if __name__=='__main__':
    main()
