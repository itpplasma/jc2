# Mixed-type pair census: Gamma_1 type (r1,s1), Gamma_2 type (r2,s2), r1!=r2 or s1!=s2,
# same point at infinity (both parametrized (p(t),q(t)) with deg p=r, deg q=s, so both curves
# meet L_inf only at xi=0 in P(1,r,s) after weighted compactification -- same direction class).
# Random small-rational lower-order coefficients, two seeds, for a generic-position instance.
import sys
R.<x,y> = QQ[]
T.<t> = QQ[]
def implicit(p, q):
    S.<X,Y,tt> = QQ[]
    r = (p(tt) - X).resultant(q(tt) - Y, tt)
    f = R(r(x, y, 0)); return f / f.lc()
def rnd(rng, k):
    # small rationals, denominators <=3, from Python's random via Sage's set_random_seed
    return [QQ(rng.randint(-4,4)) / rng.choice([1,1,2,3]) for _ in range(k)]
def mkpoly(deg, coeffs):  # coeffs = lower-order terms, degree-1..0, leading coeff fixed to 1
    f = t^deg
    for i, c in enumerate(coeffs):
        f += c * t^(deg-1-i)
    return f
def curve(rtype, seed, tag):
    r, s = rtype
    set_random_seed(seed)
    import random
    rng = random.Random(int(int(seed) + 1000*int(tag)))
    p = mkpoly(r, rnd(rng, r))
    q = mkpoly(s, rnd(rng, s))
    return p, q
CONFIGS = {}
def build(name, types, seed):
    cs = [curve(rt, seed, i) for i, rt in enumerate(types)]
    CONFIGS[name] = cs
    return cs
def setup(kind):
    cs = CONFIGS[kind]
    return [implicit(p, q) for p, q in cs], cs
def census(kind):
    fs, cs = setup(kind)
    for (p, q) in cs: print('type', (p.degree(), q.degree()), 'kappa', q.lc()^p.degree() / p.lc()^q.degree())
    for i in range(len(fs)):
        fi = fs[i]; Ii = R.ideal([fi, fi.derivative(x), fi.derivative(y)])
        print('comp', i, 'self-sing #pts', len(Ii.variety(QQbar)), 'deg', fi.degree(), 'y-deg', fi.degree(y))
        for j in range(i+1, len(fs)):
            J = R.ideal([fi, fs[j]])
            pts = J.variety(QQbar)
            dim = J.dimension()
            # transversality: jacobian rank 2 at each point (nonzero tangent determinant)
            Jx = fi.derivative(x)*fs[j].derivative(y) - fi.derivative(y)*fs[j].derivative(x)
            nontrans = [pt for pt in pts if Jx(x=pt[x], y=pt[y]) == 0]
            print('pair', i, j, 'ideal dim', dim, '#pts', len(pts), 'distinct:', len(set(tuple(p.values()) for p in pts)) == len(pts) if pts else True,
                  'nontransverse:', len(nontrans))
PAIRS = {'p12_23': [(1,2),(2,3)], 'p13_23': [(1,3),(2,3)], 'p12_25': [(1,2),(2,5)], 'p23_34': [(2,3),(3,4)]}
for seed in (1, 2):
    for name, types in PAIRS.items():
        tag = '%s_s%d' % (name, seed)
        cs = build(tag, types, seed)
        for i, rt in enumerate(types):
            CONFIGS['%s_c%d' % (tag, i)] = [cs[i]]
if len(sys.argv) > 1 and sys.argv[1] in CONFIGS and 'curves' in sys.argv[0]:
    census(sys.argv[1])
