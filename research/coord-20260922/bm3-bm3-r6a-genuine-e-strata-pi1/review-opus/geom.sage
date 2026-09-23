# Reviewer oracle: singular points of the parametrized curve t->(p,q) directly from the
# parametrization (no resultant/discriminant in x), at an id7 point, id8 point, off-E point.
import sys
def fam(sN,mN,kN):
    R.<t> = QQ[]
    pp = 4*(t^2 - sN*t + mN)*(t + sN)
    qp = (t^2 - sN*t + mN)*(6*t^3 + 6*sN*t^2 + (6*sN^2 - 6*mN)*t + kN)
    return pp.integral(), qp.integral()
for (name,s,m,k) in [("id7 c=1",1,1,24),("id8 c=1",1,1,0),("offE",1,1,25),("id7 c=3",1,3,54-90),("id7 l=2",2,4,192)]:
    p,q = fam(QQ(s),QQ(m),QQ(k))
    S.<a,b> = QQ[]
    P = p(a)-p(b); Q = q(a)-q(b)
    dP = S(P/(a-b)) if (a-b).divides(P) else None
    dQ = S((Q)/(a-b))
    I = S.ideal([dP,dQ])
    # remove diagonal (a=b solutions are cusp points where p'=q'=0)
    J = I.saturation(S.ideal([a-b]))[0]
    print("==",name," dim",J.dimension()," deg",J.vector_space_dimension())
    # pairs -> points
    for comp,_ in J.primary_decomposition_complete() if False else []: pass
    # numeric pairs
    V = J.variety(QQbar)
    pts = {}
    for v in V:
        x0 = p(v[a]); y0 = q(v[a])
        key = (CC(x0).real().n(30), CC(x0).imag().n(30), CC(y0).real().n(30))
        pts.setdefault((round(CC(x0).real(),6),round(CC(x0).imag(),6),round(CC(y0).real(),6),round(CC(y0).imag(),6)),set()).update({v[a],v[b]})
    for kk,vv in pts.items():
        print("  point",kk," branches(t)",sorted([ (round(CC(z).real(),5),round(CC(z).imag(),5)) for z in vv]))
    print("  fold t=-s: p'(-s)=",p.derivative()(-s)," point",(p(-s),q(-s)))
    R.<t> = QQ[]
    print("  cusp params", (t^2-s*t+m).roots(QQbar,multiplicities=False))
