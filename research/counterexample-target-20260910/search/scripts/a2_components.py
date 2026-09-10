"""A=2 sectors: enumerate the claimed irreducible components of the good locus
and VERIFY each with explicit random rational members (exact Groebner test),
plus verify that random ambient points and random points on the *excluded*
strata really do have critical points."""
import sys, json, random, hashlib
import sympy as sp

x, y = sp.symbols('x y')


def polyP(B, a, b):
    g = sum(a[i] * y**i for i in range(B))
    f = sum(b[i] * y**i for i in range(B - 1))
    return sp.expand(x**2 * y**B + x * g + f)


def is_good(B, a, b):
    P = polyP(B, a, b)
    Px = sp.expand(sp.diff(P, x)); Py = sp.expand(sp.diff(P, y))
    G = sp.groebner([Px, Py], x, y, order='lex')
    return list(G.exprs) == [sp.Integer(1)], G


def g2(a, B, m):
    return sum(a[i] * a[m - i] for i in range(max(0, m - B + 1), min(B - 1, m) + 1))


def rnd(rng, lo=-6, hi=6, nz=False):
    while True:
        v = sp.Rational(rng.randint(lo, hi))
        if not nz or v != 0:
            return v


def sample_branchA(B, rng):
    a = [sp.Integer(0)] * B; b = [sp.Integer(0)] * (B - 1)
    a[0] = rnd(rng, nz=True); b[0] = rnd(rng)
    return a, b


def sample_Z(B, j0, rng):
    """T=empty case: val(g)>=B/2, b_j = g2_{B+j}/4 for j != j0, b_{j0} free."""
    a = [sp.Integer(0)] * B
    for i in range(B // 2, B):
        a[i] = rnd(rng)
    if a[B // 2] == 0:
        a[B // 2] = sp.Integer(1)
    if a[B - 1] == 0:
        a[B - 1] = sp.Integer(1)
    if a[B // 2 + 1] == 0:
        a[B // 2 + 1] = sp.Integer(1)   # forces g2_{B+1}=2 a_{B/2} a_{B/2+1} != 0, i.e. b_1 != 0
    b = [sp.Integer(0)] * (B - 1)
    b[0] = rnd(rng)
    for j in range(1, B - 1):
        if j != j0:
            b[j] = sp.Rational(g2(a, B, B + j), 4)
    if j0 <= B - 2:
        # free, must differ from g2/4 ; and if j0==1 must also be nonzero
        cand = sp.Rational(g2(a, B, B + j0), 4) + rnd(rng, nz=True)
        b[j0] = cand
    return a, b


def sample_Zp(B, V, rng):
    """|T|=1 case: g = a_V y^V + sum_{d>=B-V} a_d y^d, a_V!=0; all b_j determined."""
    a = [sp.Integer(0)] * B
    a[V] = rnd(rng, nz=True)
    for d in range(B - V, B):
        a[d] = rnd(rng)
    if a[B + 1 - V] == 0:
        a[B + 1 - V] = sp.Integer(1)
    b = [sp.Integer(0)] * (B - 1)
    b[0] = rnd(rng)
    for j in range(1, B - 1):
        b[j] = sp.Rational(g2(a, B, B + j), 4)
    return a, b


def run(B, ntrials=3, seed=20260910):
    rng = random.Random(seed + B)
    out = {'B': B, 'ambient': 2 * B - 1, 'components': [], 'controls': []}
    fams = [('BranchA', 2, lambda r: sample_branchA(B, r))]
    for j0 in range(1, B - 1):
        fams.append(('Z_%d' % j0, B // 2 + 2, (lambda j: (lambda r: sample_Z(B, j, r)))(j0)))
    for V in range(2, B // 2):
        fams.append(("Zp_%d" % V, V + 2, (lambda v: (lambda r: sample_Zp(B, v, r)))(V)))
    for name, dim, f in fams:
        res = []
        for t in range(ntrials):
            a, b = f(rng)
            good, G = is_good(B, a, b)
            res.append({'a': [str(v) for v in a], 'b': [str(v) for v in b],
                        'good': bool(good)})
        out['components'].append({'name': name, 'claimed_dim': dim,
                                  'all_members_good': all(r['good'] for r in res),
                                  'members': res})
    # controls: random ambient points should be BAD
    for t in range(4):
        a = [rnd(rng) for _ in range(B)]
        b = [rnd(rng) for _ in range(B - 1)]
        good, G = is_good(B, a, b)
        out['controls'].append({'kind': 'random_ambient', 'good': bool(good),
                                'a': [str(v) for v in a], 'b': [str(v) for v in b]})
    # control: a_0=0, a_1!=0  -> must be BAD (critical point on y=0)
    for t in range(2):
        a, b = sample_Z(B, 1, rng)
        a[1] = sp.Integer(1)
        good, G = is_good(B, a, b)
        out['controls'].append({'kind': 'a0=0,a1!=0', 'good': bool(good),
                                'a': [str(v) for v in a], 'b': [str(v) for v in b]})
    # control: two nonzero E coefficients -> BAD
    for t in range(2):
        a, b = sample_Z(B, 1, rng)
        b[2] = b[2] + 1   # break a second one
        good, G = is_good(B, a, b)
        out['controls'].append({'kind': 'two_nonzero_E', 'good': bool(good),
                                'a': [str(v) for v in a], 'b': [str(v) for v in b]})
    return out


if __name__ == '__main__':
    allout = {}
    for B in [int(v) for v in sys.argv[1:]] or [4, 6, 8]:
        r = run(B)
        allout[str(B)] = r
        print('B=%d ambient=%d' % (B, r['ambient']))
        for c in r['components']:
            print('   %-10s dim=%-3d all_members_good=%s' % (c['name'], c['claimed_dim'], c['all_members_good']))
        for c in r['controls']:
            print('   CONTROL %-16s good=%s (expect False)' % (c['kind'], c['good']))
    json.dump(allout, open('../evidence/a2_component_checks.json', 'w'), indent=1)
