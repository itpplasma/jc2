"""Independent check of the certificate d*mu1^N = sum_i h_i f_{2n+3+i} for GGV 2013.

Source: Valqui, Guccione, Guccione, "A differential equation for polynomials
related to the Jacobian conjecture", arXiv:1310.8249v3, equation (3.8) and
conditions (3.9) on p. 7, standing hypotheses q1(0) = mu3, q1'(0) = 0 on p. 6.
The conditions f_k are regenerated here from (3.8) alone.

Usage:
    sage -python verify_certificate.py n certificate.txt.gz [N] [--free-c2] [--target=v] [--zero=z1,z2]
                                       [--control=perturb|N-1|flip]

n = deg(q1) - 1.  N defaults to 14 (n = 3) and 21 (n = 4), with --free-c2 to
6 (n = 1), 12 (n = 2) and 19 (n = 3).  It is required with --target or --zero.
--free-c2 keeps c2 = q1''(0)/2 as an unknown of weight 2 and replaces the
printed third condition of (3.9) by mu3*A''(0) = -6*mu1, which GGV's
derivation gives and which is order y^2 of (3.8).
--target=v checks d*v^N instead of d*mu1^N.
--zero=z1,z2 sets z1, z2 to 0 in the solved conditions a_k and clears the
denominators of the result, so a PASS proves v^N in I + (z1, z2).
--control runs a negative control that must end in FAIL.
"""
import gzip
import re
import sys
import time

from sage.all import QQ, ZZ, Integer, PolynomialRing, lcm

EQUATION = ("(3.8): 6*(A - q1^2/4 + mu3/4*q1 - mu2/6*y)^2 = 4*y*A*A' "
            "+ 6*(mu3/4*q1 - mu2/6*y)^2 - mu2*y*q1^2 + 3*mu1*y^2*q1 - 6*mu0*y^3")
CONDITIONS = {False: "(3.9) as printed: A(0) = -mu3^2/4, A'(0) = mu2, mu3*A''(0) = -6*mu1 - 2*mu3*q1''(0)",
              True: "(3.9) as derived: A(0) = -mu3^2/4, A'(0) = mu2, mu3*A''(0) = -6*mu1"}
DEFAULT_N = {(3, False): 14, (4, False): 21, (1, True): 6, (2, True): 12, (3, True): 19}

checks = []


def check(name, ok):
    checks.append((name, bool(ok)))
    print(("  ok    " if ok else "  FAIL  ") + name)
    return ok


def eq38(A, q1, mu3, mu2, mu1, mu0, y, flip=False):
    """LHS - RHS of (3.8). flip=True flips the sign of mu2*y*q1^2 (negative control)."""
    s = 1 if flip else -1
    lhs = 6 * (A - q1**2 / 4 + mu3 / 4 * q1 - mu2 / 6 * y)**2
    rhs = (4 * y * A * A.derivative(y) + 6 * (mu3 / 4 * q1 - mu2 / 6 * y)**2
           + s * mu2 * y * q1**2 + 3 * mu1 * y**2 * q1 - 6 * mu0 * y**3)
    return lhs - rhs


def paper_checks():
    """Scaling symmetry, orders 0-3 for general mu3, and the published solutions."""
    print("Claim 1: (A, q1, mu3, mu2, mu1, mu0) -> (l^2 A(sy), l q1(sy), l mu3, l^2 s mu2, l^3 s^2 mu1, l^4 s^3 mu0)")
    G = PolynomialRing(QQ, ['l', 's', 'mu3', 'mu2', 'mu1', 'mu0']
                       + ['b%d' % i for i in range(7)] + ['e%d' % i for i in range(4)] + ['y'])
    l, s, mu3, mu2, mu1, mu0 = G.gens()[:6]
    y = G.gens()[-1]
    A = sum(G.gens()[6 + i] * y**i for i in range(7))
    q1 = sum(G.gens()[13 + i] * y**i for i in range(4))
    E = eq38(A, q1, mu3, mu2, mu1, mu0, y)
    Es = eq38(l**2 * A.subs(y=s * y), l * q1.subs(y=s * y), l * mu3, l**2 * s * mu2,
              l**3 * s**2 * mu1, l**4 * s**3 * mu0, y)
    check("(3.8) scales by l^4 (generic deg A = 6, deg q1 = 3)", Es == l**4 * E.subs(y=s * y))

    G = PolynomialRing(QQ, 'mu3,mu2,mu1,mu0,c0,c1,c2,c3,a0,a1,a2,a3,y')
    mu3, mu2, mu1, mu0, c0, c1, c2, c3, a0, a1, a2, a3, y = G.gens()
    A = a0 + a1 * y + a2 * y**2 + a3 * y**3
    q1 = c0 + c1 * y + c2 * y**2 + c3 * y**3
    E = eq38(A, q1, mu3, mu2, mu1, mu0, y)
    e = [E.coefficient({y: k}) for k in range(4)]
    print("Claims 2-3: orders y^0..y^3 of (3.8), general mu3, q1 = c0 + c1 y + ..., A = a0 + a1 y + ...")
    e0 = e[0].subs({a0: -mu3**2 / 4})
    check("order 0 at A(0) = -mu3^2/4: 3/8 (mu3 - c0)^2 (mu3^2 + c0^2)",
          e0 == QQ((3, 8)) * (mu3 - c0)**2 * (mu3**2 + c0**2))
    e1 = e[1].subs({a0: -mu3**2 / 4, c0: mu3})
    check("order 1 at q1(0) = mu3: 2 mu3^2 (mu2 - a1), free of c1", e1 == 2 * mu3**2 * (mu2 - a1))
    low = {a0: -mu3**2 / 4, c0: mu3, a1: mu2}
    e2c1 = e[2].subs(low)
    check("order 2 at A'(0) = mu2: 3/4 mu3^2 c1^2 - mu3 (mu3 a2 + 3 mu1)",
          e2c1 == QQ((3, 4)) * mu3**2 * c1**2 - mu3 * (mu3 * a2 + 3 * mu1))
    low[c1] = 0
    e2 = e[2].subs(low)
    c39 = mu3 * 2 * a2 + 6 * mu1 + 2 * mu3 * 2 * c2
    check("order 2 at q1'(0) = 0: -mu3 (mu3 a2 + 3 mu1), and (3.9c) = 2 (mu3 a2 + 3 mu1) + 4 mu3 c2",
          e2 == -mu3 * (mu3 * a2 + 3 * mu1) and c39 == 2 * (mu3 * a2 + 3 * mu1) + 4 * mu3 * c2)
    F = G.fraction_field()
    e3 = F(e[3].subs(low)).subs({F(a2): -3 * F(mu1) / F(mu3)})
    check("order 3 at a2 = -3 mu1/mu3: 6 (mu3 mu0 + mu1 mu2)/mu3, free of c2, a3, c3",
          e3 == 6 * (F(mu3) * F(mu0) + F(mu1) * F(mu2)) / F(mu3))

    print("Info: (3.9c) rederived from the y-low coefficients of [P,Q] (p. 6 system, p. 6 normalization)")
    names = ['%s_%d' % (p, i) for p in ('p0', 'p1', 'p2', 'q0', 'q1') for i in range(3)]
    G = PolynomialRing(QQ, names + ['mu3', 'mu2', 'mu1', 'mu0', 'x', 'y'])
    g = dict(zip(G.variable_names(), G.gens()))
    x, y, mu3 = g['x'], g['y'], g['mu3']
    pq = {p: sum(g['%s_%d' % (p, i)] * y**i for i in range(3)) for p in ('p0', 'p1', 'p2', 'q0', 'q1')}
    norm = {g['q1_0']: mu3, g['p2_0']: mu3, g['q1_1']: 0, g['p2_1']: 0}
    P = x**3 * y + x**2 * pq['p2'] + x * pq['p1'] + pq['p0']
    Q = x**2 * y + x * pq['q1'] + pq['q0']
    J = (P.derivative(x) * Q.derivative(y) - P.derivative(y) * Q.derivative(x)).subs(norm)
    target = {(3, 2): 0, (2, 0): g['mu2'], (2, 1): 0, (1, 0): g['mu1']}
    I = G.ideal([J.coefficient({x: i, y: j}) - t for (i, j), t in target.items()])
    A = (y * pq['p1'] - pq['q1'] * pq['p2'] + QQ((3, 4)) * pq['q1']**2).subs(norm)
    A2, q1pp = 2 * A.coefficient({y: 2}).subs({x: 0}), 2 * g['q1_2']
    print("  mu3 A''(0) + 6 mu1 in the ideal of the x^3y^2, x^2, x^2y, x coefficients of (1): %s"
          % (mu3 * A2 + 6 * g['mu1'] in I))
    print("  printed mu3 A''(0) + 6 mu1 + 2 mu3 q1''(0) in that ideal: %s"
          % (mu3 * A2 + 6 * g['mu1'] + 2 * mu3 * q1pp in I))

    print("Positive controls from the paper")
    Gp = PolynomialRing(QQ, 'mu3,y')
    m, y = Gp.gens()
    A = -y**6 / 4 - m * y**3 / 2 - m**2 / 4
    q1 = y**3 + m
    check("p. 9 solution A = -y^6/4 - mu3 y^3/2 - mu3^2/4, q1 = y^3 + mu3 solves (3.8)",
          eq38(A, q1, m, 0, 0, 0, y) == 0)
    Fx = PolynomialRing(QQ, 'x,y').fraction_field()
    x, y = Fx.gens()
    p2, p1, q1 = 2 * (y**3 + 1), y**5 + 2 * y**2 + 2 / y, y**3 + 2
    P = x**3 * y + x**2 * p2 + x * p1 + y**7 / 7 + y**4 / 2 + 1 / y**2
    Q = x**2 * y + x * q1 + y**5 / 5 + y**2 + 2 / y
    mu0 = P.derivative(x) * Q.derivative(y) - P.derivative(y) * Q.derivative(x) - x**4 * y - 2 * x**3
    Af = y * p1 - q1 * p2 + QQ((3, 4)) * q1**2
    Gp = PolynomialRing(QQ, 'y')
    A = Gp(str(Af.numerator()))
    y = Gp.gen()
    check("p. 7 example: [P,Q] = x^4 y + 2 x^3 + %s, its A = %s and q1 solve (3.8)" % (mu0, A),
          Af.denominator() == 1 and mu0 in QQ and eq38(A, y**3 + 2, 2, 0, 0, QQ(mu0), y) == 0)


def conditions(n, flip=False, free_c2=False, zero=()):
    """a_k for k = 4..4n+4 as polynomials in mu2, mu1, [c2,] a3, c3..c_{n+1} (mu3 = 2).

    Returns the ring of the unknowns not in zero, their weights, f_k = L_k a_k|_{zero = 0} for the
    nonzero ones among 2n+3 <= k <= 4n+4 (L_k the lcm of the coefficient denominators) and L_k."""
    K = 4 * n + 4
    cn = ['c%d' % i for i in range(n + 2)]
    an = ['a%d' % i for i in range(K + 1)]
    G = PolynomialRing(QQ, ['mu3', 'mu2', 'mu1', 'mu0'] + cn + an + ['y'])
    g = dict(zip(G.variable_names(), G.gens()))
    y = g['y']
    A = sum(g[an[i]] * y**i for i in range(K + 1))
    q1 = sum(g[cn[i]] * y**i for i in range(n + 2))
    E = eq38(A, q1, g['mu3'], g['mu2'], g['mu1'], g['mu0'], y, flip)
    e = [E.coefficient({y: k}) for k in range(K + 1)]

    extra = ['c2'] if free_c2 else []
    unknowns = ['mu2', 'mu1'] + extra + ['a3'] + ['c%d' % i for i in range(3, n + 2)]
    if not set(zero) <= set(unknowns):
        sys.exit("zero set %s is not among the unknowns %s" % (list(zero), unknowns))
    weight = [1, 2] + [2] * len(extra) + [3] + list(range(3, n + 2))
    R = PolynomialRing(QQ, unknowns + ['t'])
    r = dict(zip(R.variable_names(), R.gens()))
    val = {'mu3': R(2), 'mu2': r['mu2'], 'mu1': r['mu1'], 'mu0': -r['mu1'] * r['mu2'] / 2,
           'c0': R(2), 'c1': R(0), 'c2': R(0), 'a0': R(-1), 'a1': r['mu2'],
           'a2': -3 * r['mu1'] / 2, 'a3': r['a3'], 'y': R(0)}
    for i in range(3 - len(extra), n + 2):
        val['c%d' % i] = r['c%d' % i]

    def image(k):
        im = dict(val)
        for j in range(4, K + 1):
            im['a%d' % j] = val.get('a%d' % j, R(0)) if j < k else (r['t'] if j == k else R(0))
        return G.hom([im[v] for v in G.variable_names()], R)

    print("Claims 3-4: orders 0..3 at mu3 = 2, q1(0) = 2, q1'(0) = 0, q1''(0) = %s, A(0) = -1, "
          "A'(0) = mu2, a2 = -3 mu1/2, mu0 = -mu1 mu2/2" % ('2 c2' if free_c2 else '0'))
    check("orders 0..3 vanish identically (a3 free)", all(image(4)(e[k]) == 0 for k in range(4)))
    sub0 = {g['c0']: g['mu3'], g['a0']: -g['mu3']**2 / 4}
    lin = True
    for k in range(4, K + 1):
        ek = e[k].subs(sub0)
        lin = lin and ek.degree(g[an[k]]) == 1 and \
            ek.coefficient({g[an[k]]: 1}) == (k - 3) * g['mu3']**2 and \
            e[k].degree(g['mu0']) <= 0
    check("for 4 <= k <= %d order y^k is (k-3) mu3^2 a_k + (lower a_j), free of mu0" % K, lin)

    a = {}
    homog = True
    for k in range(4, K + 1):
        ek = image(k)(e[k])
        alpha = ek.coefficient({r['t']: 1})
        a[k] = -(ek - alpha * r['t']) / alpha
        val['a%d' % k] = a[k]
        w = {sum(wi * ei for wi, ei in zip(weight, tuple(ex)[:-1])) for ex in a[k].exponents()}
        homog = homog and w <= {k} and alpha == 4 * (k - 3) and a[k].degree(r['t']) <= 0
    check("a_k (4 <= k <= %d) weighted homogeneous of weight k, weights %s" % (K, weight), homog)

    keep = [i for i, v in enumerate(unknowns) if v not in zero]
    RZ = PolynomialRing(ZZ, [unknowns[i] for i in keep])
    f, L = {}, {}
    if zero:
        print("  substituting %s = 0 in a_k, then clearing denominators" % ', '.join(zero))
    print("  k   terms  L_k")
    for k in range(2 * n + 3, K + 1):
        ak = a[k].subs({r[z]: 0 for z in zero})
        if ak == 0:
            print("  %-3d vanishes" % k)
            continue
        L[k] = lcm([c.denominator() for c in ak.coefficients()])
        f[k] = RZ({tuple(ex[i] for i in keep): ZZ(c * L[k]) for ex, c in ak.dict().items()})
        print("  %-3d %-6d %s" % (k, len(f[k].dict()), L[k]))
    if n >= 2 and 'a3' not in zero and 'c3' not in zero:
        pt = {g: 0 for g in RZ.gens()}
        pt[RZ('a3')], pt[RZ('c3')] = -1, 1
        check("p. 9 solution (mu2 = mu1 = 0, a3 = -1, c3 = 1, others 0) is a zero of every f_k",
              all(f[k].subs(pt) == 0 for k in f))
    return RZ, [unknowns[i] for i in keep], [weight[i] for i in keep], f, L


TERM = re.compile(r'([+-]?)([^+-]+)')


def parse_poly(s, index):
    """Integral polynomial string -> {exponent tuple: Integer}, linear in len(s)."""
    s = s.replace(' ', '').replace('**', '^')
    out = {}
    end = 0
    for m in TERM.finditer(s):
        if m.start() != end:
            raise ValueError("unparsed text at %d" % end)
        end = m.end()
        coeff = Integer(-1 if m.group(1) == '-' else 1)
        exps = [0] * len(index)
        for fac in m.group(2).split('*'):
            if fac.isdigit():
                coeff *= Integer(fac)
            else:
                name, _, ex = fac.partition('^')
                exps[index[name]] += int(ex) if ex else 1
        key = tuple(exps)
        out[key] = out.get(key, 0) + coeff
    if end != len(s):
        raise ValueError("unparsed tail")
    return {k: c for k, c in out.items() if c}


def main():
    args = [x for x in sys.argv[1:] if not x.startswith('--')]
    opt = dict(x[2:].split('=', 1) for x in sys.argv[1:] if x.startswith('--') and '=' in x)
    control = opt.get('control')
    target = opt.get('target', 'mu1')
    zero = tuple(opt['zero'].split(',')) if opt.get('zero') else ()
    free_c2 = '--free-c2' in sys.argv[1:]
    n, path = int(args[0]), args[1]
    if len(args) > 2:
        N = int(args[2])
    elif target == 'mu1' and not zero:
        N = DEFAULT_N[n, free_c2]
    else:
        sys.exit("N is required with --target or --zero")
    t0 = time.time()
    print(EQUATION)
    print(CONDITIONS[free_c2])
    print("n = %d (deg q1 <= %d), conditions a_k = 0 for k = %d..%d, target %s^%d, zero %s, free c2 = %s, control = %s"
          % (n, n + 1, 2 * n + 3, 4 * n + 4, target, N, list(zero) or '-', free_c2, control))
    paper_checks()
    RZ, unknowns, weight, f, _ = conditions(n, flip=(control == 'flip'), free_c2=free_c2, zero=zero)
    check("target %s is an unknown outside the zero set" % target, target in unknowns)
    print("conditions done after %.1f s" % (time.time() - t0))

    index = {v: i for i, v in enumerate(unknowns)}
    d, h, fweights = None, {}, sorted(f)
    with gzip.open(path, 'rt') as fh:
        for line in fh:
            if line.startswith('#'):
                groups = [x.replace(' ', '').split(',') for x in re.findall(r'\[([^\]]*)\]', line)]
                names = groups[0]
                check("certificate variables %s" % names, names == unknowns)
                if len(groups) > 1:
                    check("certificate variable weights %s" % groups[1], [int(x) for x in groups[1]] == weight)
                if len(groups) > 2:
                    fweights = [int(x) for x in groups[-1]]
                    check("certificate condition weights %s equal those of the nonzero f_k" % fweights,
                          fweights == sorted(f))
            elif line.startswith('d ='):
                d = Integer(line.split('=', 1)[1].strip())
            elif line.startswith('h_'):
                lhs, rhs = line.split('=', 1)
                h[int(lhs.strip()[2:])] = parse_poly(rhs.strip(), index)
    print("parsed after %.1f s: %d multipliers, %d terms, d has %d digits"
          % (time.time() - t0, len(h), sum(len(x) for x in h.values()), len(str(abs(d)))))
    check("d is a nonzero integer", d is not None and d != 0)
    check("multipliers h_0..h_%d, one per condition" % (len(fweights) - 1), sorted(h) == list(range(len(fweights))))
    if control == 'perturb':
        i = min(i for i in h if h[i])
        key = next(iter(h[i]))
        h[i][key] += 1
        print("negative control: coefficient of %s in h_%d increased by 1" % (key, i))
    if control == 'N-1':
        N -= 1
        print("negative control: N lowered to %d" % N)

    total = RZ(0)
    for i in sorted(h):
        hi = RZ(h[i])
        w = {sum(wi * ei for wi, ei in zip(weight, ex)) for ex in h[i]}
        print("  h_%d: %d terms, weights %s" % (i, len(h[i]), sorted(w) if len(w) < 4 else (min(w), max(w))))
        total += hi * f[fweights[i]]
    v = RZ(target)
    diff = total - d * v**N
    print("identity evaluated after %.1f s" % (time.time() - t0))
    if not check("sum_i h_i f_(weight %s[i]) == d * %s^%d exactly%s"
                 % (fweights, target, N, ' with %s = 0' % ', '.join(zero) if zero else ''), diff == 0):
        print("  residual has %d terms" % len(diff.dict()))
    ok = all(c for _, c in checks)
    print("PASS" if ok else "FAIL")
    if ok and target == 'mu1' and not zero:
        print("Every complex solution of (3.8) and the %s (3.9) with q1(0) = mu3 != 0, q1'(0) = 0 "
              "and deg q1 <= %d has mu1 = 0, hence mu0 = -mu1*mu2/mu3 = 0."
              % ('derived' if free_c2 else 'printed', n + 1))
    elif ok:
        print("%s^%d lies in I + (%s), I the ideal of the f_k with %s (3.9), deg q1 <= %d."
              % (target, N, ', '.join(zero) or '0', 'derived' if free_c2 else 'printed', n + 1))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
