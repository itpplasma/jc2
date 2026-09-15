#!/usr/bin/env python3
"""The marked H5/U1 corner at (m,n)=(2,7) and (3,7) as exact bilinear
systems: the first two non-(2,3) marked corners of the atlas (T9 helper).

Mechanical construction, no new mathematics, no status claim. The corner is
the one U1 section 6 ("H5 dictionary") and H5 section 1 define for every
coprime n>m>=2: H6 labels A0=(18,30), (rho,h)=(2,1), A0'=(r0,s0)=(3,0),
L=15 (one face root lambda, e_1=15), d=gcd(18,30)=6, p=6m, q=6n; the source
support E_h={2a-b<=6h, 2b-3a<=6h} for h=m,n (H5 (1)); the starting face
[x^3(xy^2-lambda)^15]^h and the opposite (polar) face
[y(x^2y^3-c)^2(x^2y^3-4c)]^(3h) (H5 (2), the corrected d=6 right face of
ggv-corner-tables-beyond-table-two.md); the whole G polynomial; every
Laurent row of J_(u,v)(F,G)=-kappa in the chart u=x*y^2, v=1/y (H5 (5)-(6),
U1 (1) with the transition of U1 section 6), i.e. the opposite endpoint,
the negative block and all residual rows in their unreduced form; kappa != 0,
c*lambda != 0 (normalized to lambda=c=1 by the torus action of
t9-h5-order27-system-20260914.md (N), checked by the checker at (2,7) and
(3,7)). The opposite endpoint type is fixed by the polar face: A_-=e0^(3m)
with e0=-4c^3, a CONSTANT bottom coefficient (U1's K1-type datum), D=D_-=3m.
Nothing else is prescribed; every other coefficient is a variable.

Two variants per (m,n):
  corner: exactly the marked corner above (F free on its whole support).
  edge:   the corner plus Corollary 9 / Theorem N2 of the H10 notes on main
          (the single Newton edge (6m,15m)->(m,0) at u=lambda, uniform in
          coprime (m,n), merged after Opus review): ord_(u-lambda) f_j >=
          3j-3m, ord_(u-lambda) g_j >= 3j-3n, f_m(lambda)*g_n(lambda) != 0.
          At (2,3) this is the (H4)-(H5) stratum of h5_order27_system.py.
Optional, NOT a deliverable (motivation unverified, see the note): --face A|B
restricts the edge's common angular polynomial to z(z-beta)^5 or
z(z-beta)^4(z-gamma) through the coefficients h_1..h_5 of H and the
edge-leading coefficients [delta^(3j-3h)] f_j=[z^j]H^h; --periods adds the
3m-1 negative-source periods of Theorem 10 (26) (U3's five at m=2).

Everything the (2,3) builder h5_order27_system.py does is done with the
same code (imported) generalized to (m,n): the delta=u-1 basis with the
prescribed top coefficient of every row factored out, the exact linear
elimination (a generator linear in x with a nonzero rational pivot is
solved for x and substituted; an isomorphism of solution sets), and the
msolve export (char 0, p=32003, p=1073741789). The rows, the substitution
and the export run in fork workers; the result is independent of the
worker count and byte-identical to the sequential (2,3) code path.

Usage:
  python3 h10_exceptional_systems.py [--system 27_corner ...] --out DIR
      [--ms-dir DIR] [--no-eliminate] [--periods] [--face A|B] [--singular]
      [--workers N]
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as Q
import json
import math
from pathlib import Path
import sys
import time

import flint

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import h5_order27_system as base  # noqa: E402  (pinned H5 loader, sparse algebra, export)

load_h5 = base.load_h5
H5_BLOB = base.H5_BLOB
PRIMES = base.PRIMES
fq, rbinom, padd, pmul, pdeg = base.fq, base.rbinom, base.padd, base.pmul, base.pdeg
vname, partitions, conv = base.vname, base.partitions, base.conv
write_singular = base.write_singular

_PAIRS = {}


def flint_to_sparse(poly, local_to_global, drop=()):
    """base.flint_to_sparse with a memory-light term representation: integer
    coefficients are Python ints (a Fraction otherwise) and the (variable,
    exponent) pairs of the keys are interned; the values are unchanged, so
    every downstream computation and export is identical."""
    out = defaultdict(dict)
    for mon, coeff in poly.to_dict().items():
        key = tuple(_PAIRS.setdefault((local_to_global[i], int(e)), (local_to_global[i], int(e)))
                    for i, e in enumerate(mon) if e and i not in drop)
        m = int(mon[0])
        num, den = int(coeff.p), int(coeff.q)
        out[m][key] = num if den == 1 else Q(num, den)
    return out


SYSTEMS = {
    '25_corner': {'m': 2, 'n': 5, 'variant': 'corner'},
    '25_edge': {'m': 2, 'n': 5, 'variant': 'edge'},
    '27_corner': {'m': 2, 'n': 7, 'variant': 'corner'},
    '27_edge': {'m': 2, 'n': 7, 'variant': 'edge'},
    '37_corner': {'m': 3, 'n': 7, 'variant': 'corner'},
    '37_edge': {'m': 3, 'n': 7, 'variant': 'edge'},
}
DELIVERABLES = ('25_corner', '27_corner', '37_corner')


def face_polynomial(face: str):
    """H/z as (name list, sparse polynomial in the face roots) coefficients:
    returns the list [q_0, ..., q_4] with H = z*(z^5 + q_4 z^4 + ... + q_0),
    each q_i a dict {(('beta',e),('gamma',e')): Fraction}."""
    ctx = flint.fmpq_mpoly_ctx.get(('z', 'beta', 'gamma'), 'lex')
    z, beta, gamma = ctx.gens()
    if face == 'A':
        Hz = (z-beta)**5
    elif face == 'B':
        Hz = (z-beta)**4*(z-gamma)
    else:
        raise ValueError(face)
    coeffs = [dict() for _ in range(6)]
    for mon, coeff in Hz.to_dict().items():
        key = tuple((name, int(e)) for name, e in zip(('beta', 'gamma'), mon[1:]) if e)
        coeffs[int(mon[0])][key] = Q(int(coeff.p), int(coeff.q))
    assert coeffs[5] == {(): Q(1)}
    return coeffs[:5]


def face_variables(face: str):
    return ['beta'] if face == 'A' else ['beta', 'gamma']


def f_range(j: int, h: int, edge: bool):
    """(a, b, d): f_j = (1+delta)^a delta^b p(delta), deg p = d, top fixed.
    a = max(0, ceil(j/2)) is the support (H5 (4)), 6h+2j its u-degree;
    b = max(0, 3j-3h) is the Newton-edge valuation bound (edge variant)."""
    a = max(0, -(-j//2))
    b = max(0, 3*j-3*h) if edge else 0
    return a, b, 6*h+2*j-a-b


def row_names(prefix: str, h: int, edge: bool):
    return [vname(prefix, j, i) for j in range(6*h-1, -3*h, -1)
            for i in range(f_range(j, h, edge)[2])]


def polar_face_series(h: int):
    """[z^r] (1-6z+9z^2-4z^3)^(3h) = top coefficient of f_(6h-r) (c=1)."""
    face = [Q(1), Q(-6), Q(9), Q(-4)]
    top = 9*h
    out = [Q(1)]+[Q(0)]*top
    for _ in range(3*h):
        new = [Q(0)]*(top+1)
        for i, a in enumerate(out):
            for k, fk in enumerate(face):
                if i+k <= top:
                    new[i+k] += a*fk
        out = new
    return out


class ExceptionalSystem:
    """The marked corner system at (m,n) in the unknowns f*, g*, kappa, t
    (edge variant: with the Newton-edge bounds; optional face restriction:
    plus h_1..h_5 and beta[, gamma])."""

    def __init__(self, h5, m: int, n: int, variant: str = 'corner',
                 face: str = None, quiet=True):
        if not (2 <= m < n and math.gcd(m, n) == 1):
            raise ValueError('need coprime 2 <= m < n')
        if variant not in ('corner', 'edge'):
            raise ValueError(variant)
        if face is not None and variant != 'edge':
            raise ValueError('the angular face restriction needs the edge variant')
        self.h5, self.m, self.n, self.quiet = h5, m, n, quiet
        self.variant, self.edge, self.face = variant, variant == 'edge', face
        self.fnames = row_names('f', m, self.edge)
        self.gnames = row_names('g', n, self.edge)
        self.hnames = [f'h{i}' for i in range(1, 6)] if face else []
        self.rootnames = face_variables(face) if face else []
        self.names = self.fnames+self.gnames+self.hnames+self.rootnames+['kappa', 't']
        self.index = {name: i for i, name in enumerate(self.names)}
        self.ftop = base.top_coefficients(h5, m, 'f')
        self.gtop = base.top_coefficients(h5, n, 'g')
        self.F_ROWS = range(-3*m, 6*m+1)
        self.G_ROWS = range(-3*n, 6*n+1)
        self.fvars = {j: [vname('f', j, i) for i in range(f_range(j, m, self.edge)[2])]
                      if -3*m < j < 6*m else [] for j in self.F_ROWS}
        self.gvars = {j: [vname('g', j, i) for i in range(f_range(j, n, self.edge)[2])]
                      if -3*n < j < 6*n else [] for j in self.G_ROWS}

    def log(self, *args):
        if not self.quiet:
            print(*args, file=sys.stderr, flush=True)

    def local_ring(self, names):
        ctx = flint.fmpq_mpoly_ctx.get(('delta',)+tuple(names), 'degrevlex')
        gens = dict(zip(('delta',)+tuple(names), ctx.gens()))
        return ctx, gens

    def row_poly(self, prefix, j, gens):
        """f_j or g_j as a flint polynomial in delta and its own unknowns
        (lambda=c=1: B=(1+delta)delta^5, f_(6m)=B^(3m), f_(-3m)=(-4)^(3m))."""
        d = gens['delta']
        one = d**0
        B = (1+d)*d**5
        h, top = (self.m, self.ftop) if prefix == 'f' else (self.n, self.gtop)
        if j == 6*h:
            return B**(3*h)
        if j == -3*h:
            return one*fq(top[j])
        a, b, deg = f_range(j, h, self.edge)
        p = one*fq(top[j])*d**deg
        for i in range(deg):
            p += gens[vname(prefix, j, i)]*d**i
        return (1+d)**a*d**b*p

    def row_pairs(self, i: int):
        """All contributions of F row i: {(t, k): sparse polynomial} for the
        pairs (i, j), j over the G rows, t=i+j-1, k the delta-order."""
        rows = defaultdict(dict)
        for j in self.G_ROWS:
            t = i+j-1
            names = self.fvars[i]+self.gvars[j]
            ctx, gens = self.local_ring(names)
            fi = self.row_poly('f', i, gens)
            gj = self.row_poly('g', j, gens)
            term = j*fi.derivative('delta')*gj-i*fi*gj.derivative('delta')
            if term.is_zero():
                continue
            local_to_global = [None]+[self.index[x] for x in names]
            for k, part in flint_to_sparse(term, local_to_global, drop=(0,)).items():
                rows[(t, k)] = padd(rows[(t, k)], part)
        return dict(rows)

    def jacobian_equations(self, workers: int = 1):
        """[delta^k v^(t+3m+3n+1)] of v*J(U,V)+3m*U*V_u-3n*U_u*V+kappa*v^(3m+3n),
        U=v^(3m)F, V=v^(3n)G, i.e. sum_(i+j=t+1)(j f_i' g_j - i f_i g_j') +
        kappa*[t=0] (H5 (5)-(6)); every row t, every delta-order. The F rows
        are processed independently (optionally in parallel); the merge is a
        commutative sum, so the result does not depend on the worker count."""
        global _SYS
        rows = defaultdict(dict)
        _SYS = self
        for part in parallel_map(_row_pairs, list(self.F_ROWS), workers):
            for key, p in part.items():
                if key in rows:
                    rows[key] = padd(rows[key], p)
                else:
                    rows[key] = p
            del part
        _SYS = None
        rows[(0, 0)] = padd(rows[(0, 0)], {((self.index['kappa'], 1),): Q(1)})
        return [(f'row_t{t}_d{k}', p) for (t, k), p in sorted(rows.items()) if p]

    def u_coefficients(self, prefix, j):
        """{k: [u^k] f_j} as sparse polynomials: the delta polynomial composed
        with delta=u-1 in flint (the binomial expansion in C), then split by
        the power of u."""
        names = self.fvars[j] if prefix == 'f' else self.gvars[j]
        ctx, gens = self.local_ring(names)
        poly = self.row_poly(prefix, j, gens)
        u = gens['delta']
        composed = poly.compose(u-1, *[gens[x] for x in names])
        local_to_global = [None]+[self.index[x] for x in names]
        return dict(flint_to_sparse(composed, local_to_global, drop=(0,)))

    def periods(self):
        """Theorem 10 (26) of the H10 note, for this m: the negative-source
        periods P_h=[z^(h+1) epsilon^(h-1)] U^(h/(6m)), h=2..3m, with
        U=u^(-6m) z^(6m) F, epsilon=1/u, z=1/(u^2 v), [z^0]U=(1-epsilon)^(15m),
        U(z,0)=(1-6z+9z^2-4z^3)^(3m), by the partition formula of
        check_u3_h5_residual_23.source_periods (m=2: U3 (12)) at lambda=c=1.
        [z^r epsilon^d] U = [u^(18m-2r-d)] f_(6m-r). P_1 vanishes identically.
        Returns (tag, polynomial, pivot variable name)."""
        m = self.m
        ucoef = {j: self.u_coefficients('f', j) for j in range(3*m-1, 6*m)}
        face = polar_face_series(m)

        def b(r, d):
            return ucoef[6*m-r].get(18*m-2*r-d, {})
        for r in range(1, 3*m+2):
            if b(r, 0) != {(): face[r]}:
                raise RuntimeError(f'polar face mismatch at r={r}')
        out = []
        for h in range(2, 3*m+1):
            limit = h-1
            rows = {r: [{(): face[r]}]+[b(r, d) for d in range(1, limit+1)]
                    for r in range(1, h+2)}
            total = {}
            for part in partitions(h+1, h+1):
                k = len(part)
                choose = rbinom(Q(h, 6*m), k)*math.factorial(k)
                choose /= math.prod(math.factorial(e) for e in Counter(part).values())
                product = [{(): Q(1)}]+[{}]*limit
                for r in part:
                    product = conv(product, rows[r], limit)
                exponent = Q(5*h, 2)-15*m*k
                for d in range(limit+1):
                    total = padd(total, product[limit-d],
                                 choose*rbinom(exponent, d)*(-1)**d)
            pivot = vname('f', 6*m-h-1, f_range(6*m-h-1, m, self.edge)[2]-h+1)
            out.append((f'period_{h}', total, pivot))
        return out

    def shape_equations(self):
        """h_i = [z^i] H for H = z(z-beta)^5 (A) or z(z-beta)^4(z-gamma) (B)."""
        out = []
        for i, q in enumerate(face_polynomial(self.face), start=1):
            p = {((self.index[f'h{i}'], 1),): Q(1)}
            for key, c in q.items():
                gkey = tuple(sorted((self.index[name], e) for name, e in key))
                p = padd(p, {gkey: c}, Q(-1))
            out.append((f'shape_h{i}', p))
        return out

    def power_coefficients(self, k: int):
        """{j: [z^j] H^k} as sparse polynomials in h_1..h_5."""
        ctx = flint.fmpq_mpoly_ctx.get(('z',)+tuple(self.hnames), 'degrevlex')
        gens = ctx.gens()
        z = gens[0]
        H = z**6+sum(gens[i]*z**i for i in range(1, 6))
        local_to_global = [None]+[self.index[x] for x in self.hnames]
        by_z = flint_to_sparse(H**k, local_to_global, drop=(0,))
        return by_z

    def face_equations(self):
        """Edge-leading coefficients: [delta^(3j-3h)] f_j = [z^j] H^h for
        h <= j <= 6h-1 (the variable f{j}_0, since (1+delta)^a = 1+O(delta));
        at j=6h both sides are 1 (f_(6h)=B^(3h), H monic)."""
        out = []
        for prefix, h in (('f', self.m), ('g', self.n)):
            coeffs = self.power_coefficients(h)
            for j in range(h, 6*h):
                assert f_range(j, h, True)[1] == 3*j-3*h
                p = {((self.index[vname(prefix, j, 0)], 1),): Q(1)}
                p = padd(p, coeffs.get(j, {}), Q(-1))
                out.append((f'face_{prefix}{j}', p))
            for j in range(0, h):
                assert coeffs.get(j, {}) == {}
            assert coeffs[6*h] == {(): Q(1)}
        return out

    def nonzero_equation(self):
        """t*kappa*(...)-1: kappa != 0; edge: f_m(lambda)*g_n(lambda) != 0
        (the vertex (m,0) of Corollary 9 / (25)); face A: beta != 0; face B:
        beta*gamma*(beta-gamma) != 0 (then f_m(lambda)=[z^m]H^m=h_1^m and
        g_n(lambda)=h_1^n are nonzero already)."""
        p = {tuple(sorted((self.index[x], 1) for x in ('t', 'kappa'))): Q(1)}
        if self.face is None and self.edge:
            for x in (vname('f', self.m, 0), vname('g', self.n, 0)):
                p = pmul(p, {((self.index[x], 1),): Q(1)})
        if self.face is not None:
            b = {((self.index['beta'], 1),): Q(1)}
            p = pmul(p, b)
            if self.face == 'B':
                g = {((self.index['gamma'], 1),): Q(1)}
                p = pmul(pmul(p, g), padd(b, g, Q(-1)))
        return ('nonzero', padd(p, {(): Q(-1)}))

    def generators(self, periods=False, workers: int = 1):
        gens = self.jacobian_equations(workers)
        if self.face is not None:
            gens += self.shape_equations()
            gens += self.face_equations()
        if periods:
            gens += [(tag, p) for tag, p, _ in self.periods()]
        gens.append(self.nonzero_equation())
        return gens


def parallel_map(func, items, workers: int = 1):
    """Lazy map with an optional fork-based process pool: yields the results
    in item order as they arrive, so that the caller can consume and free
    each one (bounded memory; the results never accumulate in a list)."""
    if workers <= 1 or len(items) <= 1:
        for x in items:
            yield func(x)
        return
    import multiprocessing as mp
    with mp.get_context('fork').Pool(min(workers, len(items))) as pool:
        for result in pool.imap(func, items, chunksize=1):
            yield result


def substitute_many(p, exprs):
    """p with every variable in exprs (index -> closed form in variables not
    in exprs) replaced; one pass, exact rational arithmetic."""
    out = {}
    for k, c in p.items():
        hit = [(i, e) for i, e in k if i in exprs]
        if not hit:
            out[k] = out.get(k, Q(0))+c
            continue
        term = {tuple((i, e) for i, e in k if i not in exprs): c}
        for i, e in hit:
            for _ in range(e):
                term = pmul(term, exprs[i])
        for kk, cc in term.items():
            out[kk] = out.get(kk, Q(0))+cc
    return {k: c for k, c in out.items() if c}


class BatchElimination:
    """The exact linear elimination of h5_order27_system.Elimination (a
    generator linear in x with a nonzero rational pivot and x - e among the
    generators: solve for x, substitute everywhere; an isomorphism of the
    solution sets, no division by a polynomial), organized so that the
    pivots are chosen on the linear generators alone and every closed form
    is substituted into the nonlinear generators in ONE pass (parallel over
    chunks). Repeated until no generator of degree <= 1 is left. Pivot rule:
    shortest linear generator first; in it, the variable occurring in the
    fewest generators of the current system (ties: highest index)."""

    def __init__(self, names, gens, workers: int = 1):
        self.names = names
        self.gens = dict(gens)
        self.workers = workers
        self.record = []          # (variable name, source tag)
        self.expr = {}            # variable index -> closed form (fully reduced)
        self.inconsistent = None
        self.dropped = []         # tags that vanished identically

    def occurrences(self):
        occ = Counter()
        for p in self.gens.values():
            occ.update(base.variables_of(p))
        return occ

    def linear_round(self):
        """Solve the linear generators among themselves; returns the closed
        forms found in this round (in terms of surviving variables)."""
        occ = self.occurrences()
        linear = {tag: p for tag, p in self.gens.items() if pdeg(p) <= 1}
        found = {}
        while True:
            for tag in list(linear):
                p = linear[tag]
                if not p:
                    del linear[tag], self.gens[tag]
                    self.dropped.append(tag)
                elif len(p) == 1 and () in p:
                    self.inconsistent = tag
                    return found
            if not linear:
                return found
            tag = min(linear, key=lambda s: (len(linear[s]), s))
            p = linear.pop(tag)
            del self.gens[tag]
            candidates = [dict(k).popitem()[0] for k in p if k]
            var = min(candidates, key=lambda i: (occ[i], -i))
            c = base.linear_in(p, var)
            assert c is not None and c != 0
            expr = {k: -Q(x)/c for k, x in p.items() if var not in dict(k)}
            for v2 in list(found):
                found[v2] = substitute_many(found[v2], {var: expr})
            found[var] = expr
            for tag2 in list(linear):
                if var in base.variables_of(linear[tag2]):
                    linear[tag2] = substitute_many(linear[tag2], {var: expr})
                    self.gens[tag2] = linear[tag2]
            self.record.append((self.names[var], tag))

    def run(self):
        rounds = 0
        while True:
            found = self.linear_round()
            if self.inconsistent:
                return rounds
            if not found:
                return rounds
            rounds += 1
            for v2 in list(self.expr):
                self.expr[v2] = substitute_many(self.expr[v2], found)
            self.expr.update(found)
            hit = [tag for tag, p in self.gens.items()
                   if base.variables_of(p) & found.keys()]
            nchunks = max(1, min(len(hit), 8*self.workers))
            chunks = [hit[i::nchunks] for i in range(nchunks)]
            chunks = [c for c in chunks if c]
            global _BATCH
            _BATCH = (self.gens, found)
            for chunk in parallel_map(_substitute_chunk, chunks, self.workers):
                for tag, p in chunk:
                    if not p:
                        del self.gens[tag]
                        self.dropped.append(tag)
                    else:
                        self.gens[tag] = p
                        if len(p) == 1 and () in p:
                            self.inconsistent = tag
            _BATCH = None
            if self.inconsistent:
                return rounds

    def remaining_variables(self):
        return sorted(self.occurrences())


_BATCH = None
_SYS = None


def _row_pairs(i):
    return _SYS.row_pairs(i)


def _substitute_chunk(tags):
    gens, found = _BATCH
    return [(tag, substitute_many(gens[tag], found)) for tag in tags]


def build(key: str, h5=None, eliminate=True, periods=False, face=None, quiet=True,
          workers=1, elim_workers=None):
    """Deterministic build of SYSTEMS[key] (independent of `workers`).
    Returns the system, the unreduced generators, the elimination object and
    the ordered reduced generators."""
    spec = SYSTEMS[key]
    h5 = h5 or load_h5()
    S = ExceptionalSystem(h5, spec['m'], spec['n'], spec['variant'], face, quiet=quiet)
    t0 = time.monotonic()
    unreduced = S.generators(periods=periods, workers=workers)
    S.log(f'[{key}] {len(unreduced)} generators, '
          f'{sum(len(p) for _, p in unreduced)} terms, {time.monotonic()-t0:.1f} s')
    if elim_workers is None:
        # forked substitution workers copy the touched generators: above ~2e7
        # terms (37_corner: 3.7e7) that exceeded 90 GB; sequential peaks at 45 GB
        elim_workers = workers if sum(len(p) for _, p in unreduced) < 2*10**7 else 1
    elim = BatchElimination(S.names, unreduced, workers=elim_workers)
    rounds = elim.run() if eliminate else 0
    S.log(f'[{key}] elimination: {rounds} rounds, {len(elim.record)} variables, '
          f'{time.monotonic()-t0:.1f} s')
    final = sorted(elim.gens.items(), key=lambda kv: (row_key(kv[0]), kv[0]))
    order = elim.remaining_variables()
    return {'system': S, 'unreduced': unreduced, 'elim': elim, 'final': final,
            'order': order, 'rounds': rounds}


_EXPORT = None


def _export_chunk(items):
    order, varnames = _EXPORT
    out = []
    for tag, p in items:
        dense, mult = base.integer_terms(p, order)
        strings = {0: base.poly_string(dense, varnames)}
        for char in PRIMES:
            terms = base.reduce_mod(dense, char)
            strings[char] = base.poly_string(terms, varnames) if terms else None
        out.append((tag, len(dense), pdeg(p), str(mult), strings))
    return out


def export_texts(names, gens, order, workers: int = 1):
    """The msolve texts (char 0 and the two primes) and the index sidecar,
    byte-identical to h5_order27_system.export, computed in parallel chunks."""
    global _EXPORT
    varnames = [names[i] for i in order]
    _EXPORT = (order, varnames)
    nchunks = max(1, min(len(gens), 8*workers))
    chunks = [gens[i::nchunks] for i in range(nchunks)]
    chunks = [c for c in chunks if c]
    rows = {}
    for part in parallel_map(_export_chunk, chunks, workers):
        for tag, nterms, deg, mult, strings in part:
            rows[tag] = (nterms, deg, mult, strings)
    _EXPORT = None
    index, texts, dropped = [], {}, {}
    for char in (0,)+PRIMES:
        lines, dropped[char] = [], []
        for tag, _ in gens:
            s = rows[tag][3][char]
            if s is None:
                dropped[char].append(tag)
            else:
                lines.append(s)
        texts[char] = ','.join(varnames)+f'\n{char}\n'+',\n'.join(lines)+'\n'
    for tag, _ in gens:
        nterms, deg, mult, _ = rows[tag]
        index.append({'tag': tag, 'multiplier': mult, 'terms': nterms, 'degree': deg})
    return texts, index, dropped


def export(names, gens, order, outdir: Path, stem: str, msdir: Path = None, workers: int = 1):
    outdir.mkdir(parents=True, exist_ok=True)
    msdir = msdir or outdir
    msdir.mkdir(parents=True, exist_ok=True)
    texts, index, dropped = export_texts(names, gens, order, workers)
    files = {}
    for char, suffix in ((0, 'Q'),)+tuple((p, f'p{p}') for p in PRIMES):
        path = msdir/f'{stem}_{suffix}.ms'
        path.write_text(texts[char])
        files[path.name] = {'sha256': base.sha256_of(path), 'bytes': path.stat().st_size,
                            'characteristic': char,
                            'generators': len(gens)-len(dropped[char]),
                            'dropped_mod_p': dropped[char]}
    (outdir/f'{stem}.index.json').write_text(json.dumps(index, indent=0)+'\n')
    return files, index


def row_key(tag):
    if tag.startswith('row_'):
        t, k = tag[4:].split('_')
        return (0, int(t[1:]), int(k[1:]))
    return (1, tag, 0)


def summary(result):
    S, final, order = result['system'], result['final'], result['order']
    degrees = Counter(pdeg(p) for _, p in final)
    present = set()
    for _, p in result['unreduced']:
        present |= base.variables_of(p)
    absent = [x for i, x in enumerate(S.names) if i not in present]
    return {
        'm': S.m, 'n': S.n, 'variant': S.variant, 'face': S.face,
        'variables_before': len(S.names),
        'generators_before': len(result['unreduced']),
        'terms_before': sum(len(p) for _, p in result['unreduced']),
        'eliminated': [{'variable': v, 'source': s} for v, s in result['elim'].record],
        'variables_after': len(order),
        'generators_after': len(final),
        'terms_after': sum(len(p) for _, p in final),
        'degrees_after': {str(k): v for k, v in sorted(degrees.items())},
        'absent_variables': absent,
        'inconsistent_generator': result['elim'].inconsistent,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('--system', action='append', choices=sorted(SYSTEMS),
                        help='which system(s) to build (default: all)')
    parser.add_argument('--out', type=Path, default=HERE/'h10-exceptional')
    parser.add_argument('--ms-dir', type=Path, default=None,
                        help='where the .ms files go (default: --out); large '
                             'files are kept outside the repository')
    parser.add_argument('--no-eliminate', action='store_true')
    parser.add_argument('--periods', action='store_true',
                        help='add the 3m-1 periods of Theorem 10 (26) (stem suffix _per)')
    parser.add_argument('--face', choices=('A', 'B'), default=None,
                        help='edge variants only: restrict the angular polynomial '
                             '(stem suffix _faceA/_faceB); not a deliverable')
    parser.add_argument('--singular', action='store_true',
                        help='also write the char-0 liftstd script (to --ms-dir)')
    parser.add_argument('--quiet', action='store_true')
    parser.add_argument('--workers', type=int, default=8,
                        help='fork workers for rows, substitution and export '
                             '(the result is independent of this number)')
    parser.add_argument('--elim-workers', type=int, default=None,
                        help='fork workers for the substitution phase only (default: '
                             '--workers below 2e7 unreduced terms, else 1: the forked '
                             'copies of the 36.6M-term 37_corner exceed 90 GB)')
    args = parser.parse_args()
    h5 = load_h5()
    for key in args.system or sorted(SYSTEMS):
        started = time.monotonic()
        stem = f'h10c_{key}'+('_per' if args.periods else '')+(
            f'_face{args.face}' if args.face else '')
        result = build(key, h5, eliminate=not args.no_eliminate,
                       periods=args.periods, face=args.face, quiet=args.quiet,
                       workers=args.workers, elim_workers=args.elim_workers)
        S = result['system']
        info = summary(result)
        if info['inconsistent_generator']:
            print(f"UNIT IDEAL by exact linear elimination: {info['inconsistent_generator']}")
        files, index = export(S.names, result['final'], result['order'], args.out,
                              stem, args.ms_dir, workers=args.workers)
        elim_out = {'order': [S.names[i] for i in result['order']],
                    'eliminated': [{'variable': S.names[v], 'source': next(
                        s for x, s in result['elim'].record if x == S.names[v]),
                        'expression': {' '.join(f'{S.names[i]}^{e}' for i, e in k) or '1':
                                       str(c) for k, c in e.items()}}
                        for v, e in result['elim'].expr.items()]}
        (args.out/f'{stem}.elim.json').write_text(json.dumps(elim_out, indent=0)+'\n')
        if args.singular:
            sing = (args.ms_dir or args.out)/f'{stem}_Q.sing'
            digest, size = write_singular(S.names, result['final'], result['order'], sing)
            files[sing.name] = {'sha256': digest, 'bytes': size, 'characteristic': 0,
                                'generators': len(result['final']), 'kind': 'singular liftstd'}
        manifest = {'system': key, 'files': files, 'summary': info, 'h5_blob': H5_BLOB,
                    'periods': args.periods, 'face': args.face,
                    'build_seconds': round(time.monotonic()-started, 1)}
        (args.out/f'{stem}.manifest.json').write_text(json.dumps(manifest, indent=1)+'\n')
        print(json.dumps({k: v for k, v in info.items() if k != 'eliminated'}, indent=1))
        print('eliminated:', ' '.join(e['variable'] for e in info['eliminated']))
        for name, meta in files.items():
            print(f"{name}: {meta['bytes']} bytes sha256 {meta['sha256']}")
        print(f'[{key}] build {manifest["build_seconds"]} s')


if __name__ == '__main__':
    main()
