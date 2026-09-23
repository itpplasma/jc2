# Engine 1 (Sage/Singular): x-discriminant of the monic-in-y quartic F=F1*F2 along a
# rational parametrisation of each genuine Delta component; LC exceptional set in t.
# usage: sage lc_sage.sage COMP   with COMP in {mt, n1, n2}
import sys
from sage.all import *
comp = sys.argv[1]
R = PolynomialRing(QQ, 't,x,y'); t,x,y = R.gens()
if comp == 'mt':   b, e0 = -t**2 - QQ(4)/3, t**3/2          # (3b+4)^3+108e0^2=0
elif comp == 'n1': b, e0 = -1 - t**2, -t*(1+t**2)/2          # b^3+b^2+4e0^2=0
elif comp == 'n2': b, e0 = -2 - 2*t**2, -t*(1+t**2)          # b^3+2b^2+8e0^2=0
c1 = 1 + QQ(3)/2*b
cmp = {'mt': 27*b**3+108*b**2+144*b+64+108*e0**2, 'n1': b**3+b**2+4*e0**2,
       'n2': b**3+2*b**2+8*e0**2}[comp]
print("param on component:", cmp == 0)
F1 = y**2 - x*(x+1)**2
F2 = (y-e0)**2 - (x-b)*(x-b+c1)**2
F = F1*F2
S = PolynomialRing(QQ, 'y', ) ; 
D = F.polynomial(y).discriminant()   # element of Q[t,x]
D = R(D)
print("deg_x D =", D.degree(x), " lc_x D =", D.polynomial(x).leading_coefficient().factor())
fa = D.factor()
content = fa.unit(); facs = []
for (p, m) in fa:
    if p.degree(x) == 0: print("t-content factor:", p, "^", m)
    else: facs.append((p, m)); print("x-factor: deg_x", p.degree(x), "mult", m, ":", p)
Q = prod(p for (p, m) in facs)
k = Q.degree(x)
print("generic distinct-root count k =", k, "; deg_x D =", D.degree(x))
Qx = Q.polynomial(x)
dq = Qx.discriminant(); lq = Qx.leading_coefficient()
bad = R(dq)*R(lq)*R(D.polynomial(x).leading_coefficient())
for (p, m) in fa:
    if p.degree(x) == 0: bad *= p
bad = bad.polynomial(t) if False else bad
bt = PolynomialRing(QQ,'T')(bad.univariate_polynomial()) if bad.degree(x)==0 else None
print("exceptional polynomial in t (squarefree factors):")
E = []
for (p, m) in bt.factor():
    print("   ", p, "  deg", p.degree())
    E.append(p)
T = bt.parent().gen()
# translate each exceptional t-factor into (b,e0) and test the control loci
Rt = PolynomialRing(QQ,'T'); 
bT = Rt(str(b).replace('t','T')); eT = Rt(str(e0).replace('t','T'))
for p in E:
    Kf = NumberField(p, 'r') if p.degree() > 1 else QQ
    r = Kf.gen() if p.degree() > 1 else -p[0]/p[1]
    bv, ev = bT(r), eT(r)
    tags = []
    if bv == -QQ(2)/3: tags.append("b=-2/3")
    if bv in (0,-1,-2): tags.append("b=%s"%bv)
    if ev == 0: tags.append("e0=0")
    if bv == -QQ(4)/3 and ev == 0: tags.append("ORDER-4 PT")
    if 27*ev**2 in (-1,-2): tags.append("27e0^2=%s"%(27*ev**2))
    if bv**3+4*bv**2+4*bv+4*ev**2 == 0: tags.append("C2 thru v1")
    if bv**3+2*bv**2+bv-ev**2 == 0: tags.append("C1 thru v2")
    for nm, g in (('mt',27*bv**3+108*bv**2+144*bv+64+108*ev**2),('n1',bv**3+bv**2+4*ev**2),('n2',bv**3+2*bv**2+8*ev**2)):
        if nm != comp and g == 0: tags.append("on "+nm)
    print("  t-root of", p, ": b =", bv if p.degree()==1 else bv.minpoly(), "| tags:", tags)
# check Delta_N3 at a generic t: which N3 Delta factors vanish identically
dl = {'b':b,'b+1':b+1,'b+2':b+2,'3b+2':3*b+2,'v1':b**3+4*b**2+4*b+4*e0**2,'n1':b**3+b**2+4*e0**2,
      'v2':b**3+2*b**2+b-e0**2,'n2':b**3+2*b**2+8*e0**2,'mt':27*b**3+108*b**2+144*b+64+108*e0**2}
print("N3 Delta factors identically zero on this component:", [k2 for k2,v in dl.items() if v==0])
