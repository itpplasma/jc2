# Small exact checks quoted in result.md.  Output: small_checks.log.
# (1) q-normalization: effect of x -> x + c on the boundary expansion
#     y = sum_{k=1}^{e} al_k t^k + w t^(e+1), t = 1/x, with al_1 = 0 (residue condition).
# (2) p | e+1: (y, w) with w = x^(e+1) y - x has J_{x,y} = 1 mod p and is not injective.
# (3) Linear test: is there f in A_e (total degree <= D) with J_{x,y}(y, f) = 1 over GF(p)?
R = PolynomialRing(QQ, 'c,t,w,al2,al3,al4'); c, t, w, al2, al3, al4 = R.gens()
print('(1) translation x -> x + c, t = t1/(1 - c t1) written in t1:')
for e, als in [(3, [0, al2, al3]), (4, [0, al2, al3, al4])]:
    S = PowerSeriesRing(R, 't1', default_prec=e + 2); t1 = S.gen()
    tt = t1/(1 - c*t1)
    y = sum(als[k-1]*tt**k for k in range(1, e + 1)) + w*tt**(e + 1)
    co = [y[k] for k in range(1, e + 1)]
    print('  e=%d: new (al_1..al_e) =' % e, co)

print('(2) p | e+1:')
for e in [2, 3, 4]:
    for p in prime_divisors(e + 1):
        K = GF(p); P2 = PolynomialRing(K, 'x,y'); x, y = P2.gens()
        wv = x**(e + 1)*y - x
        J = y.derivative(x)*wv.derivative(y) - y.derivative(y)*wv.derivative(x)
        U = PolynomialRing(K, 'X'); X = U.gen()
        f = X**(e + 1) - X - 1          # fibre y = 1 over the value w = 1
        L = f.splitting_field('g'); roots = f.change_ring(L).roots()
        print('  e=%d p=%d: J(y,w) = %s; roots of x^(e+1) - x = 1 on y = 1: %d distinct' % (e, p, J, len(roots)))

print('(3) f in A_e, deg f <= D, with J(y, f) = -f_x = 1:')
def has_mate_of_y(e, p, D):
    K = GF(p); P2 = PolynomialRing(K, 'x,y'); x, y = P2.gens()
    wv = x**(e + 1)*y - x; zv = x**e*y
    els = [x**i*y**k for i in range(D + 1) for k in range(D + 1 - i) if i <= e*k]
    els += [wv**n*zv**k for n in range(1, D + 1) for k in range(D + 1) if n*(e + 2) + k*(e + 1) <= D]
    imgs = [-g.derivative(x) for g in els]
    mons = sorted(set(m for g in imgs for m in g.monomials()) | {P2(1)})
    Mx = matrix(K, [[g.monomial_coefficient(m) for m in mons] for g in imgs])
    rhs = vector(K, [1 if m == 1 else 0 for m in mons])
    try:
        Mx.solve_left(rhs); return True
    except ValueError:
        return False
for e in [2, 3, 4]:
    for p in [2, 3, 5, 7]:
        print('  e=%d p=%d (D=%d): %s' % (e, p, 3*e + 6, has_mate_of_y(e, p, 3*e + 6)))
