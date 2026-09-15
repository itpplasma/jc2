#!/usr/bin/env python3
"""T9: the marked H5/U1 corner at (2,7) and (3,7) as fixed systems; export
replay. NOT emptiness, no status claim.

Predictions recorded before the run (2026-09-15):
P1. The builder h10_exceptional_systems.py (importing the pinned (2,3)
    builder and the blob-pinned H5 checker) defines the six systems
    corner/edge at (2,5), (2,7), (3,7), deliverables the three corners of
    H9 section 12.2 (R4.10); the variable counts are 72h^2-9h per side
    (corner) and the (H4)/(H5)-type counts (edge): 270/1755, 135/846 at
    (2,5); 270/3465, 135/1680 at (2,7); 621/3465, 306/1680 at (3,7); plus
    kappa, t; f0_0 and g0_0 occur in no generator; the extreme rows
    -3(m+n)-1 and 6(m+n)-1 of (R4.10) vanish symbolically.
P2. Torus action: x->alpha x, y->beta y, P/(alpha^(18h) beta^(30h)) maps
    every prescribed face entry of source_model(h) (h=2,3,5,7) to itself with
    lambda->lambda/(alpha beta^2), c->c/(alpha^2 beta^3); J scales by
    alpha*beta, so kappa -> kappa alpha^(1-18(m+n)) beta^(1-30(m+n)) and
    lambda=c=1 loses no solution with c*lambda != 0.
P3. Every parametrized coefficient of every system lies in the H5 chart
    support (4) for h=m,n, every prescribed face entry is reproduced at
    c=lambda=1, nothing else is prescribed; the delta-orders are 0 (corner)
    or max(0,3j-3h) (edge).
P4. At random rational points the builder's rows (delta basis, exact
    conversion to the u basis) equal -[x^a y^b] J_(x,y)(P,Q) + kappa[(0,0)]
    under (a,b)->(a,2a-b), for all six systems: the chart identity of H5
    (5) with determinant -1, computed independently with flint in (x,y).
P5. The Theorem 10 periods at m=2 are byte-identical (by variable name) to
    the five U3 periods of h5_order27_system.py; at m=3 the eight periods
    P_2..P_9 equal the source-defined bivariate binomial coefficient
    [z^(h+1) eps^(h-1)] U^(h/18) at random points (U3's oracle, general m),
    with pivot coefficient h/18.
P6. Default run: 25_edge rebuilds deterministically; its three msolve texts
    hash exactly as the committed manifest; the elimination closed forms
    solve their pivot generators, every reduced generator equals its source
    and every dropped generator vanishes at random points of the remaining
    variables; the exported files on disk (when present) hash as the
    manifests. --full (about 40 min, no deadline) or --system KEY: the
    rebuild and replay for all six / the named systems.
P7. The optional --face A/B restriction: [z^j]H^h from the h_i equals the
    direct expansion of z(z-beta)^5 / z(z-beta)^4(z-gamma) to the power h.
No Groebner computation, no msolve call, no emptiness claim. Hard 55-second
deadline (lifted for --full). Requires python-flint and SymPy.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import random
import signal
import sys
import time

import flint
import sympy as sp

HERE = Path(__file__).resolve().parent
CAS = HERE/'controller-uniform'/'cas-pipeline'
OUT = CAS/'h10-exceptional'
COUNT = 0


DEFERRED = None   # in a worker process: list collecting (name, condition)


def check(name: str, condition: bool) -> None:
    global COUNT
    if DEFERRED is not None:
        DEFERRED.append((name, bool(condition)))
        return
    if not condition:
        print('FAIL: '+name, flush=True)
        raise AssertionError(name)
    COUNT += 1
    print('PASS: '+name, flush=True)


_WORK = None


def _structural_worker(item):
    """support/faces and the source-Jacobian oracle of one system, in a fork
    worker; the checks are returned to the parent and printed there in
    system order (the verdicts do not depend on the process)."""
    global DEFERRED
    key, trials, seed = item
    h5, X = _WORK
    DEFERRED = []
    spec = X.SYSTEMS[key]
    S = X.ExceptionalSystem(h5, spec['m'], spec['n'], spec['variant'])
    rng = random.Random(seed)
    support_and_faces(h5, X, S, key)
    source_jacobian_oracle(h5, X, S, key, rng, trials=trials)
    return DEFERRED


def load(path: Path, name: str):
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def torus_action(h5, hs=(2, 3, 7)):
    alpha, beta = sp.symbols('alpha beta', nonzero=True)
    scaled = {h5.lam: h5.lam/(alpha*beta**2), h5.c: h5.c/(alpha**2*beta**3)}
    for h in hs:
        model = h5.source_model(h, 'f')
        fixed = {ab: e for ab, e in model.items() if not e.is_Symbol}
        ok = all(sp.expand(e*alpha**a*beta**b/(alpha**(18*h)*beta**(30*h))
                           - e.subs(scaled, simultaneous=True)) == 0
                 for (a, b), e in fixed.items())
        check(f'torus action maps both faces to the faces with scaled lambda, c (h={h}, '
              f'{len(fixed)} prescribed entries)', ok and (18*h, 30*h) in fixed
              and len(fixed) == 24*h+1)
    x, y = h5.x, h5.y
    P = sp.Poly(x**3*y+2*x*y**4+7*x**2*y**2+3, x, y)
    R = sp.Poly(x*y**2+5*x**4+y, x, y)
    J = lambda A, B: A.diff(x)*B.diff(y)-A.diff(y)*B.diff(x)
    sub = {x: alpha*x, y: beta*y}
    Pa = sp.Poly(P.as_expr().subs(sub, simultaneous=True), x, y)
    Ra = sp.Poly(R.as_expr().subs(sub, simultaneous=True), x, y)
    check('Jacobian scales by alpha*beta under the torus action (chain rule instance)',
          sp.expand(J(Pa, Ra).as_expr()-alpha*beta*J(P, R).as_expr().subs(sub, simultaneous=True)) == 0)
    for m, n in ((2, 7), (3, 7)):
        check(f'normalized kappa exponent at ({m},{n}): alpha*beta/(alpha^(18(m+n)) beta^(30(m+n)))'
              f' = alpha^{1-18*(m+n)} beta^{1-30*(m+n)}',
              sp.simplify(alpha*beta/(alpha**(18*(m+n))*beta**(30*(m+n)))
                          - alpha**(1-18*(m+n))*beta**(1-30*(m+n))) == 0)


def support_and_faces(h5, X, S, key):
    """P1, P3 for one system: counts, support membership, prescribed entries."""
    for h, prefix, rows in ((S.m, 'f', S.F_ROWS), (S.n, 'g', S.G_ROWS)):
        model = h5.source_model(h, prefix)
        chart = {(a, 2*a-b): e for (a, b), e in model.items()}
        prescribed = {ij for ij, e in chart.items() if not e.is_Symbol}
        seen, orders = set(), {}
        for j in rows:
            coeffs = S.u_coefficients(prefix, j)
            for k, p in coeffs.items():
                if not p:
                    continue
                seen.add((k, j))
                if (k, j) in prescribed:
                    want = chart[(k, j)].subs({h5.c: 1, h5.lam: 1})
                    assert p == {(): Q(int(want.p), int(want.q))}, (key, prefix, j, k)
                else:
                    assert (k, j) in chart and any(kk for kk in p), (key, prefix, j, k)
            if -3*h < j < 6*h:
                orders[j] = X.f_range(j, h, S.edge)[1]
        want_orders = {j: (max(0, 3*j-3*h) if S.edge else 0) for j in orders}
        nvars = len(S.fnames if prefix == 'f' else S.gnames)
        want_n = 72*h*h-9*h if not S.edge else sum(
            6*h+2*j-max(0, -(-j//2))-max(0, 3*j-3*h) for j in range(-3*h+1, 6*h))
        check(f'{key} {prefix} (h={h}): every exponent in H5 support (4), all {len(prescribed)} '
              f'prescribed entries reproduced, delta-orders {"3j-3h" if S.edge else "0"}, '
              f'{nvars} coordinates',
              seen <= set(chart) and prescribed <= seen and orders == want_orders
              and nvars == want_n)


def random_point(S, rng):
    return {i: Q(rng.randint(-9, 9), rng.randint(1, 5)) for i in range(len(S.names))}


def numeric_rows(X, S, point):
    """{(t, k): [delta^k] row_t} from the builder's row parametrization at a
    point (flint univariate arithmetic; no symbolic generator involved)."""
    ctx = flint.fmpq_mpoly_ctx.get(('delta',), 'lex')
    d = ctx.gens()[0]
    pt = {name: X.fq(point[i]) for i, name in enumerate(S.names)}

    def num(prefix, j):
        names = S.fvars[j] if prefix == 'f' else S.gvars[j]
        gens = {'delta': d}
        gens.update({x: pt[x]*d**0 for x in names})
        return S.row_poly(prefix, j, gens)
    f = {i: num('f', i) for i in S.F_ROWS}
    g = {j: num('g', j) for j in S.G_ROWS}
    rows = defaultdict(lambda: 0*d)
    for i in S.F_ROWS:
        for j in S.G_ROWS:
            rows[i+j-1] += j*f[i].derivative('delta')*g[j]-i*f[i]*g[j].derivative('delta')
    rows[0] += pt['kappa']*d**0
    out = {}
    for t, p in rows.items():
        for mon, c in p.to_dict().items():
            out[(t, int(mon[0]))] = Q(int(c.p), int(c.q))
    return out, f, g


def to_u_basis(rows):
    """{(t, i): [u^i] row_t} from {(t, k): [delta^k] row_t}, delta=u-1."""
    by_t = defaultdict(dict)
    for (t, k), v in rows.items():
        by_t[t][k] = v
    out = {}
    for t, vals in by_t.items():
        top = max(vals)
        for i in range(top+1):
            s = sum((v*math.comb(k, i)*(-1)**(k-i) for k, v in vals.items() if k >= i), Q(0))
            if s:
                out[(t, i)] = s
    return out


def source_jacobian_oracle(h5, X, S, key, rng, trials=2):
    """P4: rows against the original-plane Jacobian J_(x,y)(P,Q)-kappa under
    (a,b)->(a,2a-b) and the chart determinant -1, computed with flint."""
    ctx = flint.fmpq_mpoly_ctx.get(('x', 'y'), 'degrevlex')
    x, y = ctx.gens()
    for trial in range(trials):
        point = random_point(S, rng)
        rows, f, g = numeric_rows(X, S, point)
        mine = to_u_basis(rows)
        polys = {}
        for prefix, table in (('f', f), ('g', g)):
            terms = {}
            for j, p in table.items():
                # delta-basis to u-basis coefficients of row j
                vals = {int(mon[0]): Q(int(c.p), int(c.q)) for mon, c in p.to_dict().items()}
                top = max(vals, default=-1)
                for i in range(top+1):
                    s = sum((v*math.comb(k, i)*(-1)**(k-i) for k, v in vals.items() if k >= i), Q(0))
                    if s:
                        a, b = i, 2*i-j
                        assert b >= 0, (key, prefix, j, i)
                        terms[(a, b)] = X.fq(s)
            polys[prefix] = ctx.from_dict(terms)
        P, R = polys['f'], polys['g']
        J = P.derivative('x')*R.derivative('y')-P.derivative('y')*R.derivative('x')
        J -= X.fq(point[S.index['kappa']])
        oracle = {}
        for mon, c in J.to_dict().items():
            a, b = int(mon[0]), int(mon[1])
            oracle[(2*a-b, a)] = -Q(int(c.p), int(c.q))
        check(f'{key} trial {trial}: all {len(mine)} row slots equal the source-derivative '
              f'oracle -J_(x,y)(P,Q)+kappa in the chart (a,b)->(a,2a-b)', mine == oracle)
    check(f'{key}: rows are exactly t={-3*S.m-3*S.n}..{6*S.m+6*S.n-2}',
          {t for (t, _) in rows} == set(range(-3*S.m-3*S.n, 6*S.m+6*S.n-1)))
    # the two extreme rows of (R4.10), -3(m+n)-1 and 6(m+n)-1, are zero symbolically
    ctx = flint.fmpq_mpoly_ctx.get(('delta',), 'lex')
    d = ctx.gens()[0]
    B = (1+d)*d**5
    top = 6*S.n*(B**(3*S.m)).derivative('delta')*B**(3*S.n) \
        - 6*S.m*B**(3*S.m)*(B**(3*S.n)).derivative('delta')
    check(f'{key}: the extreme rows t={-3*S.m-3*S.n-1} (two constants) and t={6*S.m+6*S.n-1} '
          f'(6n (B^3m)\' B^3n - 6m B^3m (B^3n)\') vanish identically',
          top.is_zero() and S.fvars[-3*S.m] == [] and S.gvars[-3*S.n] == [])


def periods_oracle(X, base, h5, rng):
    """P5: m=2 periods identical to the (2,3) builder's; m=3 periods equal
    the bivariate binomial coefficient at random points."""
    S2 = X.ExceptionalSystem(h5, 2, 7, 'edge')
    old = base.Stratum(h5)
    per2, old_per = S2.periods(), old.periods()

    def byname(p, names):
        return {tuple(sorted((names[i], e) for i, e in k)): c for k, c in p.items()}
    same = len(per2) == len(old_per) == 5 and all(
        t1 == t2 and v1 == v2 and byname(p1, S2.names) == byname(p2, old.names)
        for (t1, p1, v1), (t2, p2, v2) in zip(per2, old_per))
    check('m=2: the builder\'s five periods equal the (2,3) builder\'s U3 periods, '
          'same pivots f9_3 f8_4 f7_4 f6_5 f5_5', same
          and [v for _, _, v in per2] == ['f9_3', 'f8_4', 'f7_4', 'f6_5', 'f5_5'])
    S3 = X.ExceptionalSystem(h5, 3, 7, 'edge')
    per3 = S3.periods()
    m = 3
    point = random_point(S3, rng)
    ucoef = {j: {k: X.base.peval(p, point) for k, p in S3.u_coefficients('f', j).items()}
             for j in range(3*m-1, 6*m)}
    face = X.polar_face_series(m)
    ok = True
    for (tag, p, pivot), h in zip(per3, range(2, 3*m+1)):
        zl, el = h+1, h-1
        unit = {}
        for r in range(0, zl+1):
            for d in range(el+1):
                if r == 0:
                    unit[(0, d)] = Q(math.comb(15*m, d)*(-1)**d)
                else:
                    unit[(r, d)] = ucoef[6*m-r].get(18*m-2*r-d, Q(0))
        assert unit[(1, 0)] == face[1] and unit[(0, 0)] == 1
        unit.pop((0, 0))

        def multiply(a, b):
            result = defaultdict(lambda: Q(0))
            for (i, j), ai in a.items():
                for (k, ell), bk in b.items():
                    if i+k <= zl and j+ell <= el:
                        result[i+k, j+ell] += ai*bk
            return dict(result)
        result, term = Q(0), {(0, 0): Q(1)}
        for k in range(zl+el+1):
            result += X.rbinom(Q(h, 6*m), k)*term.get((zl, el), Q(0))
            term = multiply(term, unit)
        value = X.base.peval(p, point)
        piv = X.base.linear_in(p, S3.index[pivot])
        ok = ok and value == result and piv == Q(h, 6*m) and tag == f'period_{h}'
    check('m=3: P_2..P_9 equal [z^(h+1) eps^(h-1)] U^(h/18) (bivariate binomial oracle) '
          'at a random point, unit pivots h/18 on f{17-h}', ok and len(per3) == 8)


def face_oracle(X, h5, rng):
    """P7: the face restriction's [z^j] H^h against a direct expansion."""
    ctx = flint.fmpq_mpoly_ctx.get(('z',), 'lex')
    z = ctx.gens()[0]
    for face, (m, n) in (('A', (3, 7)), ('B', (2, 7))):
        S = X.ExceptionalSystem(h5, m, n, 'edge', face)
        point = random_point(S, rng)
        beta = X.fq(point[S.index['beta']])
        gamma = X.fq(point[S.index['gamma']]) if face == 'B' else None
        H = z*(z-beta)**5 if face == 'A' else z*(z-beta)**4*(z-gamma)
        hvals = {int(mon[0]): Q(int(c.p), int(c.q)) for mon, c in H.to_dict().items()}
        shape_ok = all(X.base.peval(p, {**point, S.index[f'h{i}']: hvals.get(i, Q(0))}) == 0
                       for (tag, p), i in zip(S.shape_equations(), range(1, 6)))
        pt = dict(point)
        for i in range(1, 6):
            pt[S.index[f'h{i}']] = hvals.get(i, Q(0))
        ok = shape_ok
        for prefix, h in (('f', m), ('g', n)):
            Hh = H**h
            coeffs = {int(mon[0]): Q(int(c.p), int(c.q)) for mon, c in Hh.to_dict().items()}
            for tag, p in S.face_equations():
                if tag.startswith('face_'+prefix):
                    j = int(tag[len('face_'+prefix):])
                    pt[S.index[X.vname(prefix, j, 0)]] = coeffs.get(j, Q(0))
                    ok = ok and X.base.peval(p, pt) == 0
        nz = X.base.peval(S.nonzero_equation()[1], pt)
        want = pt[S.index['t']]*pt[S.index['kappa']]*beta_q(beta, gamma)-1
        check(f'face {face} at ({m},{n}): shape relations and [z^j]H^h face equations vanish on '
              f'the direct expansion; nonzero equation t*kappa*(roots)-1', ok and nz == want)


def beta_q(beta, gamma):
    b = Q(int(beta.p), int(beta.q))
    if gamma is None:
        return b
    g = Q(int(gamma.p), int(gamma.q))
    return b*g*(b-g)


def rebuild_and_replay(X, h5, key, rng, workers, trials=1):
    """P6 for one system: deterministic rebuild, manifest hashes, symbolic
    rows against the numeric rows, elimination replay at random points."""
    manifest = json.loads((OUT/f'h10c_{key}.manifest.json').read_text())
    result = X.build(key, h5, workers=workers)
    S, info = result['system'], X.summary(result)
    want = manifest['summary']
    check(f'{key}: rebuilt counts equal the manifest: {info["variables_before"]}->'
          f'{info["variables_after"]} variables, {info["generators_before"]}->'
          f'{info["generators_after"]} generators, {info["terms_after"]} terms, '
          f'{len(info["eliminated"])} eliminated',
          all(info[k] == want[k] for k in ('variables_before', 'variables_after',
                                           'generators_before', 'generators_after',
                                           'terms_before', 'terms_after', 'degrees_after',
                                           'eliminated', 'absent_variables'))
          and info['inconsistent_generator'] is None and info['absent_variables'] == ['f0_0', 'g0_0'])
    texts, index, dropped = X.export_texts(S.names, result['final'], result['order'], workers)
    ok = True
    for char, suffix in ((0, 'Q'),)+tuple((p, f'p{p}') for p in X.PRIMES):
        meta = manifest['files'][f'h10c_{key}_{suffix}.ms']
        digest = hashlib.sha256(texts[char].encode()).hexdigest()
        ok = ok and digest == meta['sha256'] and len(texts[char].encode()) == meta['bytes'] \
            and meta['dropped_mod_p'] == dropped[char]
    check(f'{key}: the three msolve texts hash exactly as the manifest (sha256, sizes)', ok)
    # symbolic rows against the numeric rows
    point = random_point(S, rng)
    rows, _, _ = numeric_rows(X, S, point)
    sym = {(X.row_key(tag)[1], X.row_key(tag)[2]): X.base.peval(p, point)
           for tag, p in result['unreduced'] if tag.startswith('row_')}
    check(f'{key}: every symbolic row generator equals the numeric row at a random point '
          f'({len(sym)} generators)', sym == {k: v for k, v in rows.items() if v})
    # elimination replay
    elim = result['elim']
    unreduced = dict(result['unreduced'])
    final = dict(result['final'])
    for trial in range(trials):
        point = {i: Q(rng.randint(-9, 9), rng.randint(1, 5)) for i in result['order']}
        full = dict(point)
        for var, expr in elim.expr.items():
            full[var] = X.base.peval(expr, point)
        pivots_ok = all(X.base.peval(unreduced[src], full) == 0 for _, src in elim.record)
        same = all(X.base.peval(p, point) == X.base.peval(unreduced[tag], full)
                   for tag, p in final.items())
        dropped_ok = all(X.base.peval(unreduced[tag], full) == 0 for tag in elim.dropped)
        check(f'{key} trial {trial}: {len(elim.record)} closed forms solve their pivot generators, '
              f'{len(final)} reduced generators equal their sources, {len(elim.dropped)} dropped '
              f'generators vanish', pivots_ok and same and dropped_ok)
    # every pivot generator is linear with a nonzero rational coefficient of
    # its pivot variable once the other closed forms are substituted (in the
    # corner variants rounds 2-3 pivot on rows that became linear after the
    # zeros of round 1; the rule applies to the generator's current form)
    linear_ok = True
    for var_name, src in elim.record:
        var = S.index[var_name]
        others = {v: e for v, e in elim.expr.items() if v != var}
        q = X.substitute_many(unreduced[src], others)
        c = X.base.linear_in(q, var)
        linear_ok = linear_ok and X.pdeg(q) <= 1 and c is not None and c != 0
    check(f'{key}: every pivot generator is linear with a nonzero rational pivot '
          f'coefficient after the other closed forms are substituted ({len(elim.record)} pivots)',
          linear_ok)
    return result


def disk_hashes(X, key, ms_dir: Path):
    """The exported files on disk (outside the repository) against the
    committed manifest; skipped with a message when the files are absent."""
    manifest = json.loads((OUT/f'h10c_{key}.manifest.json').read_text())
    present = {name: ms_dir/name for name in manifest['files']
               if name.endswith('.ms') and (ms_dir/name).exists()}
    if not present:
        print(f'SKIP: {key}: no exported files under {ms_dir} (hashes are checked by the '
              f'rebuild in --full)', flush=True)
        return
    ok = all(hashlib.sha256(path.read_bytes()).hexdigest() == manifest['files'][name]['sha256']
             and path.stat().st_size == manifest['files'][name]['bytes']
             for name, path in present.items())
    check(f'{key}: {len(present)} exported msolve files on disk hash as the manifest', ok)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--full', action='store_true',
                        help='rebuild and replay all six systems (about 40 min)')
    parser.add_argument('--system', action='append', default=None,
                        help='rebuild and replay these systems (default: 25_edge)')
    parser.add_argument('--ms-dir', type=Path,
                        default=Path.home()/'data'/'jc2-scratch'/'cluster'/'h10-exceptional')
    parser.add_argument('--workers', type=int, default=12)
    parser.add_argument('--seed', type=int, default=20260915)
    args = parser.parse_args()
    started = time.monotonic()
    if not args.full and not args.system:
        def deadline(_signum, _frame):
            print('FAIL: 55-second deadline', flush=True)
            sys.exit(1)
        signal.signal(signal.SIGALRM, deadline)
        signal.alarm(55)
    rng = random.Random(args.seed)
    X = load(CAS/'h10_exceptional_systems.py', 'h10_exceptional_systems')
    base = X.base
    h5 = X.load_h5()
    check(f'pinned H5 checker blob {X.H5_BLOB[:12]} loads; builder imports the (2,3) builder',
          base.H5_BLOB == X.H5_BLOB)
    check('six systems: corner and edge at (2,5), (2,7), (3,7); deliverables the three corners',
          sorted(X.SYSTEMS) == ['25_corner', '25_edge', '27_corner', '27_edge', '37_corner', '37_edge']
          and all((X.SYSTEMS[k]['m'], X.SYSTEMS[k]['n']) == (int(k[0]), int(k[1])) for k in X.SYSTEMS)
          and X.DELIVERABLES == ('25_corner', '27_corner', '37_corner'))
    torus_action(h5, hs=(2, 3, 5, 7))
    global _WORK
    _WORK = (h5, X)
    items = [(key, 2 if args.full else 1, rng.randrange(1 << 30)) for key in sorted(X.SYSTEMS)]
    import multiprocessing as mp
    with mp.get_context('fork').Pool(len(items)) as pool:
        results = pool.map(_structural_worker, items, chunksize=1)
    for deferred in results:
        for name, condition in deferred:
            check(name, condition)
    periods_oracle(X, base, h5, rng)
    face_oracle(X, h5, rng)
    for key in sorted(X.SYSTEMS):
        disk_hashes(X, key, args.ms_dir)
    for key in (sorted(X.SYSTEMS) if args.full else (args.system or ['25_edge'])):
        rebuild_and_replay(X, h5, key, rng, args.workers, trials=2 if args.full else 1)
    print(f'ALL {COUNT} CHECKS PASSED in {time.monotonic()-started:.1f} s')


if __name__ == '__main__':
    main()
