# e = 2, normal form (3,2): the weight equations E_2, E_1, E_0, E_-1, E_-2 with generic integer-coefficient
# unknowns, to exhibit the denominator 2 behind Theorem A.  Output: e2_mechanism.log.
# P = sum_m a^m F_m(Z), Q = sum_n a^n G_n(Z), Z = a^2 b, a-degree of P <= 3, of Q <= 2.
e = 2
names = []
def comp(pref, m, mdeg):
    kmin = 0 if m > 0 else ceil(-m/e)
    kmax = floor((mdeg - m)/e)
    return [(pref + '%s_%d' % (('m%d' % -m) if m < 0 else str(m), k), k) for k in range(kmin, kmax + 1)]
Fc = {m: comp('f', m, 3) for m in range(1, -6, -1)}
Gc = {n: comp('g', n, 2) for n in range(0, -6, -1)}
allnames = [nm for d in (Fc, Gc) for v in d.values() for nm, k in v]
R = PolynomialRing(ZZ, allnames); RZ = PolynomialRing(R, 'Z'); Z = RZ.gen()
def poly(c, m, top):
    if m == top[0]:
        return top[1]
    s = sum((R(nm)*Z**k for nm, k in c[m]), RZ(0))
    return s if m <= 0 else s*0 + sum((R(nm)*Z**k for nm, k in c[m]), RZ(0))
F = {m: sum((R(nm)*Z**k for nm, k in Fc[m]), RZ(0)) for m in Fc}
G = {n: sum((R(nm)*Z**k for nm, k in Gc[n]), RZ(0)) for n in Gc}
F[1] = Z - 1       # normalized top components (kappa = 1)
G[0] = Z
for s in [2, 1, 0, -1, -2]:
    S = RZ(0)
    for m in F:
        n = s - e + 1 - m
        if n in G:
            S += m*F[m]*G[n].derivative() - n*F[m].derivative()*G[n]
    rhs = (Z - 1) if s == 2 else (RZ(1) if s == 0 else RZ(0))
    print('E_%d:  rows (Z^0, Z^1, ...) of lhs - rhs:' % s)
    for i, c in enumerate((S - rhs).list()):
        print('   Z^%d: %s' % (i, c))
