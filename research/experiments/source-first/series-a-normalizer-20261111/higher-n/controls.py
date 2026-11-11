# Controls: mutated systems that HAVE solutions; the pipeline must detect them.
#  A  planted solution: the right side of (I) is changed by a fixed polynomial delta(r) chosen so that a
#     prescribed (U0, V0, beta0) solves the mutated system.
#  B  n = 1 with the constants 3 and 6 of (II) replaced by unknowns c1, c2.
import sys, os, subprocess
from sage.all import QQ, GF, PolynomialRing, TermOrder
from common import series_u
P = 1073741827
T = PolynomialRing(QQ, 'r'); r = T.gen()

def planted(n, beta0, U0):
    V0 = (U0 - 1 - 2 * r * U0.derivative() - 6 * r * beta0**2) / (3 * r)
    assert V0.denominator() == 1 and V0.numerator().degree() == 2 * n
    V0 = T(V0)
    delta = U0 * V0 - (1 - beta0**2 - r * beta0**4)
    # the mutated system (I) U V = 1 - beta^2 - r beta^4 + delta, (II) unchanged, is solved by (U0, V0, beta0)
    assert 2 * r * U0.derivative() - U0 + 3 * r * V0 + 6 * r * beta0**2 + 1 == 0
    return V0, delta

def conds(n, F, delta):
    names = ['b%d' % i for i in range(1, n + 1)]
    R = PolynomialRing(F, n, names, order=TermOrder('wdegrevlex', tuple(2 * i + 1 for i in range(1, n + 1))))
    b = [R(0)] + list(R.gens()); N = 4 * n + 2
    g = [R(0)] * (N + 1)
    for i in range(1, n + 1):
        for j in range(1, n + 1): g[i + j + 1] += b[i] * b[j]
    u = series_u(g, R(1), N, F, delta=[F(c) for c in delta.list()])
    return R, [u[k] for k in range(2 * n + 2, N + 1)]

for n, beta0, U0 in [(2, r - 2 * r**2, 1 - 3 * r + r**2 + 2 * r**3 - r**4 + r**5),
                     (3, 2 * r + r**2 - r**3, 1 - 3 * r + r**3 - 2 * r**5 + r**6 + 3 * r**7)]:
    V0, delta = planted(n, beta0, U0)
    R, gens = conds(n, QQ, delta)
    G = R.ideal(gens).groebner_basis('libsingular:std'); I = R.ideal(G)
    b0 = beta0.list()[1:]
    at_b0 = all(f(*b0) == 0 for f in gens); at_mb0 = all(f(*[-x for x in b0]) == 0 for f in gens)
    print('control A n=%d: planted beta0 = %s; over QQ: unit ideal: %s, dim %s, vdim %s; conditions vanish at +beta0: %s, at -beta0: %s'
          % (n, beta0, list(G) == [R(1)], I.dimension(), I.vector_space_dimension() if I.dimension() == 0 else None, at_b0, at_mb0))
    Rp, gp = conds(n, GF(P), delta)
    Gp = Rp.ideal(gp).groebner_basis('libsingular:std')
    print('             over GF(%d) (Singular): unit ideal: %s' % (P, list(Gp) == [Rp(1)]))
    wd = sys.argv[1] if len(sys.argv) > 1 else '.'
    fn = os.path.join(wd, 'controlA_n%d.ms' % n)
    open(fn, 'w').write(','.join(map(str, Rp.gens())) + '\n%d\n' % P + ',\n'.join(str(f).replace(' ', '') for f in gp) + '\n')
    subprocess.run(['msolve', '-g', '2', '-f', fn, '-o', fn[:-3] + '.out'], capture_output=True)
    body = [l.strip() for l in open(fn[:-3] + '.out') if not l.startswith('#') and l.strip()]
    print('             over GF(%d) (msolve):   unit ideal: %s (%d basis elements)' % (P, body == ['[1]:'], len(body)))

# B: constants of (II) as unknowns, n = 1:  U (U - 1 - 2 r U' - c2 g) = c1 (r - g - g^2)
R = PolynomialRing(QQ, 3, ['b', 'c1', 'c2'], order='degrevlex'); b, c1, c2 = R.gens()
N = 6; g = [R(0)] * (N + 1); g[3] = b * b
Fr = R.fraction_field()
u = series_u([Fr(x) for x in g], Fr(1), N, QQ, c1=Fr(c1), c2=Fr(c2))
gens = [R(u[k].numerator()) for k in (4, 5, 6)]
assert all(u[k].denominator() in QQ for k in (4, 5, 6))
I = R.ideal(gens + [c1 - 3, c2 - 6])
print('control B n=1: with c1 = 3, c2 = 6 imposed: unit ideal: %s' % (I.groebner_basis() == [R(1)]))
Rt = PolynomialRing(QQ, 4, ['t', 'b', 'c1', 'c2'], order='degrevlex'); t = Rt.gen(0)
J = Rt.ideal([Rt(f) for f in gens] + [t * Rt(b) * Rt(c1) - 1])      # b != 0 and c1 != 0
print('               with c1, c2 free and b c1 != 0: unit ideal: %s, dimension of the solution set: %d' % (J.groebner_basis() == [Rt(1)], J.dimension()))
print('               number of solutions (t, b, c1, c2) with multiplicity: %d' % J.vector_space_dimension())
for v in (Rt.gen(2), Rt.gen(3)):
    el = J.elimination_ideal([x for x in Rt.gens() if x != v]).gens()[0]
    print('               eliminant in %s: %s' % (v, el.factor()))
J2 = Rt.ideal([Rt(f) for f in gens] + [t * Rt(b) * Rt(c1) - 1, Rt(c2) - 6])
print('               with c2 = 6 and only c1 free, b c1 != 0: unit ideal: %s' % (J2.groebner_basis() == [Rt(1)],))
