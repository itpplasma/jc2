#!/usr/bin/env python3
"""Exact calibrations of result.md; no finite computation proves universality."""
from pathlib import Path
import hashlib
import json
import math
import sympy as S

ROOT = Path(__file__).resolve().parent
x, y, t, z, Z, U = S.symbols('x y t z Z U')
checks = []


def require(condition, name, **data):
    if not condition:
        raise AssertionError(f'{name}: {data}')
    checks.append({'status': 'VERIFIED', 'name': name, **data})


def zero(expr):
    return S.cancel(expr) == 0


def order(expr, var=t):
    expr = S.cancel(expr)
    if expr == 0:
        return math.inf
    num, den = S.fraction(expr)
    def low(poly):
        return min(mon[0] for mon, coefficient in S.Poly(poly, var).terms()
                   if coefficient != 0)
    return low(num)-low(den)


def jac(p, q, a=x, b=y):
    return S.diff(p, a)*S.diff(q, b)-S.diff(p, b)*S.diff(q, a)


def bezout(m, b):
    for s in range(1, m+1):
        if (b*s-1) % m == 0:
            return (b*s-1)//m, s
    raise AssertionError('Bezout construction failed')


def inverse_sum(symbol, exponent, depth):
    return sum(S.binomial(-exponent, j)*(symbol-1)**j
               for j in range(depth))


def realization(M, a, e, depth):
    d = math.gcd(M, a)
    m, b = M//d, a//d
    r, s = bezout(m, b)
    ell = max((r+b-1)//b, (s+m-1)//m)
    n = e-(a-M)-1
    assert n >= 1
    w = x**b*y**m
    T = x**r*y**s
    B = x**(b*ell-r)*y**(m*ell-s)
    tt = w-1
    D = B*tt**d
    numerator = (D-w**ell)*B**n*tt**(n*(d-1))
    p = numerator*inverse_sum(w, ell, depth)*inverse_sum(D, n, depth)
    require(p.is_polynomial(x, y), 'p is an actual source polynomial',
            parameters=[M, a, e, depth])
    z0 = 1+t**n*z
    xx = t**(-M)*z0**m*(1+t)**s
    yy = t**a*z0**(-b)*(1+t)**(-r)
    chart = {x: xx, y: yy}
    transform = lambda expr: S.cancel(expr.subs(chart, simultaneous=True))
    require(zero(transform(w)-(1+t)) and
            zero(transform(T)-t**d/z0), 'rational chart inverse',
            parameters=[M, a, e, depth])
    A = (1+t**n*z)**(m-b-1)*(1+t)**(s-r-1)
    volume = jac(xx, yy, t, z)
    require(zero(volume+t**(e-1)*A), 'full source volume identity',
            parameters=[M, a, e, depth])
    require(zero(transform(numerator/(w**ell*D**n))-z),
            'rational residue coordinate identity', parameters=[M, a, e, depth])
    # Compute the chart polynomial approximation from its defining factors.
    # This avoids unnecessarily expanding a high-degree source polynomial.
    ww, DD = 1+t, (1+t)**ell*z0
    nn = S.cancel(z*ww**ell*DD**n)
    pp = nn*inverse_sum(ww, ell, depth)*inverse_sum(DD, n, depth)
    require(order(pp-z) >= depth, 'unit inversion approximation',
            parameters=[M, a, e, depth], actual_order=str(order(pp-z)))
    # A distinct check differentiates the actual polynomial in x,y.
    source_j = jac(p, tt)
    require(zero(transform(source_j)-S.diff(pp, z)/(t**(e-1)*A)),
            'source differentiation agrees with chart chain rule',
            parameters=[M, a, e, depth])
    AN = S.series(A.subs(z, Z), t, 0, depth).removeO().expand()
    qformal = S.integrate(t**(e-1)*AN, t)
    qsource = qformal.subs({t: tt, Z: p}, simultaneous=True)
    require(qsource.is_polynomial(x, y), 'Q is an actual source polynomial',
            parameters=[M, a, e, depth])
    qq = qformal.subs(Z, pp)
    c = max(1, (depth+e-1)//e)
    full_p = p*(1+qsource**c)
    require(full_p.is_polynomial(x, y), 'final P is a source polynomial',
            parameters=[M, a, e, depth])
    jj = S.diff(pp, z)*AN.subs(Z, pp)/A
    require(order(jj-1) >= depth, 'Jacobian approximation before perturbation',
            parameters=[M, a, e, depth], actual_order=str(order(jj-1)))
    final_j = jj*(1+qq**c)
    actual = order(final_j-1)
    require(actual >= depth and actual != math.inf,
            'nonconstant final Jacobian with requested order',
            parameters=[M, a, e, depth], actual_order=str(actual))
    require(order(qq) == e and zero(S.limit(pp, t, 0)-z),
            'index and residue parameter', parameters=[M, a, e, depth])
    # A deliberately mutated sign destroys the claimed Jacobian residue.
    require(order(-final_j-1) == 0, 'mutated output sign rejected',
            parameters=[M, a, e, depth])
    return {'M': M, 'a': a, 'e': e, 'depth': depth,
            'n': n, 'gcd': d, 'defect_order': actual}


def sharp_coprime_control(a, depth):
    # Sharp e=a-M+1=a for M=1, with g=x(1+x^a*y).
    u = 1+x**a*y
    g = x*u
    h = -y*sum(u**j for j in range(depth))/a
    j = S.expand(jac(g, h))
    expected = 1-S.Rational(depth+a, a)*u**depth
    require(zero(j-expected), 'sharp positive-sum coprime identity',
            a=a, depth=depth)
    xx, yy = 1/t, (z*t-1)*t**a
    require(zero(g.subs({x: xx, y: yy})-z), 'sharp chart residue', a=a)
    require(order(h.subs({x: xx, y: yy})) == a,
            'sharp normal index e=a-M+1', a=a)
    require(order((j-1).subs({x: xx, y: yy})) == depth,
            'sharp defect order', a=a, depth=depth)
    mutated = -y/a  # Drop the required higher correction coefficients.
    require(order((jac(g, mutated)-1).subs({x: xx, y: yy})) == 1,
            'deliberately truncated correction rejected at larger depth', a=a)


def obstruction_controls():
    # Universal proof is in result.md. These are exact independent calibrations.
    for M, a in [(1, 3), (2, 5), (2, 4), (3, 7)]:
        xx, yy = t**(-M), z*t**a
        vol = jac(xx, yy, t, z)
        require(order(vol) == a-M-1, 'raw volume equality calibration',
                M=M, a=a)
        d = math.gcd(M, a)
        if d == 1:
            # Finite support calibration of both independent equality proofs.
            monomials = [x**i*y**j for i in range(8) for j in range(8)
                         if -M*i+a*j >= 0]
            zero_weight_residues = []
            for p in monomials:
                for q in monomials:
                    bracket = jac(p, q)
                    if bracket == 0:
                        continue
                    i, j = S.Poly(bracket, x, y).monoms()[0]
                    if -M*i+a*j == 0:
                        assert i == a*(j//M) and j % M == 0 and j//M >= 1
                        zero_weight_residues.append(j//M)
            require(bool(zero_weight_residues),
                    'all tested equality brackets have positive theta power',
                    M=M, a=a, tested_monomials=len(monomials))
    # Negative controls show exactly which premise cannot be omitted.
    p, q = y, x*y
    jj = jac(p, q)
    require(zero(jj+y), 'negative map source Jacobian')
    xx, yy = 1/t, z*t**3
    require(order(jj.subs({x: xx, y: yy})) == 3 and
            order(q.subs({x: xx, y: yy})) == 2,
            'dropping nonconstant boundary image fails prime admission')
    # Normal index at a raw monomial missing valuation: boundary y=0, P=xy^k.
    # M=a*k, a=1 is the normalized case; this map is far from unit Jacobian.
    p, q = x*y**2, y
    require(zero(jac(p, q)-y**2), 'negative true missing-prime map')
    xx, yy = z/t**2, t
    require(zero(p.subs({x: xx, y: yy})-z) and
            order((jac(p, q)-1).subs({x: xx, y: yy})) == 0,
            'actual missing-prime negative control rejected')
    # Mutation of an abstract claimed e while keeping the same volume chart.
    M, a, fake_e = 1, 3, 1
    vol = jac(1/t, z*t**3, t, z)
    require(order(vol) != fake_e-1,
            'mutated independent normal index contradicts volume',
            M=M, a=a, fake_e=fake_e)
    # Actual missing-prime controls at the obstructed positive-sum profile.
    # The same center/DVR proof applies: P has residue z, Q positive, x polar.
    xx, yy = 1/t, z*t**3
    p, q = x**3*y, x**2*y
    jj = jac(p, q)
    require(zero(p.subs({x: xx, y: yy})-z) and
            order(q.subs({x: xx, y: yy})) == 1 and
            order(jj.subs({x: xx, y: yy})) == -1,
            'e=1 positive-sum negative control has Jacobian pole')
    p, q = x**3*y, x*y
    jj = jac(p, q)
    require(zero(p.subs({x: xx, y: yy})-z) and
            order(q.subs({x: xx, y: yy})) == 2 and
            zero(jj.subs({x: xx, y: yy})-2*z),
            'e=a-M equality negative control has nonconstant residue')
    require(order((jj-1).subs({x: xx, y: yy})) == 0,
            'equality control fails even depth one')


def automorphism_controls():
    for m, k in [(2, 2), (3, 4), (7, 3)]:
        p = x+y**m
        q = y+p**k
        require(zero(jac(p, q)-1), 'genuine polynomial automorphism', m=m, k=k)
        u, v = S.symbols('u v')
        yi = v-u**k
        xi = u-yi**m
        require(zero(p.subs({x: xi, y: yi}, simultaneous=True)-u) and
                zero(q.subs({x: xi, y: yi}, simultaneous=True)-v),
                'automorphism two target inverse identities', m=m, k=k)
        require(zero(xi.subs({u: p, v: q}, simultaneous=True)-x) and
                zero(yi.subs({u: p, v: q}, simultaneous=True)-y),
                'automorphism two source inverse identities', m=m, k=k)
        # At x=t^-1,y=z*t^3, at least P has a pole, so this is NOT
        # an actual affine missing prime of an automorphism's normalization.
        require(order(p.subs({x: 1/t, y: z*t**3})) < 0,
                'automorphism excluded by actual boundary premise', m=m, k=k)


def main():
    parameters = [(1, 3, 4, 2), (2, 4, 4, 2), (2, 2, 2, 2),
                  (4, 2, 1, 2), (6, 4, 1, 2), (3, 6, 5, 3)]
    records = []
    for params in parameters:
        records.append(realization(*params))
        print(f'VERIFIED realization {params}', flush=True)
    sharp_coprime_control(3, 4)
    sharp_coprime_control(1, 4)  # Existing balanced (5.3), no contradiction.
    obstruction_controls()
    automorphism_controls()
    payload = {'status': 'VERIFIED', 'arithmetic': 'exact SymPy over Q',
               'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               'realizations': records, 'checks': checks,
               'limits': 'Finite calibration only; universal proofs are in result.md.'}
    (ROOT/'checks.json').write_text(json.dumps(payload, indent=2)+'\n')
    print(f'VERIFIED {len(checks)} exact checks; wrote checks.json', flush=True)


if __name__ == '__main__':
    main()
