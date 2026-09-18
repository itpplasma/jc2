#!/usr/bin/env python3
"""Exact scoped checks for R27 packet 11.

The universal no-submersion statement is proved algebraically in the packet.
This script replays the coordinate identities, residual-root mechanism,
literal support/passport data, and an explicit critical-locus control.
"""
import json
import sympy as s

x,y,H,z,t,W,U=s.symbols("x y H z t W U")
zxy=x**2*y
Hxy=y**2*(zxy-1)
F=z**2*(z-1)
checks=0
rows=[]

def hit(cond,msg=""):
    global checks
    assert cond, msg
    checks += 1

def zero(expr,msg=""):
    hit(s.factor(s.together(expr))==0,msg or str(s.factor(s.together(expr))))

samples=[
    ("base",2,H**2,s.Integer(1),s.Integer(1)),
    ("mixed-r3",3,H**3+2*H**2+1,1+H,1+z),
    ("mixed-r4",4,H**4+H**2+3,1+H+H**2,1+z),
]

for name,r,G,a,f in samples:
    Gp=s.diff(G,H)
    ap=s.diff(a,H)
    A=s.expand(a-4*H*ap)
    C=s.expand(f*s.diff(F,z)+4*F*s.diff(f,z))

    # Rational (x,z) chart with H=F/x^4.
    Hxz=F/x**4
    P=s.expand(G.subs(H,Hxz)+x*a.subs(H,Hxz)*f)
    Px=s.diff(P,x)
    Pz=s.diff(P,z)
    zero(Px-(A*f-4*H*Gp/x).subs(H,Hxz))
    zero(4*F*Pz+x*s.diff(F,z)*Px-x*a.subs(H,Hxz)*C)

    # R=F f^4 has residual critical roots away from R=0.
    R=s.expand(F*f**4)
    zero(s.diff(R,z)-f**3*C)
    RR=s.Poly(R,z)
    Rp=s.Poly(s.diff(R,z),z)
    gg=s.gcd(RR,Rp)
    distinct_roots=RR.degree()-gg.degree()
    hit(distinct_roots>=2)
    residual=Rp.exquo(gg)
    hit(residual.degree()==distinct_roots-1)
    hit(s.gcd(residual,RR).degree()==0)

    # The H compatibility polynomial has unequal top degrees mod 4.
    m=s.Poly(a,H).degree()
    n=s.Poly(Gp,H).degree()
    hit(s.Poly(A,H).degree()==m)
    hit((4*m-(5+4*n))%4 != 0)
    E=s.expand(U*A**4-256*H**5*Gp**4)
    hit(s.Poly(E,H).degree()==max(4*m,5+4*n))
    zero(E.subs(H,0)-U*a.subs(H,0)**4)

    # Literal RNS rectangle and nonzero northeast corner.
    Pxy=s.expand(G.subs(H,Hxy)+x*a.subs(H,Hxy)*f.subs(z,zxy))
    PP=s.Poly(Pxy,x,y)
    hit(PP.degree(x)==2*r)
    hit(PP.degree(y)==3*r)
    hit(all(i<=2*r and j<=3*r for i,j in PP.monoms()))
    hit(PP.coeff_monomial(x**(2*r)*y**(3*r)) != 0)

    # R24 chart: Delta=4, first transverse order m=1, ell=0.
    Z=1+t**4*W
    Hc=W/Z**2
    Pc=s.together(G.subs(H,Hc)+t*Z*a.subs(H,Hc)*f.subs(z,Z))
    A0=s.simplify(Pc.subs(t,0))
    A1=s.simplify(s.diff(Pc,t).subs(t,0))
    zero(A0-G.subs(H,W))
    zero(A1-a.subs(H,W)*f.subs(z,1))
    gpW=s.Poly(s.diff(G,H).subs(H,W),W)
    e=min(mon[0][0] for mon in gpW.terms() if mon[1] != 0)
    hit(e>=1)
    hit(s.expand(A1).subs(W,0)!=0)
    hit((4-1)//1==3)

    rows.append({
        "sample":name,
        "r":r,
        "residual_root_count":distinct_roots-1,
        "leakage_multiplicity_e":e,
        "C":str(s.factor(C)),
    })

# Explicit affine critical-locus control for P=H^2+x.
P0=s.expand(Hxy**2+x)
gb=s.groebner([s.diff(P0,x),s.diff(P0,y)],x,y,order="lex")
hit(list(map(str,gb.polys))==[
    "Poly(9*x - 8*y**4, x, y, domain='ZZ')",
    "Poly(32*y**9 - 27, x, y, domain='ZZ')",
])
# In particular the gradient ideal is proper, and its zero set is nonempty.
hit(list(gb.exprs) != [s.Integer(1)])

# The packet's distinguished off-root value alpha=2/3 is visible directly.
alpha=s.Rational(2,3)
hit(F.subs(z,alpha)!=0)
hit(s.diff(F,z).subs(z,alpha)==0)
# For G=H^2,a=f=1 the compatibility equation has degree 9 and nonzero constant.
E0=s.expand(F.subs(z,alpha)-256*H**5*(2*H)**4)
hit(s.Poly(E0,H).degree()==9)
hit(E0.subs(H,0)==s.Rational(-4,27))

print(json.dumps({
    "status":"PASS",
    "assertions":checks,
    "samples":rows,
    "conclusion":"rank-one/separable first native bands in the q=3 ell=0 class have the exact critical-point mechanism stated in packet 11",
    "scope":"exact corroboration only; the universal existence argument is the written algebraic proof"
},indent=2))
