#!/usr/bin/env python3
"""Exact jet-gauge checks, with direct and matrix oracles. Not a JC2 proof."""
import json
from math import comb
import sympy as s
x,y,u,v=s.symbols('x y u v')
checks=0

def zero(expr):
    global checks
    assert s.cancel(s.expand(expr))==0, s.factor(expr)
    checks+=1

def trunc(expr,N):
    return s.Add(*(c*u**i*v**j for (i,j),c in s.Poly(s.expand(expr),u,v).terms() if i+j<=N))

def check_pair(P,Q,N,vel):
    J=s.Matrix([[s.diff(P,x),s.diff(P,y)],[s.diff(Q,x),s.diff(Q,y)]])
    kap=s.factor(J.det()); assert not kap.free_symbols and kap!=0
    E=J.inv(); V=E*s.Matrix(vel)
    eta=[s.expand(f.subs({x:x+u,y:y+v},simultaneous=True)-f) for f in (P,Q)]
    dV=[s.expand(a.subs({x:x+u,y:y+v},simultaneous=True)-a) for a in V]
    def connection(f):
        return V[0]*s.diff(f,x)+V[1]*s.diff(f,y)+dV[0]*s.diff(f,u)+dV[1]*s.diff(f,v)
    for e in eta: zero(connection(e))
    mons=[(i,k-i) for k in range(1,N+1) for i in range(k,-1,-1)]
    basis=[u**i*v**j for i,j in mons]
    horizontal=[trunc(eta[0]**i*eta[1]**j,N) for i,j in mons]
    T=s.Matrix([[s.expand(h).coeff(u,i).coeff(v,j) for i,j in mons] for h in horizontal])
    for h in horizontal: zero(trunc(connection(h),N))
    # Independent finite matrix connection on native monomials.
    K=s.Matrix([[trunc(dV[0]*s.diff(b,u)+dV[1]*s.diff(b,v),N).coeff(u,i).coeff(v,j)
                 for i,j in mons] for b in basis])
    DT=T.applyfunc(lambda f:V[0]*s.diff(f,x)+V[1]*s.diff(f,y))
    Z=DT+T*K
    for entry in Z:zero(entry)
    # At multiple exact native points, verify the determinant by matrix algebra.
    for point in ((0,0),(1,-1),(2,1)):
        Tp=T.subs(dict(zip((x,y),point)))
        zero(Tp.det()-kap**comb(N+2,3))
        zero((Tp*Tp.inv()-s.eye(Tp.rows)).norm())
    # First variation identity is exact, not a sampled assertion.
    DV=V.jacobian([x,y]); DE=E.applyfunc(lambda f:V[0]*s.diff(f,x)+V[1]*s.diff(f,y))
    for entry in DE-DV*E:zero(entry)
    return {'jet_order':N,'jet_dimension':len(mons),'jacobian':str(kap)}

cases=[]
for P,Q in ((x,y),(x+y**2,y),(x+y**2,2*y+(x+y**2)**2)):
    for N in (1,2,3):
        cases.append(check_pair(P,Q,N,(s.Integer(2),s.Integer(-1))))
# A rational Keller control: all-order local rectification does not give completeness.
H=x*y; P=x+x**3*y**2; Q=y/(1+x**2*y**2)
zero(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)-1)
zero(-s.diff(P,y)*s.diff(H,x)+s.diff(P,x)*s.diff(H,y)-P)
p,h,t=s.symbols('p h t')
Xt=p/(1+(h+p*t)**2); Yt=(h+p*t)*(1+(h+p*t)**2)/p
zero(Xt+Xt**3*Yt**2-p)
zero(Yt/(1+Xt**2*Yt**2)-(h/p+t))
zero(s.diff(Xt,t)+2*Xt**3*Yt)
zero(s.diff(Yt,t)-(1+3*Xt**2*Yt**2))
print(json.dumps({'status':'PASS','assertions':checks,'cases':cases,'scope':'finite exact corroboration; all-order claim proved in packet'},indent=2))
