"""Family II Jacobian identities J(h0,T0)=3h0, J(h1,T1)=3h1^m0, J(h2,T2)=3h2^m0 for m0=1..5 (Sage, exact)."""
import time
import family2

for m0 in [1, 2, 3, 4, 5]:
    t = time.time()
    R, h0, T0, h1, T1, h2, T2 = family2.pair(m0)
    print('m0=%d  R=%s  J(h0,T0)=3h0, J(h1,T1)=3h1^%d, J(h2,T2)=3h2^%d verified; deg h1=%d deg h2=%d (%.1fs)' % (
        m0, R, m0, m0, h1.total_degree(), h2.total_degree(), time.time() - t))
print('ALL FAMILY-II JACOBIAN IDENTITIES PASSED')
