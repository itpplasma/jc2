"""JSON builder + generation-time self-check for the T5 identity files."""
import json
import re
import sympy as S
from sympy.parsing.sympy_parser import parse_expr, standard_transformations
from sparse_eval import sparse_coeff

IDENT = re.compile(r'[A-Za-z_][A-Za-z_0-9]*')


def norm(x):
    """Normalization used by BOTH the generator and verify_identities.py."""
    e = S.expand(x)
    if e == 0:
        return S.S.Zero
    if e.is_polynomial(*sorted(e.free_symbols, key=str)):
        return e
    return S.cancel(S.together(e))


class Builder:
    def __init__(self, case, title, sources, scope):
        self.data = {
            'schema': 'jc2-T5-identities/1',
            'case': case,
            'title': title,
            'scope': scope,
            'sources': sources,
            'conventions': {},
            'rings': {},
            'definitions': [],
            'identities': [],
            'side_conditions': [],
            'dependency': {},
            'lean_sketch': [],
        }
        self._defs = {}          # name -> sympy expr (fully expanded, ring vars only)
        self._defring = {}       # name -> ring name
        self._ringsyms = {}      # ring name -> {str: Symbol}
        self._ids = set()

    # ---- rings -------------------------------------------------------
    def ring(self, name, variables, derivation=None, note=''):
        self.data['rings'][name] = {
            'base_field': 'Q',
            'variables': list(variables),
            'derivation_d_dr': derivation or {},
            'note': note,
        }
        self._ringsyms[name] = {x: S.Symbol(x) for x in variables}

    # ---- definitions -------------------------------------------------
    def define(self, name, expr, ring, kind='primitive', of=None, wrt=None, note=''):
        e = S.expand(expr)
        allowed = set(self._ringsyms[ring])
        bad = {str(x) for x in e.free_symbols} - allowed
        assert not bad, ('definition %s leaves ring %s: %s' % (name, ring, bad))
        assert name not in self._defs, name
        assert name not in allowed, ('definition shadows a ring variable: ' + name)
        entry = {'name': name, 'ring': ring, 'kind': kind,
                 'terms': len(S.Add.make_args(e)) if e != 0 else 0,
                 'expanded': str(e)}
        if of is not None:
            entry['of'] = of
            entry['wrt'] = wrt
        if note:
            entry['note'] = note
        self.data['definitions'].append(entry)
        self._defs[name] = e
        self._defring[name] = ring
        return e

    # ---- evaluation (mirrors the verifier) ---------------------------
    def _local(self, rings):
        loc = {}
        for rg in rings:
            loc.update(self._ringsyms[rg])
        for nm in self._defs:
            if self._defring[nm] in rings:
                loc[nm] = S.Symbol('__def_' + nm)
        return loc

    def _parse(self, text, rings):
        loc = self._local(rings)
        names = set(IDENT.findall(text))
        unknown = names - set(loc)
        assert not unknown, ('unknown identifiers %s in %r' % (unknown, text))
        e = parse_expr(text, local_dict=loc, transformations=standard_transformations,
                       evaluate=True)
        sub = {S.Symbol('__def_' + nm): val for nm, val in self._defs.items()
               if self._defring[nm] in rings}
        return S.expand(e.xreplace(sub))

    # ---- identities --------------------------------------------------
    def ident(self, ident_id, name, role, kind, ring, lhs, rhs, claim,
              note='', subs=None, subs_ring=None, coeff_var=None, coeff_power=None,
              weights=None, bound=None, lean=None, engine='dense'):
        assert ident_id not in self._ids, ident_id
        self._ids.add(ident_id)
        rings = (ring,) if not subs_ring or subs_ring == ring else (ring, subs_ring)
        L = self._parse(lhs, rings)
        L0 = L
        R = self._parse(rhs, rings) if rhs is not None else None
        smap = {}
        if subs:
            for kk, vv in subs.items():
                key = S.Symbol(kk)
                smap[key] = self._parse(vv, rings)
            if engine != 'sparse':
                L = S.expand(L.xreplace(smap))
            if R is not None:
                R = S.expand(R.xreplace(smap))
        if kind in ('poly', 'rat'):
            diff = norm(L - R)
            assert diff == 0, (ident_id, 'residual', diff)
        elif kind == 'coeff':
            if engine == 'sparse':
                got = sparse_coeff(L0, smap, coeff_var, coeff_power,
                                   [g for g in self._ringsyms[subs_ring] if g != coeff_var])
            else:
                got = S.Poly(norm(L), S.Symbol(coeff_var)).nth(coeff_power)
            assert norm(got - R) == 0, (ident_id, 'coeff', norm(got - R))
        elif kind == 'support':
            p = S.Poly(norm(L), *[S.Symbol(x) for x in weights])
            deg = max(sum(i * weights[x] for i, x in zip(mon, weights))
                      for mon, _ in p.terms())
            assert deg <= bound, (ident_id, 'weighted degree', deg, bound)
        else:
            raise ValueError(kind)
        entry = {'id': ident_id, 'order': len(self.data['identities']) + 1,
                 'name': name, 'role': role, 'kind': kind, 'ring': ring,
                 'claim': claim, 'lhs': lhs}
        if rhs is not None:
            entry['rhs'] = rhs
        if subs:
            entry['subs'] = subs
            entry['subs_ring'] = subs_ring or ring
        if coeff_var is not None:
            entry['coeff_of'] = {'variable': coeff_var, 'power': coeff_power}
        if engine != 'dense':
            entry['engine'] = engine
        if weights is not None:
            entry['weights'] = weights
            entry['weighted_degree_bound'] = bound
        if note:
            entry['note'] = note
        entry['lean'] = lean or self._lean(ident_id, kind, lhs, rhs, claim)
        self.data['identities'].append(entry)

    @staticmethod
    def _lean(ident_id, kind, lhs, rhs, claim):
        f = lambda x: (x or '').replace('**', '^')
        if kind in ('poly', 'rat'):
            tac = 'ring' if kind == 'poly' else 'field_simp; ring'
            return ('-- %s : %s\n-- example : %s = %s := by\n--   simp only [defs]; %s'
                    % (ident_id, claim, f(lhs), f(rhs), tac))
        if kind == 'coeff':
            return ('-- %s : %s\n-- (coefficient extraction: MvPolynomial.coeff, then `ring`)\n'
                    '-- example : coeff (%s) = %s := by simp only [defs]; ring'
                    % (ident_id, claim, f(lhs), f(rhs)))
        return ('-- %s : %s\n-- (support/degree bound: `Polynomial.degree_le` style, decide by `decide`/`norm_num`)'
                % (ident_id, claim))

    # ---- renumbering and lookup --------------------------------------
    def renumber(self, prefix):
        old2new = {}
        for i, it in enumerate(self.data['identities'], 1):
            new = '%s%02d' % (prefix, i)
            old2new[it['id']] = new
            it['lean'] = it['lean'].replace(it['id'], new, 1)
            it['id'] = new
            it['order'] = i
        for sc in self.data['side_conditions']:
            sc['used_by'] = [old2new.get(x, x) for x in sc.get('used_by', [])]
        self._ids = set(old2new.values())

    def bid(self, name):
        for it in self.data['identities']:
            if it['name'] == name:
                return it['id']
        raise KeyError(name)

    def bids(self, *names):
        return [self.bid(n) for n in names]

    def bpre(self, prefix):
        return [it['id'] for it in self.data['identities'] if it['name'].startswith(prefix)]

    def by_role(self, role):
        return [it['id'] for it in self.data['identities'] if it['role'] == role]

    # ---- side conditions --------------------------------------------
    def side(self, sid, name, statement, why, used_by):
        self.data['side_conditions'].append(
            {'id': sid, 'name': name, 'statement': statement,
             'not_an_expansion_identity_because': why, 'used_by': used_by})

    def dependency(self, conclusion, load_bearing, auxiliary, chain):
        self.data['dependency'] = {
            'emptiness_conclusion': conclusion,
            'load_bearing_identities': load_bearing,
            'auxiliary_identities': auxiliary,
            'load_bearing_chain': chain,
        }

    def lean(self, lines):
        self.data['lean_sketch'] = lines

    def conventions(self, d):
        self.data['conventions'] = d

    def dump(self, path):
        counts = {}
        for it in self.data['identities']:
            counts[it['kind']] = counts.get(it['kind'], 0) + 1
            counts[it['role']] = counts.get(it['role'], 0) + 1
        self.data['counts'] = {
            'definitions': len(self.data['definitions']),
            'identities': len(self.data['identities']),
            'by_kind_and_role': counts,
            'side_conditions': len(self.data['side_conditions']),
        }
        with open(path, 'w') as fh:
            json.dump(self.data, fh, indent=1)
            fh.write('\n')
        return self.data['counts']
