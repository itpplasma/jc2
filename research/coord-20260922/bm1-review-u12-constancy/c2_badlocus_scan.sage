# Third test of the U12 bad locus: full scan of (s,m) in F_p^2 using the trace-Hankel D
# (c1), specialised pointwise; count degree and distinct roots by gcd(D, D'), compare
# with the 9 predicted curves. Also exact rational sample tests.
R.<s,m,x> = PolynomialRing(QQ)
D = load('D_trace.sobj')
curves = [s, m, s^2-4*m, 81*m-8*s^2, 2*s^2+m, 3*m-4*s^2, 32*s^2+m, 3*s^2+4*m, 12*s^2+m]
def pattern(Dx):
    if Dx == 0: return (None, 0)
    sq = Dx // Dx.gcd(Dx.derivative())
    return (Dx.degree(), sq.degree())
# exact: all 9 curves are genuinely bad at a random rational point on each
import random
random.seed(int(20260923))
Px = PolynomialRing(QQ, 'X'); X = Px.gen()
def at(sv, mv):
    return Px(D.subs(s=sv, m=mv).polynomial(x).change_ring(QQ)(X)) if D.subs(s=sv,m=mv) != 0 else Px(0)
cvals = {s: None, m: 0, s^2-4*m: 1/4, 81*m-8*s^2: 8/81, 2*s^2+m: -2, 3*m-4*s^2: 4/3,
         32*s^2+m: -32, 3*s^2+4*m: -3/4, 12*s^2+m: -12}
for cv, c in cvals.items():
    sv = QQ(ZZ(random.randint(1, 9)))/ZZ(random.randint(1, 7))
    if c is None: pt = (0, QQ(ZZ(random.randint(1, 9))))
    else: pt = (sv, c*sv^2)
    print("on", cv, pt, "pattern", pattern(at(*pt)))
good = 0; tot = 0
for i in range(40):
    sv = QQ(ZZ(random.randint(-30, 30)))/ZZ(random.randint(1, 11)); mv = QQ(ZZ(random.randint(-30, 30)))/ZZ(random.randint(1, 11))
    if prod(cc.subs(s=sv, m=mv) for cc in curves) == 0: continue
    tot += 1; good += (pattern(at(sv, mv)) == (13, 6))
print("random off-curve rational points with pattern (13,6):", good, "/", tot)
for pt in [(1,1),(2,-1),(3,-2),(1,2)]:
    print("sample", pt, "curve values", [cc.subs(s=pt[0], m=pt[1]) for cc in curves], "pattern", pattern(at(*pt)))
# finite-field full scan
for pr in [101, 103]:
    K = GF(pr); Rk = PolynomialRing(K, 'z'); z = Rk.gen()
    Rsm = PolynomialRing(K, 'S,M'); S, M = Rsm.gens()
    Q2 = PolynomialRing(QQ, 'S,M')
    tok = lambda g: Rsm({e: K(v) for e, v in Q2(g).dict().items()})
    coeffs = [tok(c(Q2.0, Q2.1)) for c in D.polynomial(x).list()]
    curvesk = [tok(cc(Q2.0, Q2.1, 0)) for cc in curves]
    mism = []
    nbad = 0
    for a in K:
        for b in K:
            Dx = Rk([c(a, b) for c in coeffs])
            obs_bad = pattern(Dx) != (13, 6)
            pred_bad = any(cc(a, b) == 0 for cc in curvesk)
            nbad += obs_bad
            if obs_bad != pred_bad: mism.append((a, b, pattern(Dx)))
    print("p =", pr, "observed bad points", nbad, "mismatches with 9-curve prediction", len(mism), mism[:10])
