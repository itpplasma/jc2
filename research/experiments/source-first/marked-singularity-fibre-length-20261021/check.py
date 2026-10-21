#!/usr/bin/env python3
"""Exact controls, not a finite-search proof of the quantified claims."""
from pathlib import Path
import hashlib
import json
import math
import subprocess
import sympy as sp
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = '3d36234b3e951ed398cc4c7fac2bf6577b51497f'
ARCHIVE = 'c63b7036'
t, z, s, x, y, U, V, aa, bb = sp.symbols('t z s x y U V aa bb')
checks = []


def check(ok, name, **data):
    if not ok:
        raise AssertionError(f'{name}: {data}')
    checks.append(dict(status='VERIFIED', name=name, **data))


def zero(expr):
    return sp.cancel(expr) == 0


def jac(p, q, u, v):
    return sp.diff(p, u)*sp.diff(q, v)-sp.diff(p, v)*sp.diff(q, u)


def order(expr, var=t):
    expr = sp.cancel(expr)
    if expr == 0:
        return math.inf
    num, den = sp.fraction(expr)
    lo = lambda f: min(m[0] for m, c in sp.Poly(f, var).terms() if c != 0)
    return lo(num)-lo(den)


def inverse_unit(k, depth, var=t):
    return sum(sp.binomial(-k, i)*var**i for i in range(depth))


def cusp(d, C, p, direct_source=False):
    # m=1,beta=C+1,u=C,v0=1. phi=t is enough for nonzero unit residue.
    N = d*C
    e = N+1
    q = p*N-C
    lam = sp.Rational(q, p)
    scale = C*sp.binomial(lam, N)
    check(scale != 0, 'nonzero binomial scale', d=d, C=C, p=p)
    f = math.gcd(p, q)
    r = p//f
    P = z**p+t
    Q = sum(sp.binomial(lam, j)*t**j*z**(q-p*j)
            for j in range(N+1))/scale
    check(zero(jac(P, Q, t, z)+t**N/z**(C+1)),
          'exact rational chart Jacobian', d=d, C=C, p=p)
    H = V**r-scale**(-r)*U**(q//f)
    actual_normal = sp.expand(H.subs({U: P, V: Q}, simultaneous=True))
    check(order(actual_normal) == e, 'actual target normal equation order',
          d=d, C=C, p=p, e=e)
    check(min(r, q//f) >= 2, 'selected branch singular', d=d, C=C, p=p)
    check(math.gcd(r, q//f) == 1, 'primitive branch orders', d=d, C=C, p=p)
    check(zero(jac(P, Q-t**N*z**(-C)*sp.binomial(lam, N)/scale,
                        t, z)+t**N/z**(C+1)) is False,
          'mutated final binomial term rejected', d=d, C=C, p=p)

    # Literal source polynomialization, independently from formal local models.
    depth = N+2
    w = x**(C+1)*y
    ts = w-1
    ss = x**C*y
    Ps = ts
    Qs = sp.Integer(0)
    Pc = t
    Qc = sp.Integer(0)
    Ps += x**p*ts**(d*p)*inverse_unit(p, depth, ts)
    Pc += z**p*(1+t)**p*inverse_unit(p, depth)
    for j in range(N+1):
        power = q-p*j
        coeff = sp.binomial(lam, j)/scale
        if power >= 0:
            source = x**power*ts**(d*power)*inverse_unit(power, depth, ts)
            chart = z**power*(1+t)**power*inverse_unit(power, depth)
            Qs += coeff*ts**j*source
            Qc += coeff*t**j*chart
        else:
            k = -power
            margin = j-d*k
            check(margin == (d*p-1)*(N-j) and margin >= 0,
                  'negative z powers are source polynomials', d=d, C=C, p=p, j=j)
            Qs += coeff*ts**margin*ss**k
            Qc += coeff*t**j*z**power
    check(Ps.is_polynomial(x, y) and Qs.is_polynomial(x, y),
          'same literal C[x,y] for both outputs', d=d, C=C, p=p)
    check(order(Pc-P) >= depth and order(Qc-Q) >= depth,
          'polynomialization errors', d=d, C=C, p=p)
    volume = -t**N*z**(-C-1)*(1+t)**(-C)
    # Only a bounded jet is needed, not a giant expanded global determinant.
    Pjet = sp.series(Pc, t, 0, N+3).removeO()
    Qjet = sp.series(Qc, t, 0, N+3).removeO()
    Jjet = jac(Pjet, Qjet, t, z)/volume
    check(order(Jjet-1) >= 1, 'unit Jacobian residue for polynomial host',
          d=d, C=C, p=p)
    check(order(-Jjet-1) == 0, 'mutated Jacobian sign rejected', d=d, C=C, p=p)
    if direct_source:
        Jsource = sp.Poly(sp.expand(jac(Ps, Qs, x, y)), x, y)
        X = (1+t)*t**(-d)*z
        Y = (1+t)**(-C)*t**(d*(C+1))*z**(-C-1)
        # Leading coefficient is obtained by an independent original-source oracle.
        residue = 0
        for (i, j), coeff in Jsource.terms():
            exponent = d*(-i+(C+1)*j)
            if exponent <= 0:
                residue += coeff*z**(i-(C+1)*j)*sp.binomial(i-C*j, -exponent)
        check(zero(residue-1), 'independent x,y differentiation residue', d=d, C=C, p=p)
        check(Jsource.total_degree() > 0, 'polynomial host is non-Keller', d=d, C=C, p=p)

    # Exact local fibre length by the two branches of z*s=t(z)^d.
    # P=0 gives t=-z^p. At z=0, Q has order C in s.
    # On s=(-1)^d*z^(dp-1), Q has order q in z with nonzero coefficient.
    coefficient = sp.simplify(sum((-1)**j*sp.binomial(lam, j)
                                 for j in range(N+1))/scale)
    check(coefficient == sp.Rational((-1)**(N+1), q),
          'nonzero second-branch intersection coefficient', d=d, C=C, p=p)
    ell = C+q
    bcor = ell-e*f
    check(ell == d*C*p and bcor >= 1,
          'local fibre and correction consistent', d=d, C=C, p=p, ell=ell, b=bcor)
    if C == 1:
        check(f == 1 and ell == d*r and bcor == d*(r-1)-1,
              'archived maximal-cyclic formula', d=d, C=C, p=p)
    return dict(d=d, C=C, p=p, q=q, e=e, k=f, branch_multiplicity=r,
                ell=ell, correction=bcor, status='VERIFIED non-Keller control')


def algebra_controls():
    # Positive small cusp has an independent direct local-length computation.
    P = t+z**2
    Q = sp.Rational(8, 3)*z**3+4*t*z+s
    gb = sp.groebner([z*s-t**2, P, Q], s, t, z)
    check([f.as_expr() for f in gb.polys] ==
          [s-sp.Rational(4, 3)*z**3, t+z**2, z**4],
          'independent Groebner fibre length four')
    liftP = P.subs({t: aa*bb, z: aa**2})
    liftQ = Q.subs({t: aa*bb, z: aa**2, s: bb**2})
    check(zero(jac(liftP, liftQ, aa, bb)-2*bb**2),
          'smooth cyclic cover full Jacobian')
    # A node falsifies only the naive whole-curve-to-selected-branch implication.
    pn = z*(z-1)
    qn = pn*(z+1)
    hn = (V-U)**2-U*(V-U)-U**3
    check(zero(hn.subs({U: pn, V: qn}, simultaneous=True)), 'nodal image equation')
    check(hn.diff(U).subs({U: 0, V: 0}) == 0 and
          hn.diff(V).subs({U: 0, V: 0}) == 0 and pn.diff(z).subs(z, 0) != 0,
          'singular whole curve with smooth selected branch')
    # Smooth selected-branch equation, not global hn, is the correct pole test.
    qbranch = (3-sp.sqrt(1+4*U))*U/2
    gV = sp.diff(V-qbranch, V)
    check(gV == 1, 'smooth nodal branch derivative is unit')
    check(order(z**(-2)*gV, z) == -2, 'node violates C=1 branch pole allowance')
    check(order(z**(-2)*hn.diff(V).subs({U: pn, V: qn}), z) >= -1,
          'global gradient permits node and misses the stronger obstruction')
    # Mutate the necessary d>1 hypothesis; floor((dC+1)/d) then changes.
    check((2*1+1)//2 == 1 and (1*1+1)//1 == 2,
          'coprime mutation removes one-power mismatch')
    # Exact arbitrary-degree automorphism control, no actual missing divisor.
    A = x+y**3
    B = y+A**4
    check(zero(jac(A, B, x, y)-1), 'genuine composed-shear Keller automorphism')
    ix = U-(V-U**4)**3
    iy = V-U**4
    check(zero(ix.subs({U: A, V: B}, simultaneous=True)-x) and
          zero(iy.subs({U: A, V: B}, simultaneous=True)-y), 'source inverse compositions')
    check(zero(A.subs({x: ix, y: iy}, simultaneous=True)-U) and
          zero(B.subs({x: ix, y: iy}, simultaneous=True)-V), 'target inverse compositions')
    # Hostile finite normal double cover: the plane-Keller endpoint premise is absent.
    cover = sp.groebner([s**2-U**3+V**2, U, V], U, V, s)
    check(any(f.as_expr() == s**2 for f in cover.polys),
          'double-cover negative control ell=e=2,b=0,cusp')


def archive_receipts():
    def archived(path):
        return subprocess.run(['git', 'show', f'{ARCHIVE}:{path}'], cwd=ROOT,
                              check=True, capture_output=True).stdout
    paths = [
        'docs/proof-graph.yaml',
        'docs/zero-correction-cyclic-germs.md',
        'research/autonomous-20260923/r4-orevkov-l52-adapter-low/proof.md',
        'research/autonomous-20260923/r4-orevkov-l52-adapter-low/review-luna/review.md',
        'research/autonomous-20260923/r4-zero-correction-review-luna/review.md',
        'research/r30-general-polar-rules/frontier-essential-jets-20260920/maximal-cyclic-boundary-and-index-four-budget.md',
        'research/a1-20260923/cyclic-chart-local-surplus/proof.md',
        'research/r30-general-polar-rules/frontier-survivor-gluing-20260919/181-m2-node-sheet-cost.md',
        'research/r30-general-polar-rules/frontier-survivor-gluing-20260919/183-m2-boundary-map-rigidity.md',
    ]
    inputs = []
    texts = {}
    for path in paths:
        data = archived(path)
        inputs.append(dict(revision=ARCHIVE, path=path,
                           sha256=hashlib.sha256(data).hexdigest()))
        texts[path] = data.decode()
    livepath = 'docs/proof-graph.yaml'
    live = (ROOT/livepath).read_bytes()
    inputs.append(dict(revision='working-tree-at-check', path=livepath,
                       sha256=hashlib.sha256(live).hexdigest()))
    for path in [
        'docs/target.md', 'docs/agent/mathematical-contract.md',
        'docs/agent/rules.md', 'PLAN.md',
        'research/experiments/source-first/noncoprime-sharp-index-singularity-20261021/result.md',
        'research/experiments/source-first/residue-curve-function-field-20261021/result.md',
        'research/experiments/source-first/residue-curve-function-field-20261021/check.py',
    ]:
        data = (ROOT/path).read_bytes()
        inputs.append(dict(revision='working-tree-at-check', path=path,
                           sha256=hashlib.sha256(data).hexdigest()))
    queries = ['OREVKOV_52_SMOOTH_BRANCH_ADAPTER', 'ZERO_CORRECTION_CYCLIC_GERM',
               'MAXIMAL_CYCLIC_INDEX_BOUND', 'CYCLIC_CHART_LOCAL_SURPLUS',
               'M2_NODE_SHEET_COST', 'BOUNDARY_MAP_RIGIDITY',
               'selected branch', 'selected image branch', 'singular image branch',
               'marked point', 'support cone',
               'polynomial uniformizer', 'cyclic quotient']
    def nodes(obj):
        if isinstance(obj, dict):
            if 'id' in obj:
                yield obj
            for val in obj.values():
                yield from nodes(val)
        elif isinstance(obj, list):
            for val in obj:
                yield from nodes(val)
    searches = {}
    for label, txt in [('live', live.decode()), ('archive', texts[livepath])]:
        allnodes = list(nodes(yaml.safe_load(txt)))
        searches[label] = {query: [n['id'] for n in allnodes
                                  if query.lower() in json.dumps(n).lower()]
                           for query in queries}
    (HERE/'sources.json').write_text(json.dumps(dict(base_revision=BASE,
        archive_revision=ARCHIVE, inputs=inputs, archive_searches=searches), indent=2)+'\n')


def main():
    algebra_controls()
    rows = [cusp(2, 1, 2, True), cusp(3, 1, 2), cusp(2, 1, 5),
            cusp(2, 2, 4), cusp(2, 2, 3)]
    archive_receipts()
    (HERE/'checks.json').write_text(json.dumps(dict(
        scope='exact controls; universal proofs are in result.md',
        count=len(checks), checks=checks, cusp_controls=rows), indent=2)+'\n')
    print(json.dumps(dict(status='PASS', exact_checks=len(checks), cusp_controls=rows)))


if __name__ == '__main__':
    main()
