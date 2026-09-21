#!/usr/bin/env sage
"""Rigorous (validated interval arithmetic) straight-chord corridor certificate
along a piecewise-linear base path with Gaussian-rational vertices, for
p = t^4 + 4t and a real polynomial q with rational coefficients.

Specification (02-result.md section 3):
  Box I = [tau_a, tau_b] of a segment x(tau) = A + tau (B - A), X = CIF enclosure of x(I).
  (S1) Smith root inclusion [B. T. Smith, J. ACM 17 (1970) 661-674]: for distinct centres c_i and
       r_i = 4 sup_{x in X} |f_x(c_i)| / prod_{j != i} |c_i - c_j|, f_x(t) = t^4 + 4t - x, every root of
       f_x lies in the union of the disks D(c_i, r_i), and a connected component made of m disks
       contains exactly m roots, for every x in X.  Four pairwise disjoint disks => one root each,
       continuous labels on I.
  (S2) Y_i = q(t_i) lies in Q_i = q(box(D_i)) (Horner in CIF over the square box containing D_i).
  (S3) Regular fibres: for all i < j, 0 not in Q_i - Q_j (no node value on the box).
  (S4) Chord test, carried pair (a,b), third k: Z = (Q_k - Q_a) conj(Q_b - Q_a);
       PASS iff 0 not in Im Z, or sup Re Z < 0, or inf Re Z > sup |Q_b - Q_a|^2.
  (S5) Cluster form on boxes starting at the initial critical value: the two disks nearest the
       critical parameter tc may overlap (component of two disks = exactly two roots, the coalescing
       pair since tc lies in it at tau = 0); PASS iff the box q(cluster box) is disjoint from Q_k for
       both other k (the chord lies in the convex cluster box) and the other disks are disjoint.
  (S6) Label continuity between consecutive boxes: at the shared tau each old disk meets exactly one
       new disk (bijection); the carried pair is transported through it.
  A failing box is bisected (depth limit => FAIL).  Vertices exact; centres floating; every inequality
  is evaluated in RIF/CIF at PREC bits.
Worker SI-crossed-corridor, 21 Sep 2026.
"""
import sys, time, itertools
from sage.all import *

import os
PREC = int(os.environ.get('SI_PREC', '53'))
RIF = RealIntervalField(PREC); CIF = ComplexIntervalField(PREC)
R = PolynomialRing(QQ, 't'); T = R.gen()

def q_lam(lam):
    lam = QQ(lam)
    return T**10 + 10*T**7 + 30*T**4 + 20*T + lam*(T**6 + 6*T**3) + (6*lam - 20)*T**2

def horner(poly, z):
    acc = CIF(0)
    for c in reversed(list(poly)):
        acc = acc * z + CIF(c)
    return acc

def box_of_disk(c, r):
    return CIF(RIF(c.real()) + RIF(-r.upper(), r.upper()), RIF(c.imag()) + RIF(-r.upper(), r.upper()))

def smith_radii(X, cs):
    rad = []
    for i, c in enumerate(cs):
        fc = CIF(c) ** 4 + 4 * CIF(c) - X
        num = RIF(4 * fc.abs().upper())
        den = RIF(1)
        for j, d in enumerate(cs):
            if j != i: den *= RIF((CIF(c) - CIF(d)).abs().lower())
        rad.append(num / den)
    return rad

def disjoint(c1, r1, c2, r2):
    return (CIF(c1) - CIF(c2)).abs().lower() > (r1 + r2).upper()

def chord_ok(Qa, Qb, Qk):
    Z = (Qk - Qa) * (Qb - Qa).conjugate()
    if not Z.imag().contains_zero(): return 'offline'
    if Z.real().upper() < 0: return 'behind_a'
    if Z.real().lower() > ((Qb - Qa).abs() ** 2).upper(): return 'beyond_b'
    return None

def roots_float(x):
    return [CDF(r) for r in (T**4 + 4*T - x).change_ring(CDF).roots(multiplicities=False)]

class Certifier:
    def __init__(self, q, verbose=False):
        self.q = q; self.verbose = verbose; self.nboxes = 0; self.maxdepth = 0; self.log = []
        self.kinds = {}

    def box(self, A, B, ta, tb):
        tau = RIF(ta, tb)
        X = CIF(RIF(A[0]) + tau * RIF(B[0] - A[0]), RIF(A[1]) + tau * RIF(B[1] - A[1]))
        tm = (ta + tb) / 2
        xm = CDF(float(A[0] + tm * (B[0] - A[0])), float(A[1] + tm * (B[1] - A[1])))
        cs = roots_float(xm)
        return X, cs, smith_radii(X, cs)

    def run_segment(self, A, B, state, tc, depth_max=48):
        """state = None at the path start (cluster at A, critical parameter tc) or
        dict(cs, rs, pair) at tau = 0.  Returns the state at tau = 1 or None."""
        stack = [(QQ(0), QQ(1), 0)]
        while stack:
            ta, tb, depth = stack.pop()
            X, cs, rs = self.box(A, B, ta, tb)
            self.maxdepth = max(self.maxdepth, depth)
            ok, reason, new = True, '', None
            if state is None or state.get('cluster'):
                order = sorted(range(4), key=lambda i: abs(cs[i] - CDF(tc)))
                ca, cb = order[0], order[1]; others = order[2:]
                for i in others:
                    for j in (ca, cb):
                        if not disjoint(cs[i], rs[i], cs[j], rs[j]): ok, reason = False, 'cluster/other overlap'
                if not disjoint(cs[others[0]], rs[others[0]], cs[others[1]], rs[others[1]]): ok, reason = False, 'others overlap'
                if ok:
                    lo_re = min((RIF(cs[i].real()) - rs[i]).lower() for i in (ca, cb)); hi_re = max((RIF(cs[i].real()) + rs[i]).upper() for i in (ca, cb))
                    lo_im = min((RIF(cs[i].imag()) - rs[i]).lower() for i in (ca, cb)); hi_im = max((RIF(cs[i].imag()) + rs[i]).upper() for i in (ca, cb))
                    CB = CIF(RIF(lo_re, hi_re), RIF(lo_im, hi_im))
                    if state is None and not (CB - CIF(tc)).contains_zero(): ok, reason = False, "cluster box misses tc"
                    if state is not None:
                        # continuity from the previous cluster box: old cluster disks meet only the new cluster disks
                        pcs, prs = state['cs'], state['rs']
                        for i in state['clpair']:
                            hits = [j for j in range(4) if not disjoint(pcs[i], prs[i], cs[j], rs[j])]
                            if not set(hits) <= {ca, cb} or not hits: ok, reason = False, 'cluster continuity'
                        for i in state['others']:
                            hits = [j for j in range(4) if not disjoint(pcs[i], prs[i], cs[j], rs[j])]
                            if len(hits) != 1 or hits[0] in (ca, cb): ok, reason = False, 'cluster continuity (others)'
                if ok:
                    Qcl = horner(self.q, CB); Qo = {i: horner(self.q, box_of_disk(cs[i], rs[i])) for i in others}
                    for i in others:
                        if (Qo[i] - Qcl).contains_zero(): ok, reason = False, f'Q{i} meets cluster box'
                    if (Qo[others[0]] - Qo[others[1]]).contains_zero(): ok, reason = False, 'others collide'
                if ok:
                    new = dict(cs=cs, rs=rs, cluster=True, clpair=(ca, cb), others=tuple(others), pair=None)
                    # try to leave cluster mode: if the two cluster disks are disjoint, switch to separated mode
                    if disjoint(cs[ca], rs[ca], cs[cb], rs[cb]):
                        new = dict(cs=cs, rs=rs, cluster=False, pair=(ca, cb))
                        # in that case also run the full separated tests below
                        ok, reason = self.separated_tests(cs, rs, (ca, cb))
                        if not ok: new = dict(cs=cs, rs=rs, cluster=True, clpair=(ca, cb), others=tuple(others), pair=None); ok = True
            else:
                for i, j in itertools.combinations(range(4), 2):
                    if not disjoint(cs[i], rs[i], cs[j], rs[j]): ok, reason = False, f'disks {i},{j} overlap'
                if ok:
                    pcs, prs = state['cs'], state['rs']; sigma = {}
                    for i in range(4):
                        hits = [j for j in range(4) if not disjoint(pcs[i], prs[i], cs[j], rs[j])]
                        if len(hits) != 1: ok, reason = False, f'continuity: old disk {i} meets {hits}'; break
                        sigma[i] = hits[0]
                    if ok and len(set(sigma.values())) != 4: ok, reason = False, 'continuity: not a bijection'
                if ok:
                    pair = tuple(sorted(sigma[i] for i in state['pair']))
                    ok, reason = self.separated_tests(cs, rs, pair)
                    new = dict(cs=cs, rs=rs, cluster=False, pair=pair)
            if ok:
                self.nboxes += 1; state = new
                if self.verbose and self.nboxes % 500 == 0:
                    print(f"    boxes {self.nboxes} tau {float(tb):.5f} depth {depth}", flush=True)
                continue
            if depth >= depth_max:
                self.log.append(f"FAIL segment {A}->{B} tau=[{float(ta)},{float(tb)}] depth {depth}: {reason}")
                return None
            tm = (ta + tb) / 2
            stack.append((tm, tb, depth + 1)); stack.append((ta, tm, depth + 1))
        return state

    def separated_tests(self, cs, rs, pair):
        Q = [horner(self.q, box_of_disk(cs[i], rs[i])) for i in range(4)]
        for i, j in itertools.combinations(range(4), 2):
            if (Q[i] - Q[j]).contains_zero(): return False, f'Y{i}=Y{j} possible (node)'
        a, b = pair
        for k in range(4):
            if k in pair: continue
            kind = chord_ok(Q[a], Q[b], Q[k])
            if kind is None: return False, f'chord test fails for k={k}'
            self.kinds[kind] = self.kinds.get(kind, 0) + 1
        return True, ''

def certify_path(q, verts, tc, verbose=True):
    """verts: list of (re, im) rational pairs, verts[0] the critical value; tc the critical parameter (CDF)."""
    V = [(a, b) for a, b in verts]
    C = Certifier(q, verbose); state = None; t0 = time.time()
    for s in range(len(V) - 1):
        state = C.run_segment(V[s], V[s + 1], state, tc)
        if state is None:
            print("  " + C.log[-1], flush=True); return None, C
        if verbose:
            print(f"  segment {s}: {V[s]} -> {V[s+1]} certified; boxes {C.nboxes}, max depth {C.maxdepth}, kinds {C.kinds}, {time.time()-t0:.1f}s", flush=True)
    return state, C

def final_pair_check(state, expected):
    """expected: two CIF points that must lie in the two pair disks (one each)."""
    cs, rs, pair = state['cs'], state['rs'], state['pair']
    hits = []
    for e in expected:
        h = [i for i in pair if (CIF(cs[i]) - e).abs().upper() <= rs[i].lower()]
        hits.append(h)
    return hits

if __name__ == '__main__':
    lam = QQ(sys.argv[1]) if len(sys.argv) > 1 else QQ(3)
    q = q_lam(lam)
    print(f"lam = {lam}, q = {q}, PREC = {PREC}")
