import sys, time
from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
a3val = QQ(sys.argv[1])
a5val = -3*a3val/10
a1val = 70-6*a3val
R = PolynomialRing(QQ,'t'); t = R.gen()
p = t**4+4*t
q = t**14+14*t**11+70*t**8+140*t**5+70*t**2 \
    + a5val*(t**10+10*t**7+30*t**4+20*t) \
    + a3val*(t**6+6*t**3+6) \
    + a1val*t**2
print("=== a3=%s a5=%s a1=%s ===" % (a3val,a5val,a1val))
pp,qp = p.derivative(), q.derivative()
g = gcd(pp,qp)
print("gcd(p',q') factor:", g.factor(), " (bad locus)")
K.<z> = QQ.extension(t**2-t+1)  # z = -zeta root
# birationality: deg_T gcd(p(T)-p(t), q(T)-q(t)) should be 1
S = PolynomialRing(R,'T'); T = S.gen()
gg = gcd(p(T)-p, q(T)-q)
print("deg_T birational gcd:", gg.degree(T), gg)
# cusp order at each root of g (method 1: local orders via valuation in z)
for zval,label in [(z,'z1'), (1-z,'z2')]:
    # ord of (t-zval) in X(t)-X(z): use Taylor via derivative vanishing count
    pass
print("cusp order check via Taylor expansion at each bad point:")
Rz = PolynomialRing(K,'s')
s = Rz.gen()
for zval,label in [(z,'root1'), (1-z,'root2')]:
    pz = p(zval+s)
    qz = q(zval+s)
    pz = pz - pz(0)
    qz = qz - qz(0)
    ordX = min(k for k in range(pz.degree()+1) if pz[k]!=0)
    print(label, "ord(X-X0) =", ordX)
    # find c so that ord(Y-cX) is maximal (>ordX)
    cX = pz.shift(0)
    lcX = pz[ordX]
    # take leading term coefficient match: Y = qz, find c = leading coeff ratio at ordX
    lcY_at_ordX = qz[ordX]
    c = lcY_at_ordX/lcX
    resid = qz - c*pz
    ordY = min([k for k in range(resid.degree()+1) if resid[k]!=0] or [None])
    print(label, "  c=",c," ord(Y-cX)=",ordY)

# discriminant pattern (method 2, x-projection)
S2 = PolynomialRing(QQ,['x','y']); x,y = S2.gens()
Rt = PolynomialRing(S2,'Tt'); Tt = Rt.gen()
F = S2((p(Tt)-x).resultant(q(Tt)-y))
Dx = PolynomialRing(QQ,'x')(F.discriminant(y).univariate_polynomial())
print("x-disc deg", Dx.degree(), "pattern", [(f.degree(),e) for f,e in Dx.factor()])
Dy = PolynomialRing(QQ,'y')(F.discriminant(x).univariate_polynomial())
print("y-disc deg", Dy.degree(), "pattern", [(f.degree(),e) for f,e in Dy.factor()])

t0=time.time()
lc = F.polynomial(y).leading_coefficient(); Fn = S2(F*QQ(1)/lc)
bm = braid_monodromy(Fn)[0]
print("x-proj braid_monodromy time %.1f s, %d braids, sum expsum=%s" % (time.time()-t0, len(bm), sum(b.exponent_sum() for b in bm)))
G = fundamental_group_from_braid_mon(bm)
G2 = G.simplified()
print("x-proj G simplified:", G2, " abelian_invariants:", G2.abelian_invariants())
