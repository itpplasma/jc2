# Control: birational (4,10) curves with a finite (2,2e-1) branch and j=1 (a1 != 0),
# e=5,7,9, i.e. curve existence alone cannot exclude the generic cell.
# Uses the reviewed C410 oracle library (deck involution + infinity reversion).
# Usage: cd this dir; timeout 120 sage control_curves.sage
load('../bl3-review-c410-cusp-ceiling/oracle_lib.sage')
set_random_seed(20260923)
prec = 26
pd = {2: 1, 3: 1, 4: 1}
tt, sig = involution(pd, QQ, prec)
C = PolynomialRing(QQ, ['c%d' % k for k in range(1, 10)])
cs = C.gens()
S.<u> = PowerSeriesRing(C, default_prec=prec)
pp = sig.prec(); sigC = S([C(sig[i]) for i in range(pp)]).add_bigoh(pp)
qser = lambda T: T^10 + sum(cs[k-1]*T^k for k in range(1, 10))
diff = (qser(u.add_bigoh(prec)) - qser(sigC)).add_bigoh(prec)
for e in (5, 7, 9):
    N = 2*e - 1
    eqs = [diff[i] for i in range(1, N)]
    M = matrix(QQ, [[eq.monomial_coefficient(g) for g in cs] for eq in eqs])
    rhs = vector(QQ, [-eq.constant_coefficient() for eq in eqs])
    try:
        x0 = M.solve_right(rhs)
    except ValueError:
        print("e=%d: no (2,%d) branch for this p" % (e, N)); continue
    K = M.right_kernel().basis()
    x = x0 + sum(QQ(randint(-5, 5))*kv for kv in K)
    qd = {10: 1}; qd.update({k: x[k-1] for k in range(1, 10)})
    t2, s2 = involution(pd, QQ, prec)
    qq = lambda T: sum(qd[k]*T^k for k in qd)
    o = (qq(t2) - qq(s2)).add_bigoh(prec).valuation()
    a = infinity_coeffs(pd, {k: qd[k] for k in qd if k < 10}, 10, QQ, 6)
    R2.<T, U> = QQ[]
    P = sum(pd[k]*T^k for k in pd); Q = sum(qd[k]*T^k for k in qd)
    g = gcd((P - P.subs(T=U))//(T-U), (Q - Q.subs(T=U))//(T-U))
    print("e=%d target N=%d: ord(q-q.sigma)=%d a1=%s birational_gcd=%s" % (e, N, o, a[1], g))
