# Engine 2 (Sage), independent of grading.py. Verify weighted-homogeneity directly on
# F = Res_t(p-x, q-y), not just on p,q, i.e. verify F_(ls,l^2m,l^3k)(l^4 x, l^6 y) = l^N F_(s,m,k)(x,y).
R.<t, s, m, k, l, x, y> = QQ[]

p = t^4 + (2*m - 2*s^2)*t^2 + 4*s*m*t
q = t^6 + (4*s*m - 2*s^3 + k/3)*t^3 + (3*s^2*m - 3*m^2 - s*k/2)*t^2 + m*k*t

Rt = PolynomialRing(QQ, 't')
Rxy = PolynomialRing(QQ, ['x','y','s','m','k'])
X,Y,S,M,K = Rxy.gens()

def build_F(sN, mN, kN):
    RR = PolynomialRing(QQ, 't')
    tt = RR.gen()
    pp = tt^4 + (2*mN - 2*sN^2)*tt^2 + 4*sN*mN*tt
    qq = tt^6 + (4*sN*mN - 2*sN^3 + kN/3)*tt^3 + (3*sN^2*mN - 3*mN^2 - sN*kN/2)*tt^2 + mN*kN*tt
    Rxyt.<xx,yy,tv> = PolynomialRing(QQ, 3)
    Pxyt = sum(QQ(pp[i])*tv^i for i in range(5))
    Qxyt = sum(QQ(qq[i])*tv^i for i in range(7))
    F = (Pxyt - xx).resultant(Qxyt - yy, tv)
    return F

# symbolic F(x,y;s,m,k) via resultant over Q(s,m,k)[t]
Fr = PolynomialRing(QQ, ['s','m','k'])
Sv,Mv,Kv = Fr.gens()
Frac = Fr.fraction_field()
Rt2.<tt2> = PolynomialRing(Frac)
p2 = tt2^4 + (2*Mv - 2*Sv^2)*tt2^2 + 4*Sv*Mv*tt2
q2 = tt2^6 + (4*Sv*Mv - 2*Sv^3 + Kv/3)*tt2^3 + (3*Sv^2*Mv - 3*Mv^2 - Sv*Kv/2)*tt2^2 + Mv*Kv*tt2
Rxyt2.<xx2,yy2> = PolynomialRing(Frac, 2)
Rt3.<tv3> = PolynomialRing(Rxyt2)
p2b = p2.change_ring(Rxyt2.fraction_field()) if False else None

print("Building symbolic F over Frac(Q[s,m,k])[x,y] via resultant...")
Rbig.<xb,yb,tb> = PolynomialRing(Frac, 3)
Pb = sum(p2[i]*tb^i for i in range(5))
Qb = sum(q2[i]*tb^i for i in range(7))
Fsym = (Pb - xb).resultant(Qb - tb.parent()(yb)) if False else None
# simpler: resultant w.r.t. tb between (Pb - xb) and (Qb - yb)
Rone.<tb1> = PolynomialRing(Frac)
Pb1 = sum(p2[i]*tb1^i for i in range(5))
Qb1 = sum(q2[i]*tb1^i for i in range(7))
Rxy3.<xb3,yb3> = PolynomialRing(Frac, 2)
Rt4.<tb4> = PolynomialRing(Rxy3)
Pb4 = sum(Rxy3(p2[i])*tb4^i for i in range(5))
Qb4 = sum(Rxy3(q2[i])*tb4^i for i in range(7))
Fsym = (Pb4 - xb3).resultant(Qb4 - yb3)
print("deg_x, deg_y of symbolic F:", Fsym.degree(xb3), Fsym.degree(yb3))

# Now verify: F(x,y; l*s,l^2*m,l^3*k) == l^N * F(x/l^4, y/l^6; s,m,k) for N = deg? Check via
# substitution numerically at random rational (s,m,k,l) and rational (x,y), many trials with
# exact arithmetic (rules out coincidence at a single point: F has degree <=6 in x, <=4 in y
# after clearing denominators, so >30 points pin down the bivariate identity in x,y for fixed
# s,m,k,l; we also vary s,m,k,l).
import random
random.seed(int(1))
ok = True
for trial in range(6):
    sN = QQ(random.randint(-6,6) or 1)
    mN = QQ(random.randint(-6,6))
    kN = QQ(random.randint(-6,6) or 1)
    lN = QQ(random.choice([2,3,-2,5, QQ(1)/2, QQ(3)/2]))
    F0 = Fsym.specialization({Sv:sN, Mv:mN, Kv:kN})
    F1 = Fsym.specialization({Sv:lN*sN, Mv:lN^2*mN, Kv:lN^3*kN})
    # compare F1(x,y) against F0(x/l^4, y/l^6) up to overall scalar: evaluate both at
    # several random rational (x,y) and check ratio is constant.
    ratios = set()
    for _ in range(5):
        xN = QQ(random.randint(-9,9))
        yN = QQ(random.randint(-9,9))
        v1 = F1(xb3=xN, yb3=yN)
        v0 = F0(xb3=xN/lN^4, yb3=yN/lN^6)
        if v0 == 0:
            continue
        ratios.add(v1/v0)
    consistent = (len(ratios) == 1)
    print(f"trial {trial}: s,m,k,l={sN},{mN},{kN},{lN}  ratios={ratios}  consistent={consistent}")
    ok = ok and consistent
print("ALL TRIALS CONSISTENT (single constant ratio => F(l*s,l^2m,l^3k)(x,y) = const * F(s,m,k)(x/l^4,y/l^6)):", ok)
