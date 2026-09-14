#!/usr/bin/env python3
"""H5 (2,3), d=6: the order-27 stratum as an exact bilinear system (T9 helper).

Mechanical construction, no new mathematics, no status claim. Builds the
single surviving stratum of r3-h5-decide-23-gpt-6-astra-pro-20260914.md (14)
as a finite polynomial system with INTEGER coefficients and exports msolve
inputs. What a run of that file proves is stated in cas-pipeline-howto.md
("What [-1] means") and in t9-h5-order27-system-20260914.md.

The system is the ORIGINAL marked source system J_(x,y)(P,Q)=kappa of
check_h5_laurent_d6.py (RawSystem: supports (1), both faces (2), every
coefficient free), written in the chart u=x*y^2, v=1/y as the (2,3) Laurent
equation H5 (6): v*J(U,V)+6*U*V_u-9*U_u*V+kappa*v^16=0 with U=v^6*F,
V=v^9*G, every coefficient [delta^m v^s] vanishing. H5 sections 2-4 prove
that this is exactly (12)-(13) with the positive-support condition and all
17 endpoint constants (rows t>=11 <=> G_+=sum A_k T_k, rows t<-7 <=>
G_-=N_9+sum C_k N_k); the T_k expansions themselves are NOT expanded here
(measured: the order-12 sixth-root unit coefficient already has 1.07e6
terms under the stratum and doubles per order; order 18 is needed).

Hypotheses imposed (see the note for the exact statements and sources):
  (H1) support (1) and both faces (2) of H5 at (2,3), d=6, p=4m->6m rescaled.
  (H2) F and the whole G polynomial in u, f_12=B^6, g_18=B^9, J=-kappa,
       kappa!=0, c*lambda!=0.
  (H3) f_11 in u^6 C[u], deg f_11=34, leading coefficient -36c.
  (H4) r3-h5-decide-23 (11) and (14): ord_(u-lambda) f_j >= 3j-6 for
       j=3..11, f_2(lambda)!=0, and f_11=u^6 (u-lambda)^27 (A u+B0) with
       A=-36c, A*lambda+B0!=0 (b-order exactly 12).
  (H5) the G-side corollary of the same note's homothety (section 3, review
       r3-h5-decide-23-astra-opus-2.md sub-result 3): ord_(u-lambda) g_j
       >= 3j-9 for j=3..18 and g_3(lambda)!=0.
  (N)  normalization lambda=c=1 by the torus action x->alpha*x, y->beta*y,
       P->P/(alpha^36 beta^60), Q->Q/(alpha^54 beta^90): lambda->lambda/
       (alpha beta^2), c->c/(alpha^2 beta^3), kappa->kappa*alpha^-89 beta^-149
       (checked symbolically by the checker). kappa stays a variable; the
       nonzero conditions are one equation t*kappa*f11_0*f2_0*g3_0-1=0.
Variables: delta=u-1 coefficients of the free parts (f{j}_{i}, g{j}_{i},
negative j written fm{|j|}_{i}); f11_0 = B0-36.

Usage:
  python3 h5_order27_system.py --out h5-order27 [--no-eliminate] [--period-pivots]
Default elimination: the linear period pivot (P_2 -> f9_3) and every row that
is linear with a rational pivot (26 top coefficients g_j, j=-8..17). The
P_3..P_6 pivots (f8_4, f7_4, f6_5, f5_5, unit coefficients h/12) are kept as
generators: substituting them is exact but not cheap (--period-pivots).
Writes h5_order27_Q.ms, _p32003.ms, _p1073741789.ms (to --ms-dir), the
.index.json sidecar, the elimination log .elim.json and .manifest.json
(sha256, sizes, counts) to --out. The build is deterministic; the checker
check_t9_h5_order27_system.py rebuilds it and compares the hashes.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
import math
from math import comb
from pathlib import Path
import sys
import time

import flint

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parent.parent
H5_PATH = RESEARCH/'check_h5_laurent_d6.py'
H5_BLOB = 'b6eab71399588b91c1b7bd162d17028bd0ce9331'
PRIMES = (32003, 1073741789)
F_ROWS = range(-6, 13)
G_ROWS = range(-9, 19)


def load_h5(path: Path = H5_PATH):
    """Pinned H5 checker (blob-checked); supplies supports, faces, RawSystem."""
    data = path.read_bytes()
    digest = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    if digest != H5_BLOB:
        raise RuntimeError(f'{path} is not blob {H5_BLOB} (got {digest})')
    spec = importlib.util.spec_from_file_location('_h5_pinned', path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def f_range(j: int):
    """(a, b, d): f_j = (1+delta)^a delta^b p(delta), deg p = d, top fixed."""
    a = max(0, -(-j//2))
    b = max(0, 3*j-6)
    return a, b, 12+2*j-a-b


def g_range(j: int):
    a = max(0, -(-j//2))
    b = max(0, 3*j-9)
    return a, b, 18+2*j-a-b


def vname(prefix: str, j: int, i: int) -> str:
    return f'{prefix}{"m" if j < 0 else ""}{abs(j)}_{i}'


def top_coefficients(h5, h: int, prefix: str):
    """Polar-face top coefficient of each chart row j, at lambda=c=1."""
    model = h5.source_model(h, prefix)
    out = {}
    for j in range(-3*h, 6*h+1):
        a = 6*h+2*j
        expr = model[(a, 2*a-j)]
        if expr.is_Symbol:
            raise RuntimeError(f'top of row {j} (h={h}) is not prescribed')
        value = expr.subs({h5.c: 1, h5.lam: 1})
        out[j] = Q(int(value.p), int(value.q))
    return out


def unknown_names():
    fnames = [vname('f', j, i) for j in range(11, -6, -1)
              for i in range(f_range(j)[2])]
    gnames = [vname('g', j, i) for j in range(17, -9, -1)
              for i in range(g_range(j)[2])]
    return fnames, gnames


# --------------------------------------------------------------------------
# Sparse polynomials over Q in the unknowns: {key: Fraction}, key = tuple of
# (variable index, exponent) pairs sorted by index; () is the constant term.
# Only addition, scaling, multiplication and substitution are used; no
# division by anything but nonzero rational constants.
# --------------------------------------------------------------------------


def fq(x) -> flint.fmpq:
    x = Q(x)
    return flint.fmpq(x.numerator, x.denominator)


def rbinom(q: Q, d: int) -> Q:
    out = Q(1)
    for i in range(d):
        out *= (q-i)/(i+1)
    return out


def key_mul(a, b):
    out = dict(a)
    for i, e in b:
        out[i] = out.get(i, 0)+e
    return tuple(sorted(out.items()))


def padd(p, q, scale=Q(1)):
    out = dict(p)
    for k, c in q.items():
        c = out.get(k, Q(0))+scale*c
        if c:
            out[k] = c
        else:
            out.pop(k, None)
    return out


def pmul(p, q):
    out = {}
    for ka, ca in p.items():
        for kb, cb in q.items():
            k = key_mul(ka, kb)
            c = out.get(k, Q(0))+ca*cb
            if c:
                out[k] = c
            else:
                out.pop(k, None)
    return out


def ppow(p, n):
    out = {(): Q(1)}
    for _ in range(n):
        out = pmul(out, p)
    return out


def pdeg(p):
    return max((sum(e for _, e in k) for k in p), default=-1)


def peval(p, point):
    total = Q(0)
    for k, c in p.items():
        term = c
        for i, e in k:
            term *= point[i]**e
        total += term
    return total


def substitute(p, var, expr):
    """p with variable index var replaced by the polynomial expr."""
    keep, parts = {}, defaultdict(dict)
    for k, c in p.items():
        e = dict(k).get(var, 0)
        if e:
            parts[e][tuple((i, x) for i, x in k if i != var)] = c
        else:
            keep[k] = c
    for e, rest in parts.items():
        keep = padd(keep, pmul(rest, ppow(expr, e)))
    return keep


def flint_to_sparse(poly, local_to_global, drop=()):
    """Convert a flint poly to {(delta_exp, key): Fraction} by delta power."""
    out = defaultdict(dict)
    for mon, coeff in poly.to_dict().items():
        key = tuple((local_to_global[i], int(e)) for i, e in enumerate(mon)
                    if e and i not in drop)
        m = int(mon[0])
        out[m][key] = Q(int(coeff.p), int(coeff.q))
    return out


class Stratum:
    """The order-27 stratum system in the unknowns f*, g*, kappa, t."""

    def __init__(self, h5, quiet=False):
        self.h5 = h5
        self.quiet = quiet
        self.fnames, self.gnames = unknown_names()
        self.names = self.fnames+self.gnames+['kappa', 't']
        self.index = {n: i for i, n in enumerate(self.names)}
        self.ftop = top_coefficients(h5, 2, 'f')
        self.gtop = top_coefficients(h5, 3, 'g')
        self.fvars = {j: [vname('f', j, i) for i in range(f_range(j)[2])]
                      if -6 < j < 12 else [] for j in F_ROWS}
        self.gvars = {j: [vname('g', j, i) for i in range(g_range(j)[2])]
                      if -9 < j < 18 else [] for j in G_ROWS}

    def log(self, *args):
        if not self.quiet:
            print(*args, file=sys.stderr, flush=True)

    def local_ring(self, names):
        ctx = flint.fmpq_mpoly_ctx.get(('delta',)+tuple(names), 'degrevlex')
        gens = dict(zip(('delta',)+tuple(names), ctx.gens()))
        return ctx, gens

    def row_poly(self, prefix, j, gens):
        """f_j or g_j as a flint polynomial in delta and its own unknowns."""
        d = gens['delta']
        one = d**0
        B = (1+d)*d**5
        if prefix == 'f':
            if j == 12:
                return B**6
            if j == -6:
                return one*fq(self.ftop[-6])
            a, b, deg = f_range(j)
            top = self.ftop[j]
        else:
            if j == 18:
                return B**9
            if j == -9:
                return one*fq(self.gtop[-9])
            a, b, deg = g_range(j)
            top = self.gtop[j]
        p = one*fq(top)*d**deg
        for i in range(deg):
            p += gens[vname(prefix, j, i)]*d**i
        return (1+d)**a*d**b*p

    def jacobian_equations(self):
        """[delta^m v^(t+16)] of v*J(U,V)+6*U*V_u-9*U_u*V+kappa*v^16, i.e.
        sum_(i+j=t+1) (j f_i' g_j - i f_i g_j') + kappa*[t=0], H5 (5)-(6)."""
        rows = defaultdict(dict)
        for i in F_ROWS:
            for j in G_ROWS:
                t = i+j-1
                names = self.fvars[i]+self.gvars[j]
                ctx, gens = self.local_ring(names)
                fi = self.row_poly('f', i, gens)
                gj = self.row_poly('g', j, gens)
                term = j*fi.derivative('delta')*gj-i*fi*gj.derivative('delta')
                if term.is_zero():
                    continue
                local_to_global = [None]+[self.index[n] for n in names]
                for m, part in flint_to_sparse(term, local_to_global, drop=(0,)).items():
                    rows[(t, m)] = padd(rows[(t, m)], part)
        rows[(0, 0)] = padd(rows[(0, 0)], {((self.index['kappa'], 1),): Q(1)})
        return [(f'row_t{t}_d{m}', p) for (t, m), p in sorted(rows.items()) if p]

    def u_coefficients(self, prefix, j):
        """{m: [u^m] f_j} as sparse polynomials, from the delta expansion."""
        names = self.fvars[j] if prefix == 'f' else self.gvars[j]
        ctx, gens = self.local_ring(names)
        poly = self.row_poly(prefix, j, gens)
        local_to_global = [None]+[self.index[n] for n in names]
        by_delta = flint_to_sparse(poly, local_to_global, drop=(0,))
        top = max(by_delta, default=-1)
        out = {}
        for m in range(top+1):
            acc = {}
            for n, part in by_delta.items():
                if n >= m:
                    acc = padd(acc, part, Q(comb(n, m)*(-1)**(n-m)))
            out[m] = acc
        return out

    @staticmethod
    def polar_face_series():
        """[z^r] (1-6z+9z^2-4z^3)^6 = top coefficient of f_(12-r)."""
        face = [Q(1), Q(-6), Q(9), Q(-4)]
        out = [Q(1)]+[Q(0)]*18
        for _ in range(6):
            new = [Q(0)]*19
            for i, a in enumerate(out):
                for k, fk in enumerate(face):
                    if i+k <= 18:
                        new[i+k] += a*fk
            out = new
        return out

    def periods(self):
        """U3 section 5 source periods P_h, h=2..6, by formula (12) exactly as
        check_u3_h5_residual_23.source_periods builds them (partitions of the
        z-degree, binomial in the epsilon-degree), at lambda=c=1.
        Returns (tag, polynomial, pivot variable name)."""
        ucoef = {j: self.u_coefficients('f', j) for j in range(5, 12)}
        face6 = self.polar_face_series()

        def b(r, d):
            return ucoef[12-r].get(36-2*r-d, {})
        for r in range(1, 8):
            if b(r, 0) != {(): face6[r]}:
                raise RuntimeError(f'polar face mismatch at r={r}')
        out = []
        for h in range(2, 7):
            limit = h-1
            rows = {r: [{(): face6[r]}]+[b(r, d) for d in range(1, limit+1)]
                    for r in range(1, h+2)}
            total = {}
            for part in partitions(h+1, h+1):
                n = len(part)
                choose = rbinom(Q(h, 12), n)*math.factorial(n)
                choose /= math.prod(math.factorial(e) for e in Counter(part).values())
                product = [{(): Q(1)}]+[{}]*limit
                for r in part:
                    product = conv(product, rows[r], limit)
                exponent = Q(5*h, 2)-30*n
                for d in range(limit+1):
                    total = padd(total, product[limit-d],
                                 choose*rbinom(exponent, d)*(-1)**d)
            pivot = vname('f', 11-h, f_range(11-h)[2]-h+1)
            out.append((f'period_{h}', total, pivot))
        return out

    def nonzero_equation(self):
        key = tuple(sorted((self.index[n], 1)
                           for n in ('t', 'kappa', 'f11_0', 'f2_0', 'g3_0')))
        return ('nonzero', {key: Q(1), (): Q(-1)})

    def generators(self):
        gens = self.jacobian_equations()
        gens += [(tag, p) for tag, p, _ in self.periods()]
        gens.append(self.nonzero_equation())
        return gens


def partitions(total, largest):
    if total == 0:
        return ((),)
    return tuple((i,)+p for i in range(min(total, largest), 0, -1)
                 for p in partitions(total-i, i))


def conv(a, b, limit):
    out = [{} for _ in range(limit+1)]
    for i in range(min(len(a), limit+1)):
        for j in range(min(len(b), limit-i+1)):
            out[i+j] = padd(out[i+j], pmul(a[i], b[j]))
    return out


# --------------------------------------------------------------------------
# Exact elimination: a generator that is linear in a variable x with a
# NONZERO RATIONAL coefficient and no other occurrence of x (period pivots,
# rows of total degree <= 1) is solved for x and x is substituted everywhere.
# This is an isomorphism of the solution sets (x - e is a generator); no
# division by a polynomial ever happens.
# --------------------------------------------------------------------------


def linear_in(p, var):
    """Coefficient of var if p = c*var + (terms without var), else None."""
    coeff = None
    for k, c in p.items():
        d = dict(k)
        if var in d:
            if d[var] != 1 or len(d) != 1:
                return None
            coeff = c
    return coeff


def variables_of(p):
    out = set()
    for k in p:
        out.update(i for i, _ in k)
    return out


class Elimination:
    def __init__(self, names, gens, log=print):
        self.names = names
        self.gens = dict(gens)          # tag -> polynomial
        self.occ = defaultdict(set)     # variable index -> tags containing it
        for tag, p in self.gens.items():
            for i in variables_of(p):
                self.occ[i].add(tag)
        self.record = []                # (var name, source tag)
        self.expr = {}                  # var index -> closed-form expression
        self.expr_occ = defaultdict(set)
        self.log = log
        self.inconsistent = None

    def set_gen(self, tag, p):
        old = self.gens.get(tag)
        if old is not None:
            for i in variables_of(old):
                self.occ[i].discard(tag)
        self.gens[tag] = p
        for i in variables_of(p):
            self.occ[i].add(tag)

    def substitute_all(self, var, expr, source):
        for tag in sorted(self.occ.get(var, ())):
            self.set_gen(tag, substitute(self.gens[tag], var, expr))
        for v2 in sorted(self.expr_occ.get(var, ())):
            e2 = substitute(self.expr[v2], var, expr)
            for i in variables_of(self.expr[v2]):
                self.expr_occ[i].discard(v2)
            self.expr[v2] = e2
            for i in variables_of(e2):
                self.expr_occ[i].add(v2)
        self.expr[var] = expr
        for i in variables_of(expr):
            self.expr_occ[i].add(var)
        self.record.append((self.names[var], source))
        assert not self.occ.get(var) and not self.expr_occ.get(var)

    def solve(self, tag, var):
        p = self.gens[tag]
        c = linear_in(p, var)
        if c is None or c == 0:
            raise RuntimeError(f'{tag} is not linear in {self.names[var]}')
        self.set_gen(tag, {})
        del self.gens[tag]
        expr = {k: -x/c for k, x in p.items() if var not in dict(k)}
        self.substitute_all(var, expr, tag)

    def clean(self):
        for tag in list(self.gens):
            p = self.gens[tag]
            if not p:
                del self.gens[tag]
            elif len(p) == 1 and () in p:
                self.inconsistent = tag

    def linear_pass(self):
        """Repeat: take the shortest linear generator, pivot on the variable
        of it that occurs in the fewest generators (ties: highest index)."""
        rounds = 0
        while True:
            self.clean()
            if self.inconsistent:
                return rounds
            linear = [tag for tag, p in self.gens.items() if pdeg(p) == 1]
            if not linear:
                return rounds
            tag = min(linear, key=lambda s: (len(self.gens[s]), s))
            candidates = [dict(k).popitem()[0] for k in self.gens[tag] if k]
            var = min(candidates, key=lambda i: (len(self.occ[i]), -i))
            self.solve(tag, var)
            rounds += 1

    def remaining_variables(self):
        return sorted(i for i, tags in self.occ.items() if tags)


# --------------------------------------------------------------------------
# msolve export (integer coefficients, primitive), sidecar and manifest
# --------------------------------------------------------------------------


def integer_terms(p, order):
    """(sorted list of (sparse slot key, int), multiplier): the polynomial
    times the multiplier has integer coefficients with content 1. Keys are
    tuples of (slot, exponent) in the export variable order."""
    lcm = 1
    for c in p.values():
        lcm = math.lcm(lcm, c.denominator)
    ints = [(k, int(c*lcm)) for k, c in p.items()]
    content = 0
    for _, c in ints:
        content = math.gcd(content, abs(c))
    if content > 1:
        ints = [(k, c//content) for k, c in ints]
    slot = {i: n for n, i in enumerate(order)}
    sparse = [(tuple((slot[i], e) for i, e in k), c) for k, c in ints]
    sparse.sort(key=lambda t: (-sum(e for _, e in t[0]), t[0]))
    return sparse, Q(lcm, content if content > 1 else 1)


def poly_string(terms, names):
    out = []
    for key, coeff in terms:
        factors = [f'{names[n]}^{e}' if e > 1 else names[n] for n, e in key]
        if not factors:
            s = str(coeff)
        elif coeff == 1:
            s = '*'.join(factors)
        elif coeff == -1:
            s = '-'+'*'.join(factors)
        else:
            s = str(coeff)+'*'+'*'.join(factors)
        out.append(s if (not out or s.startswith('-')) else '+'+s)
    return ''.join(out)


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reduce_mod(dense, p):
    """Coefficients in the symmetric range of Z/p; zero terms dropped (msolve
    rejects a term whose coefficient is 0 mod p)."""
    out = []
    for mon, c in dense:
        r = c % p
        if r > p//2:
            r -= p
        if r:
            out.append((mon, r))
    return out


def export(names, gens, order, outdir: Path, stem: str, msdir: Path = None):
    outdir.mkdir(parents=True, exist_ok=True)
    msdir = msdir or outdir
    msdir.mkdir(parents=True, exist_ok=True)
    varnames = [names[i] for i in order]
    integer = []
    index = []
    for tag, p in gens:
        dense, mult = integer_terms(p, order)
        integer.append((tag, dense))
        index.append({'tag': tag, 'multiplier': str(mult), 'terms': len(dense),
                      'degree': pdeg(p)})
    files = {}
    for char, suffix in ((0, 'Q'),)+tuple((p, f'p{p}') for p in PRIMES):
        lines, dropped = [], []
        for tag, dense in integer:
            terms = dense if char == 0 else reduce_mod(dense, char)
            if terms:
                lines.append(poly_string(terms, varnames))
            else:
                dropped.append(tag)
        path = msdir/f'{stem}_{suffix}.ms'
        path.write_text(','.join(varnames)+f'\n{char}\n'+',\n'.join(lines)+'\n')
        files[path.name] = {'sha256': sha256_of(path), 'bytes': path.stat().st_size,
                            'characteristic': char, 'generators': len(lines),
                            'dropped_mod_p': dropped}
    (outdir/f'{stem}.index.json').write_text(json.dumps(index, indent=0)+'\n')
    return files, index

def write_singular(names, gens, order, path: Path):
    """Char-0 liftstd cofactor script, the d6_c*_cluster.sing pattern of the
    T9 job ledger: ring over Q (dp), ideal, liftstd(I,T), result file with
    DEG0, LEADCOEF, NGEN and the first cofactor column. Only submitted when a
    modular run has returned the unit ideal (job-ledger-20260914.md)."""
    varnames = [names[i] for i in order]
    lines = [f'ring R = 0,({",".join(varnames)}),dp;', 'option(redSB);', 'ideal I;']
    for k, (tag, p) in enumerate(gens, 1):
        dense, _ = integer_terms(p, order)
        lines.append(f'I[{k}] = {poly_string(dense, varnames)};')
    lines += ['matrix T;', 'ideal J = liftstd(I, T);',
              'string outn = "singular_result.txt";', 'link L = ":w " + outn;',
              'write(L, "DEG0 " + string(deg(J[1])) + newline);',
              'write(L, "LEADCOEF " + string(leadcoef(J[1])) + newline);',
              'int nn = nrows(T);', 'write(L, "NGEN " + string(nn) + newline);',
              'for (int k=1; k<=nn; k=k+1) { write(L, string(T[k,1]) + ";"); }',
              'quit;']
    path.write_text('\n'.join(lines)+'\n')
    return sha256_of(path), path.stat().st_size


def build(h5=None, eliminate=True, period_pivots=False, quiet=True):
    """Deterministic build. Returns a dict with the stratum, the unreduced
    generators, the Elimination object and the final ordered generators."""
    h5 = h5 or load_h5()
    S = Stratum(h5, quiet=quiet)
    rows = S.jacobian_equations()
    periods = S.periods()
    nonzero = S.nonzero_equation()
    unreduced = rows+[(tag, p) for tag, p, _ in periods]+[nonzero]
    elim = Elimination(S.names, unreduced, log=S.log)
    rounds = 0
    if eliminate:
        if period_pivots:
            for tag, _, pivot in periods:
                elim.solve(tag, S.index[pivot])
        rounds = elim.linear_pass()
    final = sorted(elim.gens.items(), key=lambda kv: (row_key(kv[0]), kv[0]))
    order = elim.remaining_variables()
    return {'stratum': S, 'unreduced': unreduced, 'elim': elim, 'final': final,
            'order': order, 'rounds': rounds}


def row_key(tag):
    if tag.startswith('row_'):
        t, m = tag[4:].split('_')
        return (0, int(t[1:]), int(m[1:]))
    return (1, tag, 0)


def summary(result):
    S, final, order = result['stratum'], result['final'], result['order']
    degrees = Counter(pdeg(p) for _, p in final)
    return {
        'variables_before': len(S.names),
        'generators_before': len(result['unreduced']),
        'terms_before': sum(len(p) for _, p in result['unreduced']),
        'eliminated': [{'variable': v, 'source': s} for v, s in result['elim'].record],
        'variables_after': len(order),
        'generators_after': len(final),
        'terms_after': sum(len(p) for _, p in final),
        'degrees_after': {str(k): v for k, v in sorted(degrees.items())},
        'inconsistent_generator': result['elim'].inconsistent,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('--out', type=Path, default=HERE/'h5-order27')
    parser.add_argument('--stem', default='h5_order27')
    parser.add_argument('--ms-dir', type=Path, default=None,
                        help='where the .ms files go (default: --out); the '
                             'files are 5.1-5.6 MB and are kept outside the repo')
    parser.add_argument('--no-eliminate', action='store_true')
    parser.add_argument('--period-pivots', action='store_true',
                        help='also substitute the P_3..P_6 pivots (measured: 464 '
                             'generators of degree 6, 2.75x the terms; off by default)')
    parser.add_argument('--quiet', action='store_true')
    parser.add_argument('--singular', action='store_true',
                        help='also write the char-0 liftstd script (to --ms-dir)')
    args = parser.parse_args()
    started = time.monotonic()
    result = build(eliminate=not args.no_eliminate,
                   period_pivots=args.period_pivots, quiet=args.quiet)
    S = result['stratum']
    info = summary(result)
    if info['inconsistent_generator']:
        print(f"UNIT IDEAL by exact linear elimination: {info['inconsistent_generator']}")
    files, index = export(S.names, result['final'], result['order'], args.out,
                          args.stem, args.ms_dir)
    elim_out = {'order': [S.names[i] for i in result['order']],
                'eliminated': [{'variable': S.names[v], 'source': next(
                    s for n, s in result['elim'].record if n == S.names[v]),
                    'expression': {' '.join(f'{S.names[i]}^{e}' for i, e in k) or '1':
                                   str(c) for k, c in e.items()}}
                    for v, e in result['elim'].expr.items()]}
    (args.out/f'{args.stem}.elim.json').write_text(json.dumps(elim_out, indent=0)+'\n')
    if args.singular:
        sing = (args.ms_dir or args.out)/f'{args.stem}_Q.sing'
        digest, size = write_singular(S.names, result['final'], result['order'], sing)
        files[sing.name] = {'sha256': digest, 'bytes': size, 'characteristic': 0,
                            'generators': len(result['final']), 'kind': 'singular liftstd'}
    manifest = {'files': files, 'summary': info, 'h5_blob': H5_BLOB,
                'build_seconds': round(time.monotonic()-started, 1)}
    (args.out/f'{args.stem}.manifest.json').write_text(json.dumps(manifest, indent=1)+'\n')
    print(json.dumps({k: v for k, v in info.items() if k != 'eliminated'}, indent=1))
    print('eliminated:', ' '.join(e['variable'] for e in info['eliminated']))
    for name, meta in files.items():
        print(f"{name}: {meta['bytes']} bytes sha256 {meta['sha256']}")
    print(f'build {manifest["build_seconds"]} s')


if __name__ == '__main__':
    main()
