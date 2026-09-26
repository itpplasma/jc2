# Case A (ord p=2, p3!=0): p=t^2+t^3+b t^4, b!=0; q monic of degree D with q(0)=0.
# N>=K  <=>  ord_t(q - q o sigma_p) >= K.  Exact Groebner (Singular) over QQ.
import sys
load('oracle_lib.sage')
def run(D, Ks, jtests):
    names = ['b','u'] + ['c%d'%k for k in range(1,D)]
    R = PolynomialRing(QQ, names, order='degrevlex')
    b,u = R.gens()[:2]; c = dict(zip(range(1,D), R.gens()[2:])); c[D]=R(1)
    prec = max(Ks)+1
    t, sig = involution({2:1,3:1,4:b}, R, prec)
    q = lambda T: sum(c[k]*T^k for k in c)
    diff = (q(t) - q(sig)).add_bigoh(prec)
    pd = {2:R(1),3:R(1),4:b}
    a = infinity_coeffs(pd, {k:c[k] for k in range(1,D)}, D, R, 5)
    base = [b*u-1]
    out = {}
    for K in Ks:
        E = [diff[m] for m in range(1,K)]
        I = R.ideal(E+base)
        gb = I.groebner_basis()
        unit = (gb == [1]) or (1 in gb)
        elim = I.elimination_ideal([u]+[c[k] for k in range(1,D)]).gens() if not unit else [1]
        out[('N>=%d'%K)] = 'UNIT(excluded)' if unit else 'feasible; b-locus %s, dim %d'%(elim, I.dimension())
        for nm, extra in jtests.get(K, []):
            J = R.ideal(E+base+[e(a) for e in extra])
            u2 = J.groebner_basis() == [1]
            out['N>=%d & %s'%(K,nm)] = 'UNIT(excluded)' if u2 else 'feasible dim %d'%J.dimension()
    return out, a
D = int(sys.argv[1])
if D == 10:
    jt = {13:[('a1=a3=0',[lambda a:a[1], lambda a:a[3]]), ('a1=0',[lambda a:a[1]])],
          15:[('a1=0',[lambda a:a[1]])],
          17:[('a1=0',[lambda a:a[1]])],
          11:[('a1=a3=0',[lambda a:a[1], lambda a:a[3]])]}
    out,a = run(10,[11,13,15,17,19],jt)
else:
    out,a = run(D,[7,9,11],{})
for k,v in out.items(): print(D, k, v)
