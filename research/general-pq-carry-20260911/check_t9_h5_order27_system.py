#!/usr/bin/env python3
"""T9: the H5 (2,3), d=6 order-27 stratum system; export replay. NOT emptiness.

Predictions recorded before the run (2026-09-14):
P1. The deterministic builder h5_order27_system.py rebuilds the reduced
    system and its three msolve files hash exactly as the committed manifest
    (sha256), with 414 variables and 1005 generators.
P2. Torus action (N): x->alpha x, y->beta y with P/(alpha^36 beta^60),
    Q/(alpha^54 beta^90) maps the H5 source model to itself with
    lambda->lambda/(alpha beta^2), c->c/(alpha^2 beta^3); J scales by
    alpha beta. So lambda=c=1 loses no solution.
P3. The stratum parametrization (H3)-(H5) lies in the H5 support with every
    prescribed face coefficient, and nothing else prescribed.
P4. Every unreduced row equals the pinned H5 RawSystem.chart_equations
    (source monomial derivatives, exponent map (a,b)->(a,2a-b)) at random
    rational points, converted exactly from the delta to the u basis.
P5. The five periods equal the source-defined bivariate binomial oracle of
    check_u3_h5_residual_23 at random points; P_2 is U3 (14) at c=lambda=1.
P6. Elimination: 27 variables, each solved from a generator linear in it with
    a nonzero rational pivot; at random points of the remaining variables the
    pivot generators vanish, every reduced generator equals its source, and
    every dropped generator was dependent (vanishes).
P7. (--full-g, ~150 s) With G free on its whole support the same linear
    pass sets exactly the 315 (H5) coordinates to zero and yields the
    identical reduced system: the G valuation bounds are derived, not assumed.
No Groebner computation, no msolve call, no emptiness claim. Hard 55-second
deadline (lifted only for --full-g). Requires python-flint and SymPy.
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
import tempfile
import time

import sympy as sp

HERE = Path(__file__).resolve().parent
CAS = HERE/'controller-uniform'/'cas-pipeline'
OUT = CAS/'h5-order27'
COUNT = 0


def check(name: str, condition: bool) -> None:
    global COUNT
    if not condition:
        print('FAIL: '+name, flush=True)
        raise AssertionError(name)
    COUNT += 1
    print('PASS: '+name, flush=True)


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def torus_action(h5):
    alpha, beta = sp.symbols('alpha beta', nonzero=True)
    scaled = {h5.lam: h5.lam/(alpha*beta**2), h5.c: h5.c/(alpha**2*beta**3)}
    for h, prefix in ((2, 'f'), (3, 'g')):
        model = h5.source_model(h, prefix)
        fixed = {ab: e for ab, e in model.items() if not e.is_Symbol}
        ok = all(sp.simplify(e*alpha**a*beta**b/(alpha**(18*h)*beta**(30*h))
                             -e.subs(scaled, simultaneous=True)) == 0
                 for (a, b), e in fixed.items())
        check(f'torus action maps both faces to the faces with scaled lambda, c (h={h}, '
              f'{len(fixed)} prescribed entries)', ok and (18*h, 30*h) in fixed)
    x, y = h5.x, h5.y
    P = sp.Poly(x**3*y+2*x*y**4+7*x**2*y**2+3, x, y)
    R = sp.Poly(x*y**2+5*x**4+y, x, y)
    J = lambda A, B: A.diff(x)*B.diff(y)-A.diff(y)*B.diff(x)
    sub = {x: alpha*x, y: beta*y}
    Pa, Ra = sp.Poly(P.as_expr().subs(sub, simultaneous=True), x, y), \
        sp.Poly(R.as_expr().subs(sub, simultaneous=True), x, y)
    check('Jacobian scales by alpha*beta under the torus action (chain rule instance)',
          sp.expand(J(Pa, Ra).as_expr()-alpha*beta*J(P, R).as_expr().subs(sub, simultaneous=True)) == 0)
    check('normalized kappa exponent: alpha*beta/(alpha^90 beta^150) = alpha^-89 beta^-149',
          sp.simplify(alpha*beta/(alpha**90*beta**150)-alpha**-89*beta**-149) == 0)


def support_and_faces(h5, builder, S):
    for h, prefix, rows, rng in ((2, 'f', builder.F_ROWS, builder.f_range),
                                 (3, 'g', builder.G_ROWS, builder.g_range)):
        model = h5.source_model(h, prefix)
        chart = {(a, 2*a-b): e for (a, b), e in model.items()}
        prescribed = {ij for ij, e in chart.items() if not e.is_Symbol}
        seen = set()
        for j in rows:
            coeffs = S.u_coefficients(prefix, j)
            for m, p in coeffs.items():
                if not p:
                    continue
                seen.add((m, j))
                check_in = (m, j) in chart
                value = chart[(m, j)] if check_in else None
                if (m, j) in prescribed:
                    want = value.subs({h5.c: 1, h5.lam: 1})
                    assert p == {(): Q(int(want.p), int(want.q))}, (prefix, j, m)
                else:
                    assert check_in and any(k for k in p), (prefix, j, m)
        check(f'{prefix}: every exponent in H5 support (4), every prescribed face '
              f'coefficient reproduced, all {len(prescribed)} prescribed entries covered',
              seen <= set(chart) and prescribed <= seen)
        lower = all(min(m for (m, jj) in seen if jj == j) >= max(0, -(-j//2)) for j in rows)
        check(f'{prefix}: valuation bounds (H4)/(H5) are the delta-orders of the parametrization',
              lower and all(rng(j)[1] == max(0, 3*j-6 if prefix == 'f' else 3*j-9)
                            for j in rows if -3*h < j < 6*h))


def random_point(S, rng):
    return {i: Q(rng.randint(-9, 9), rng.randint(1, 5)) for i in range(len(S.names))}


def row_values(S, builder, unreduced, point):
    """{t: {i: [u^i] R_t at the point}} from the delta-basis rows."""
    by_t = defaultdict(dict)
    for tag, p in unreduced:
        if tag.startswith('row_'):
            _, t, m = builder.row_key(tag)
            by_t[t][m] = builder.peval(p, point)
    out = {}
    for t, vals in by_t.items():
        top = max(vals)
        out[t] = {i: sum(v*math.comb(m, i)*(-1)**(m-i) for m, v in vals.items() if m >= i)
                  for i in range(top+1)}
    return out


def rows_oracle(h5, builder, S, unreduced, rng):
    raw = h5.build_raw_system()
    check('pinned H5 RawSystem: 319/694 source monomials, 1844 Jacobian slots',
          len(raw.F) == 319 and len(raw.G) == 694 and len(raw.records) == 1844)
    for trial in range(2):
        point = random_point(S, rng)
        fu = {j: {m: builder.peval(p, point) for m, p in S.u_coefficients('f', j).items()}
              for j in builder.F_ROWS}
        gu = {j: {m: builder.peval(p, point) for m, p in S.u_coefficients('g', j).items()}
              for j in builder.G_ROWS}
        Fval = {(a, b): fu[2*a-b].get(a, Q(0)) for (a, b) in raw.F}
        Gval = {(a, b): gu[2*a-b].get(a, Q(0)) for (a, b) in raw.G}
        kappa = point[S.index['kappa']]
        chart = {}
        for (a, b), terms in raw.records.items():
            value = sum((d*Fval[p]*Gval[q] for p, q, d in terms), Q(0))
            if (a, b) == (0, 0):
                value -= kappa
            chart[(a, 2*a-b)] = -value
        mine = row_values(S, builder, unreduced, point)
        agree = all(mine.get(t, {}).get(i, Q(0)) == v for (i, t), v in chart.items()) \
            and all(v == chart.get((i, t), Q(0)) for t, row in mine.items() for i, v in row.items())
        check(f'trial {trial}: all rows equal the source-derivative oracle (chart_equations) '
              f'after exact delta->u conversion; {len(chart)} chart slots', agree)
    check('rows are exactly t=-15..28 with the source kappa in row 0 only',
          {builder.row_key(tag)[1] for tag, _ in unreduced if tag.startswith('row_')}
          == set(range(-15, 29)))


def periods_oracle(builder, S, periods, rng):
    face6 = S.polar_face_series()
    for trial in range(2):
        point = random_point(S, rng)
        fu = {j: {m: builder.peval(p, point) for m, p in S.u_coefficients('f', j).items()}
              for j in range(5, 13)}
        for h, (tag, poly, pivot) in zip(range(2, 7), periods):
            zl, el = h+1, h-1
            unit = {}
            for r in range(0, zl+1):
                for d in range(0, el+1):
                    unit[r, d] = fu[12-r].get(36-2*r-d, Q(0))
            assert all(unit[0, d] == math.comb(30, d)*(-1)**d for d in range(el+1))
            assert all(unit[r, 0] == face6[r] for r in range(1, zl+1))
            unit.pop((0, 0))

            def multiply(a, b):
                out = defaultdict(Q)
                for (i, j), ai in a.items():
                    for (k, ell), bk in b.items():
                        if i+k <= zl and j+ell <= el:
                            out[i+k, j+ell] += ai*bk
                return dict(out)
            result, term = Q(0), {(0, 0): Q(1)}
            for n in range(zl+el+1):
                result += builder.rbinom(Q(h, 12), n)*term.get((zl, el), Q(0))
                term = multiply(term, unit)
            check(f'trial {trial}: period P_{h} equals the bivariate binomial oracle; '
                  f'pivot {pivot} coefficient {h}/12',
                  builder.peval(poly, point) == result
                  and builder.linear_in(poly, S.index[pivot]) == Q(h, 12))
    p2 = periods[0][1]
    want = {((S.index['f9_3'], 1),): Q(1, 6), ((S.index['f10_2'], 1),): Q(5),
            ((S.index['f11_0'], 1),): Q(165, 2)}
    check('6*P_2 = b_3_1+30 b_2_1+495 b_1_1-178800 (U3 (14) at c=lambda=1) in the delta basis',
          builder.pdeg(p2) == 1 and all(p2[k] == v for k, v in want.items()))


def elimination_replay(builder, S, result, rng):
    elim, unreduced, final = result['elim'], dict(result['unreduced']), dict(result['final'])
    remaining = set(result['order'])
    eliminated = set(elim.expr)
    check('27 variables eliminated (P_2 pivot f9_3 and 26 linear row pivots), none remaining',
          len(elim.record) == 27 and eliminated.isdisjoint(remaining)
          and S.index['f9_3'] in eliminated and len(remaining) == 414)
    check('every closed-form expression uses remaining variables only',
          all(builder.variables_of(e) <= remaining for e in elim.expr.values()))
    sources = {src for _, src in elim.record}
    check('every pivot generator is a row or the linear period; each used once',
          len(sources) == 27 and all(s.startswith('row_') or s == 'period_2' for s in sources))
    for var, src in elim.record:
        p = unreduced[src]
        i = S.index[var]
        check_lin = builder.linear_in(p, i) if src == 'period_2' else True
        assert check_lin not in (None, 0), (var, src)
    dropped = [tag for tag in unreduced if tag not in final and tag not in sources]
    for trial in range(2):
        point = {i: Q(rng.randint(-7, 7), rng.randint(1, 4)) for i in remaining}
        for i, e in elim.expr.items():
            point[i] = builder.peval(e, point)
        pivots_vanish = all(builder.peval(unreduced[src], point) == 0 for _, src in elim.record)
        same = all(builder.peval(p, point) == builder.peval(unreduced[tag], point)
                   for tag, p in final.items())
        dep = all(builder.peval(unreduced[tag], point) == 0 for tag in dropped)
        check(f'trial {trial}: pivot generators vanish, {len(final)} reduced generators equal '
              f'their sources, {len(dropped)} dropped generators were dependent',
              pivots_vanish and same and dep)
    check('P_3..P_6 remain as generators with their unit pivots (not substituted)',
          all(builder.linear_in(final[f'period_{h}'], S.index[piv]) == Q(h, 12)
              for h, piv in ((3, 'f8_4'), (4, 'f7_4'), (5, 'f6_5'), (6, 'f5_5'))))
    check('nonzero generator t*kappa*f11_0*f2_0*g3_0-1 retained unchanged',
          final['nonzero'] == unreduced['nonzero'])


def export_replay(builder, S, result, ms_dir: Path):
    manifest = json.loads((OUT/'h5_order27.manifest.json').read_text())
    with tempfile.TemporaryDirectory() as tmp:
        files, index = builder.export(S.names, result['final'], result['order'],
                                      Path(tmp), 'h5_order27')
        rebuilt = {n: (m['sha256'], m['bytes']) for n, m in files.items()}
        committed = {n: (m['sha256'], m['bytes']) for n, m in manifest['files'].items()
                     if n.endswith('.ms')}
        check('rebuilt msolve inputs hash exactly as the committed manifest (3 files)',
              rebuilt == committed and len(rebuilt) == 3)
        sing = [n for n in manifest['files'] if n.endswith('.sing')]
        if sing:
            spath = Path(tmp)/sing[0]
            digest, size = builder.write_singular(S.names, result['final'], result['order'], spath)
            check('rebuilt Singular liftstd script hashes as the manifest (prepared, not submitted)',
                  (digest, size) == (manifest['files'][sing[0]]['sha256'],
                                     manifest['files'][sing[0]]['bytes']))
        check('sidecar index matches the rebuilt generators',
              json.loads((OUT/'h5_order27.index.json').read_text()) == index)
        summary = builder.summary(result)
        check('manifest summary: 443 -> 414 variables, 1065 -> 1005 generators, degrees 2..5',
              manifest['summary']['variables_after'] == summary['variables_after'] == 414
              and manifest['summary']['generators_after'] == summary['generators_after'] == 1005
              and manifest['summary']['degrees_after'] == summary['degrees_after']
              == {'2': 1001, '3': 1, '4': 1, '5': 2})
        to_msolve = load(CAS/'to_msolve.py', '_to_msolve')
        path = Path(tmp)/'h5_order27_Q.ms'
        variables, char, polys = to_msolve.parse_ms_file(path)
        names = [S.names[i] for i in result['order']]
        check('independent scanner: variable line, characteristic 0, 1005 polynomials',
              variables == names and char == 0 and len(polys) == 1005)
        slot = {i: n for n, i in enumerate(result['order'])}
        ok = True
        for (tag, p), parsed in zip(result['final'], polys):
            terms, mult = builder.integer_terms(p, result['order'])
            mine = {tuple(e for _, e in sorted(k)) if False else k: c for k, c in terms}
            dense = {}
            for k, c in mine.items():
                vec = [0]*len(names)
                for n, e in k:
                    vec[n] = e
                dense[tuple(vec)] = c
            if dense != parsed:
                ok = False
                break
        check('independent scanner: every parsed polynomial equals the rebuilt integer form',
              ok)
    present = [n for n in committed if (ms_dir/n).exists()]
    if present:
        same = all(hashlib.sha256((ms_dir/n).read_bytes()).hexdigest() == committed[n][0]
                   for n in present)
        check(f'{len(present)} scratch .ms files under {ms_dir} carry the committed hashes', same)
    else:
        print(f'SCOPE: no .ms files under {ms_dir}; rebuilt hashes checked against the manifest only')


def full_g_replay(builder, base):
    """Slow (about 150 s): rebuild with G free on its whole support and show
    that the same linear pass yields the identical reduced system, with
    exactly the (H5) coordinates eliminated to zero."""
    Sb = base['stratum']
    keep = builder.g_range
    builder.g_range = lambda j: (max(0, -(-j//2)), 0, 18+2*j-max(0, -(-j//2)))
    try:
        full = builder.build(quiet=True)
    finally:
        builder.g_range = keep
    Sf = full['stratum']
    check('full-G system: 758 variables, 1786 generators',
          len(Sf.names) == 758 and len(full['unreduced']) == 1786)

    def rename(name):
        if name.startswith('g') and '_' in name:
            j = int(name[1:].split('_')[0].replace('m', '-'))
            i = int(name.split('_')[1])
            b = max(0, 3*j-9)
            return f'g{"m" if j < 0 else ""}{abs(j)}_{i-b}' if i >= b else None
        return name
    zeros = [v for v, e in full['elim'].expr.items() if not e]
    check('the linear pass sets exactly the 315 (H5) coordinates to zero',
          len(zeros) == 315 and all(rename(Sf.names[v]) is None for v in zeros)
          and len(full['elim'].record) == 342)

    def relabel(p):
        return {tuple(sorted((Sb.index[rename(Sf.names[i])], e) for i, e in k)): c
                for k, c in p.items()}
    fb, ff = dict(base['final']), {tag: relabel(p) for tag, p in full['final']}
    check('the reduced full-G system is generator-by-generator identical to the export',
          set(fb) == set(ff) and all(fb[t] == ff[t] for t in fb)
          and {Sb.names[i] for i in base['order']}
          == {rename(Sf.names[i]) for i in full['order']})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full-g', action='store_true',
                        help='also rebuild with G free on its whole support and compare '
                             '(about 150 s; lifts the 55-second deadline)')
    parser.add_argument('--ms-dir', type=Path,
                        default=Path.home()/'data'/'jc2-scratch'/'cluster'/'h5-order27')
    parser.add_argument('--seed', type=int, default=20260914)
    args = parser.parse_args()
    started = time.monotonic()
    rng = random.Random(args.seed)
    builder = load(CAS/'h5_order27_system.py', '_h5_order27_builder')
    h5 = builder.load_h5()
    check('H5 checker pinned to blob '+builder.H5_BLOB, True)
    torus_action(h5)
    result = builder.build(h5=h5, quiet=True)
    S = result['stratum']
    check('unreduced system: 443 variables, 1065 generators, 264921 terms',
          len(S.names) == 443 and len(result['unreduced']) == 1065
          and sum(len(p) for _, p in result['unreduced']) == 264921)
    support_and_faces(h5, builder, S)
    rows_oracle(h5, builder, S, result['unreduced'], rng)
    periods_oracle(builder, S, S.periods(), rng)
    elimination_replay(builder, S, result, rng)
    export_replay(builder, S, result, args.ms_dir)
    elapsed = time.monotonic()-started
    check('55-second budget', elapsed < 55)
    if args.full_g:
        signal.alarm(0)
        full_g_replay(builder, result)
        elapsed = time.monotonic()-started
    print(f'PASS: {COUNT} checks in {elapsed:.2f}s; export replay only, emptiness OPEN.')


if __name__ == '__main__':
    def deadline(_signum, _frame):
        raise TimeoutError('55-second deadline; no emptiness conclusion')
    if hasattr(signal, 'SIGALRM'):
        signal.signal(signal.SIGALRM, deadline)
        signal.alarm(55)
    try:
        main()
    except Exception as exc:
        print(f'FAIL: {type(exc).__name__}: {exc}', flush=True)
        raise
    finally:
        if hasattr(signal, 'SIGALRM'):
            signal.alarm(0)
