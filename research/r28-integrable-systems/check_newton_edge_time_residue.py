#!/usr/bin/env python3
"""Exact scoped replay for R28 packet 05. Not a JC2 proof."""
import sympy as s
from math import gcd

D,i0,j0,di,dj,h=s.symbols("D i0 j0 di dj h", integer=True)

# Symbolic simplification of the edge-order computation.
raw=(D-3)*dj/h + dj/h - 1 - (i0*dj+(j0-1)*di)/h
target=((D-2-i0)*dj-(j0-1)*di)/h - 1
assert s.simplify(raw-target)==0

def edge_order(Dv,p0,p1):
    i0,j0=p0
    i1,j1=p1
    DI=i1-i0
    DJ=j0-j1
    hh=gcd(DI,DJ)
    R=(Dv-2-i0)*DJ-(j0-1)*DI
    return R,hh,s.Rational(R,hh)-1

# Packet-03 control P=x+x^2 y^2, D=4.
# x-infinity: Phi=s^3+Y^2-p s^4, edge (0,2)-(3,0).
assert edge_order(4,(0,2),(3,0))==(1,1,0)
# y-infinity: Phi=X^2+X s^3-p s^4, lower edge (0,2)-(4,0).
assert edge_order(4,(0,2),(4,0))==(0,2,-1)

# Direct residue replay on the resonant edge.
tau,c=s.symbols("tau c", nonzero=True)
p=c**2
ss,X=s.symbols("ss X")
Phi=X**2+X*ss**3-p*ss**4
Phi_X=s.diff(Phi,X)
lead=s.expand(Phi_X.subs({ss:tau,X:c*tau**2}))
# eta=dy/P_x=-s^(D-3) ds/Phi_X in this chart.
eta_coeff=s.limit(-tau**(4-3)/lead*tau,tau,0)
assert s.simplify(eta_coeff+s.Rational(1,2)/c)==0

# Nonresonant x-infinity branch: s=tau^2, Y=c*tau^3.
Y=s.symbols("Y")
Phi2=ss**3+Y**2-p*ss**4
Phi2Y=s.diff(Phi2,Y)
expr=s.simplify((tau**2)**(4-3)*(2*tau)/Phi2Y.subs({ss:tau**2,Y:c*tau**3}))
assert s.limit(expr,tau,0)==1/c

print("PASS R28 Newton-edge time-residue filter")
print("symbolic edge-order identity PASS")
print("P=x+x^2 y^2: x-infinity order 0; y-infinity resonant order -1 with nonzero residue")
