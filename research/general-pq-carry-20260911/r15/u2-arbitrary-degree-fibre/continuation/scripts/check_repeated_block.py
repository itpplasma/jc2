#!/usr/bin/env python3
"""Pre-execution prediction: arbitrary repeated-block critical points.

For P=y*(yL(xy)-1)^r+D(x), put A=(r+1)L+r*z*L', B=L+z*L'.
On the original rational critical curve y=1/A, x=z*A, P_y=0 and
P_x=D'(zA)+(-1)^(r-1)*r^r*B^(r-1)*L'/A^(r+2).
The cleared polynomial has strictly more roots with multiplicity than
those excluded by A=0; a common root is exactly a repeated root of L,
with multiplicity r*(multiplicity(L)-1). L constant is an intentional
Keller control. Any failure invalidates the corresponding algebraic claim.
"""
from __future__ import annotations
import hashlib,json,platform
from pathlib import Path
import sympy as s
x,y,z=s.symbols('x y z')
counts={}
def zero(q,c):
    r=s.cancel(q)
    if r!=0: raise AssertionError((c,r))
    counts[c]=counts.get(c,0)+1
def yes(b,c):
    if not b: raise AssertionError(c)
    counts[c]=counts.get(c,0)+1
Ls=[z-1,(z-1)**2,(z-1)*(z+2),(z-1)**2*(z+2)]
Ds=[x, x*x+2*x, x**3-x+1]
for r in range(2,6):
    for L in Ls:
        A=s.expand((r+1)*L+r*z*s.diff(L,z))
        B=s.expand(L+z*s.diff(L,z))
        x0=z*A; y0=1/A
        native=y*(y*L.subs(z,x*y)-1)**r
        # Native derivatives before chart substitution supply an independent oracle.
        Py=native.diff(y).subs(x,z/y).subs(y,y0)
        Px=native.diff(x).subs(x,z/y).subs(y,y0)
        expect=(-1)**(r-1)*r**r*B**(r-1)*L.diff(z)/A**(r+2)
        zero(Py,'native_critical_y')
        zero(Px-expect,'native_critical_x')
        zero(x0*y0-z,'original_chart_identity')
        for D in Ds:
            C=s.Poly(s.expand(A**(r+2)*D.diff(x).subs(x,x0)
                            +(-1)**(r-1)*r**r*B**(r-1)*L.diff(z)),z)
            l=s.degree(L,z); n=s.degree(D.diff(x),x)
            yes(C.degree()==(r+2)*l+(l+1)*n,'cleared_polynomial_degree')
            repeated=s.gcd(s.Poly(L,z),s.Poly(L.diff(z),z)).monic()
            # A sufficiently large power retains all possible C multiplicities.
            common=s.gcd(C,s.Poly(A,z)**(C.degree()+1)).monic()
            yes(common==repeated**r,'exact_forbidden_root_multiplicity')
            allowed=s.div(C,common)[0]
            yes(allowed.degree()>0,'admissible_critical_root_exists')
            yes(s.gcd(allowed,s.Poly(A,z)).degree()==0,'admissible_denominator_guard')
# Lambda=0 / D constant: the whole H=1 curve is critical, all r>=2.
for r in range(2,6):
    L=(z-1)**2*(z+2)
    native=y*(y*L.subs(z,x*y)-1)**r
    yc=1/L
    zero(native.diff(x).subs(x,z/y).subs(y,yc),'constant_potential_curve')
    zero(native.diff(y).subs(x,z/y).subs(y,yc),'constant_potential_curve')
# L constant is excluded on purpose: explicit triangular automorphism.
U,V=s.symbols('U V')
for r in range(2,6):
    P=y*(2*y-1)**r+3*x
    Q=y
    zero(P.diff(x)*Q.diff(y)-P.diff(y)*Q.diff(x)-3,'constant_L_Keller_control')
    IA=(U-V*(2*V-1)**r)/3; IB=V
    zero(IA.subs({U:P,V:Q},simultaneous=True)-x,'four_inverse_controls')
    zero(IB.subs({U:P,V:Q},simultaneous=True)-y,'four_inverse_controls')
    zero(P.subs({x:IA,y:IB},simultaneous=True)-U,'four_inverse_controls')
    zero(Q.subs({x:IA,y:IB},simultaneous=True)-V,'four_inverse_controls')
out={'status':'PASS','assertions':sum(counts.values()),'categories':counts,
     'python':platform.python_version(),'sympy':s.__version__,
     'scope':'finite exact regressions; unbounded multiplicity argument is separately written',
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
base=Path(__file__).resolve().parent.parent
(base/'repeated-block-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
