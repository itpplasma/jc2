# x0 (fold value) is ALWAYS a simple root of D(x,k) (lin | D identically). id7/id8 membership
# means x0 is ALSO a root of f4, so the multiplicity of x0 as a root of D(x,k) jumps from 1
# (generic k) to >=3 (f4^2 contributes) exactly at k=k7(s,m) resp k=k8(s,m). Check the
# multiplicity via D and dD/dx at x0, own engine, own from-scratch elimination.
import time
for (sN, mN) in [(QQ(1), QQ(3)), (QQ(2), QQ(-1))]:
    print("=== s,m =", sN, mN)
    Rk = PolynomialRing(QQ, 'k')
    k = Rk.gen()
    Rt = PolynomialRing(Rk.fraction_field(), 't')
    t = Rt.gen()
    pp = 4*(t^2 - sN*t + mN)*(t + sN)
    qp = (t^2 - sN*t + mN)*(6*t^3 + 6*sN*t^2 + (6*sN^2 - 6*mN)*t + k)
    p = pp.integral(); q = qp.integral()
    Rxy = PolynomialRing(Rk.fraction_field(), ['x','y'])
    X,Y = Rxy.gens()
    Rxyt = PolynomialRing(Rk.fraction_field(), ['x','y','t'])
    XX,YY,TT = Rxyt.gens()
    P = sum(p[i]*TT^i for i in range(5)) - XX
    Q = sum(q[i]*TT^i for i in range(7)) - YY
    F = Rxy(P.resultant(Q, TT))
    Fy = F.polynomial(Y)
    D = Fy.discriminant().numerator()   # poly in x over QQ[k]
    Rxk = PolynomialRing(QQ, ['x','k'])
    Dxk = Rxk(D)
    x0 = -(sN^4 + 2*sN^2*mN)
    dDdx = Dxk.derivative(Rxk.gen(0))
    d2Ddx = dDdx.derivative(Rxk.gen(0))
    k7 = 54*sN^3 - 30*sN*mN
    k8 = 6*sN^3 - 6*sN*mN
    k12 = 6*sN^3 + 6*sN*mN
    for name,kval in [("k7",k7),("k8",k8),("k12(control,should ALSO jump: id12 too is on E)",k12),
                       ("generic(control, should NOT jump)", k7+QQ(1)/7)]:
        kv = QQ(kval)
        v0 = Dxk(x=x0,k=kv); v1 = dDdx(x=x0,k=kv); v2 = d2Ddx(x=x0,k=kv)
        print(f"  {name}: k={kv}  D={v0}  D'={v1}  D''={v2}  mult>= {1 if v0==0 else 0}{'+ (D\'=0)' if v0==0 and v1==0 else ''}")
