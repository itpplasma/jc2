# Cheap own-engine check (task mechanism step 1): for fixed rational (s,m), treat k as a
# formal variable, build F=Res_t(p-x,q-y) and D=disc_y(F) exactly (own resultant elimination,
# NOT reusing bb8's script), then check that k7(s,m)=54s^3-30sm and k8(s,m)=6s^3-6sm are among
# the roots of D's "extra coincidence" factor (D vanishes identically in x at these k only if
# the fold x-value is a repeated root of f4, i.e. (s,m,k) in E).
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
    t0=time.time()
    F = P.resultant(Q, TT)
    F = Rxy(F)
    print("  F built", time.time()-t0, "deg_y", F.degree(Y))
    Fy = F.polynomial(Y)
    D = Fy.discriminant()
    D = Rxy(D).univariate_polynomial(Rxy['x'].gen()) if False else D
    # D is a polynomial in x over Rk.fraction_field() -- reduce to poly ring in x,k
    Dxk = D.numerator()
    print("  D degree in x:", Dxk.degree())
    # fold x-value
    x0 = -(sN^4 + 2*sN^2*mN)
    # candidate k7, k8
    k7 = 54*sN^3 - 30*sN*mN
    k8 = 6*sN^3 - 6*sN*mN
    k12 = 6*sN^3 + 6*sN*mN
    for name,kval in [("k7",k7),("k8",k8),("k12(id12,control)",k12),("k_generic",k7+QQ(1)/7)]:
        Dsub = Dxk(x=x0, k=QQ(kval))
        print(f"  D(x0,{name}={kval}) = {Dsub}  -> {'ZERO (fold hits node/degenerate)' if Dsub==0 else 'nonzero (generic)'}")
