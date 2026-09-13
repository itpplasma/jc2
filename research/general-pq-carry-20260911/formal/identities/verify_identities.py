#!/usr/bin/env python3
"""Independent verifier for the JC2 T5 identity files.

Checks every identity stored in identities_2_3.json, identities_2_5.json and
identities_2_7.json BY EXPANSION ONLY.  It does not import, execute or consult
the certificate reproducers (solve_chart_system_two_three.py,
solve_chart_system_two_five_seven.py) or any generator module: the only inputs
are the JSON files and SymPy's polynomial arithmetic.

What is checked
  * every `definitions` entry parses to a polynomial in its declared ring;
  * every derivative definition is RE-DERIVED from the polynomial it differentiates,
    using the ring's declared derivation table, and compared;
  * every identity of kind
      poly    : together/cancel/expand(lhs - rhs) is the zero polynomial;
      rat     : the same test, allowing denominators (rational-function identity);
      coeff   : the stated coefficient of the stated variable equals rhs;
      support : the stored polynomial's weighted degree is within the stated bound;
  * every identity id referenced by `side_conditions` and `dependency` exists.

Usage:  python3 verify_identities.py [files...]
Exit status 0 iff every check passes.
"""
import json
import os
import re
import sys
import time

import sympy as S
from sympy.parsing.sympy_parser import parse_expr, standard_transformations
from sympy.polys.rings import ring

IDENT = re.compile(r'[A-Za-z_][A-Za-z_0-9]*')
HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT = ['identities_2_3.json', 'identities_2_5.json', 'identities_2_7.json']


def norm(x):
    """Canonical form: expand; fall back to cancel only if denominators survive."""
    e = S.expand(x)
    if e == 0:
        return S.S.Zero
    if e.is_polynomial(*sorted(e.free_symbols, key=str)):
        return e
    return S.cancel(S.together(e))


def sparse_coeff(expr, subs_map, coeff_var, power, gens):
    """[coeff_var^power] of expr after substitution, evaluated in a sparse ring."""
    gens = list(gens)
    CR, *cg = ring(' '.join(gens), S.QQ)
    pmap = dict(zip(gens, cg))
    RR, X = ring(str(coeff_var), CR)
    cvs = S.Symbol(str(coeff_var))
    gsyms = [S.Symbol(g) for g in gens]

    def lift(co):
        return RR.ground_new(CR.domain.convert(S.Rational(co)))

    def to_sparse(p):
        out = RR.zero
        for mon, co in S.Poly(S.expand(p), cvs, *gsyms).terms():
            t = lift(co) * X**mon[0]
            for gi, e in zip(gens, mon[1:]):
                if e:
                    t = t * RR.ground_new(pmap[gi]**e)
            out = out + t
        return out

    keys = [k for k in subs_map if str(k) not in gens and str(k) != str(cvs)]
    values = {k: to_sparse(subs_map[k]) for k in keys}
    pows = {k: [RR.one] for k in keys}
    nk = len(keys)
    total = RR.zero
    for mon, co in S.Poly(S.expand(expr), *keys, cvs, *gsyms).terms():
        t = lift(co) * X**mon[nk]
        for k, e in zip(keys, mon[:nk]):
            while len(pows[k]) <= e:
                pows[k].append(pows[k][-1] * values[k])
            t = t * pows[k][e]
        for gi, e in zip(gens, mon[nk + 1:]):
            if e:
                t = t * RR.ground_new(pmap[gi]**e)
        total = total + t
    val = total.to_dict().get((power,), CR.zero)
    return val.as_expr() if hasattr(val, 'as_expr') else S.sympify(val)


class Failure(Exception):
    pass


class Checker:
    def __init__(self, path):
        with open(path) as fh:
            self.data = json.load(fh)
        self.path = path
        self.rings = self.data['rings']
        self.syms = {rg: {x: S.Symbol(x) for x in info['variables']}
                     for rg, info in self.rings.items()}
        self.defs = {}
        self.defring = {}
        self.stats = {'definitions': 0, 'derivatives_rederived': 0,
                      'poly': 0, 'rat': 0, 'coeff': 0, 'support': 0,
                      'load-bearing': 0, 'auxiliary': 0}
        self.failures = []

    # -- parsing -------------------------------------------------------
    def local(self, rings):
        loc = {}
        for rg in rings:
            loc.update(self.syms[rg])
        for nm in self.defs:
            if self.defring[nm] in rings:
                loc[nm] = S.Symbol('__d_' + nm)
        return loc

    def parse(self, text, rings):
        loc = self.local(rings)
        unknown = set(IDENT.findall(text)) - set(loc)
        if unknown:
            raise Failure('unknown identifiers %s in %r' % (sorted(unknown), text))
        e = parse_expr(text, local_dict=loc, transformations=standard_transformations)
        sub = {S.Symbol('__d_' + nm): val for nm, val in self.defs.items()
               if self.defring[nm] in rings}
        return S.expand(e.xreplace(sub))

    # -- definitions ---------------------------------------------------
    def check_definitions(self):
        for entry in self.data['definitions']:
            nm, rg = entry['name'], entry['ring']
            allowed = set(self.syms[rg])
            loc = dict(self.syms[rg])
            unknown = set(IDENT.findall(entry['expanded'])) - allowed
            if unknown:
                raise Failure('definition %s uses non-ring symbols %s' % (nm, sorted(unknown)))
            e = parse_expr(entry['expanded'], local_dict=loc,
                           transformations=standard_transformations)
            e = S.expand(e)
            if e != 0 and not e.is_polynomial(*sorted(e.free_symbols, key=str)):
                raise Failure('definition %s is not a polynomial' % nm)
            if entry.get('terms') is not None:
                got = len(S.Add.make_args(e)) if e != 0 else 0
                if got != entry['terms']:
                    raise Failure('definition %s: stored term count %d, found %d'
                                  % (nm, entry['terms'], got))
            self.defs[nm] = e
            self.defring[nm] = rg
            self.stats['definitions'] += 1
        # re-derive every derivative definition from its source
        for entry in self.data['definitions']:
            if entry['kind'] != 'derivative':
                continue
            nm, rg = entry['name'], entry['ring']
            src = self.defs[entry['of']]
            if entry['wrt'] == 'w':
                want = S.expand(S.diff(src, S.Symbol('w')))
            else:
                table = self.rings[rg]['derivation_d_dr']
                want = S.S.Zero
                for var, image in table.items():
                    img = parse_expr(image, local_dict=dict(self.syms[rg]),
                                     transformations=standard_transformations)
                    if img == 0:
                        continue
                    want += S.diff(src, S.Symbol(var)) * img
                want = S.expand(want)
            if S.expand(want - self.defs[nm]) != 0:
                raise Failure('derivative definition %s does not match d(%s)/d%s'
                              % (nm, entry['of'], entry['wrt']))
            self.stats['derivatives_rederived'] += 1

    # -- identities ----------------------------------------------------
    def check_identity(self, it):
        rg = it['ring']
        subs_ring = it.get('subs_ring')
        rings = (rg,) if not subs_ring or subs_ring == rg else (rg, subs_ring)
        L = self.parse(it['lhs'], rings)
        L0 = L
        R = self.parse(it['rhs'], rings) if 'rhs' in it else None
        smap = {}
        engine = it.get('engine', 'dense')
        if 'subs' in it:
            for k, v in it['subs'].items():
                smap[S.Symbol(k)] = self.parse(v, rings)
            if engine != 'sparse':
                L = S.expand(L.xreplace(smap))
            if R is not None:
                R = S.expand(R.xreplace(smap))
        kind = it['kind']
        if kind in ('poly', 'rat'):
            d = norm(L - R)
            if d != 0:
                raise Failure('%s: residual %s' % (it['id'], d))
            if kind == 'poly':
                for side in (L, R):
                    se = S.expand(side)
                    if se != 0 and not se.is_polynomial(*sorted(se.free_symbols, key=str)):
                        raise Failure('%s: declared poly but has a denominator' % it['id'])
        elif kind == 'coeff':
            cv = it['coeff_of']['variable']
            pw = it['coeff_of']['power']
            if engine == 'sparse':
                gens = [g for g in self.rings[subs_ring]['variables'] if g != cv]
                got = sparse_coeff(L0, smap, cv, pw, gens)
            else:
                got = S.Poly(norm(L), S.Symbol(cv)).nth(pw)
            if norm(got - R) != 0:
                raise Failure('%s: coefficient mismatch %s' % (it['id'], norm(got - R)))
        elif kind == 'support':
            wts = it['weights']
            p = S.Poly(norm(L), *[S.Symbol(x) for x in wts])
            deg = max(sum(i * wts[x] for i, x in zip(mon, wts)) for mon, _ in p.terms())
            if deg > it['weighted_degree_bound']:
                raise Failure('%s: weighted degree %d exceeds %d'
                              % (it['id'], deg, it['weighted_degree_bound']))
        else:
            raise Failure('%s: unknown kind %r' % (it['id'], kind))
        self.stats[kind] += 1
        self.stats[it['role']] += 1

    def check_references(self):
        known = {it['id'] for it in self.data['identities']}
        for sc in self.data.get('side_conditions', []):
            for i in sc.get('used_by', []):
                if i not in known:
                    raise Failure('side condition %s references unknown identity %s' % (sc['id'], i))
        dep = self.data.get('dependency', {})
        listed = set(dep.get('load_bearing_identities', [])) | set(dep.get('auxiliary_identities', []))
        if listed != known:
            raise Failure('dependency lists do not cover exactly the identities: %s'
                          % sorted(listed ^ known))
        for step in dep.get('load_bearing_chain', []):
            for i in step['identities']:
                if i not in known:
                    raise Failure('chain step %s references unknown identity %s' % (step['step'], i))

    def run(self):
        t0 = time.time()
        self.check_definitions()
        for it in self.data['identities']:
            try:
                self.check_identity(it)
            except Failure as exc:
                self.failures.append(str(exc))
            except Exception as exc:                      # noqa: BLE001
                self.failures.append('%s: %s: %s' % (it['id'], type(exc).__name__, exc))
        self.check_references()
        self.elapsed = time.time() - t0
        return not self.failures


def main(argv):
    files = argv[1:] or [os.path.join(HERE, f) for f in DEFAULT]
    total = {'definitions': 0, 'derivatives_rederived': 0, 'poly': 0, 'rat': 0,
             'coeff': 0, 'support': 0, 'load-bearing': 0, 'auxiliary': 0}
    bad = 0
    for path in files:
        c = Checker(path)
        ok = c.run()
        st = c.stats
        for k in total:
            total[k] += st[k]
        n = len(c.data['identities'])
        print('%-24s case %-12s %3d identities  (%d poly, %d rat, %d coeff, %d support)'
              % (os.path.basename(path), c.data['case'], n,
                 st['poly'], st['rat'], st['coeff'], st['support']))
        print('%-24s %3d definitions, %d derivative definitions re-derived'
              % ('', st['definitions'], st['derivatives_rederived']))
        print('%-24s %3d load-bearing, %d auxiliary, %d side conditions recorded'
              % ('', st['load-bearing'], st['auxiliary'],
                 len(c.data.get('side_conditions', []))))
        if c.failures:
            bad += len(c.failures)
            for f in c.failures:
                print('    FAIL %s' % f)
        print('%-24s %s in %.1f s' % ('', 'ALL CHECKS PASS' if ok else 'FAILURES', c.elapsed))
        print()
    print('TOTAL  %d identities verified by expansion (%d poly, %d rat, %d coeff, %d support); '
          '%d definitions, %d derivative definitions re-derived; %d load-bearing, %d auxiliary.'
          % (total['poly'] + total['rat'] + total['coeff'] + total['support'],
             total['poly'], total['rat'], total['coeff'], total['support'],
             total['definitions'], total['derivatives_rederived'],
             total['load-bearing'], total['auxiliary']))
    print('RESULT: %s' % ('PASS' if bad == 0 else 'FAIL (%d)' % bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
