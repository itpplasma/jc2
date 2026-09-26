import time
t0=time.time()
s0,m0 = QQ(2),QQ(-1)
k0 = 6*s0^3+6*s0*m0  # on id12=0
print("k0=",k0,"check id12:",6*s0^3+6*s0*m0-k0)
print("s:",s0," m:",m0," s^2-4m:",s0^2-4*m0," 2s^2+m:",2*s0^2+m0)

Rt.<t> = QQ[]
p = t^4 + (2*m0-2*s0^2)*t^2 + 4*s0*m0*t
q = t^6 + (4*s0*m0-2*s0^3+k0/3)*t^3 + (3*s0^2*m0-3*m0^2-s0*k0/2)*t^2 + m0*k0*t

Rxy.<x,y> = QQ[]
Rtxy = PolynomialRing(Rxy,'t')
tt = Rtxy.gen()
Rp = Rtxy(p) - x
Rq = Rtxy(q) - y
F = Rp.resultant(Rq)
print("F=",F)

Rx.<xx> = QQ[]
Ry = PolynomialRing(Rx,'y')
D = Rx(Ry(F).discriminant())
print("D factor:", D.factor())
print("deg_x D:", D.degree())

from sage.schemes.curves.zariski_vankampen import fundamental_group
G1 = fundamental_group(F, projective=False)
print("Engine A pres:", G1, "ngens", len(G1.gens()), "nrels", len(G1.relations()))

c = QQ(5)/QQ(3)
Fsh = F.subs(y = y + c*x)
G2 = fundamental_group(Fsh, projective=False)
print("Engine B pres:", G2, "ngens", len(G2.gens()), "nrels", len(G2.relations()))
print("time:", time.time()-t0)
