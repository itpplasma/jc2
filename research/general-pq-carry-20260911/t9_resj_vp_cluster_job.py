#!/usr/bin/env python3
"""Cluster driver for check_t9_resj_variable_powers.py (python-flint).
  monfree --d D --weights A B [--exact]  per weight t: HF mod p, standard
        monomials and the monomials in I_d (ring picture, embedding +),
        with --exact one generic exact left-kernel functional (Dixon)
        certifying the monomials outside I_d at both roots
  full --d D --weights A B   full-row-rank tests (module picture, one
        embedding): EXACT spanning of the weight-t component
  powers --d D               least N with v^N in I_d for every variable,
        modular ranks at both embeddings, exact where the certificate fits
  socle --d D --weights A B  per weight and BOTH embeddings: all standard
        monomials (ring picture, wp order), the segment test against the
        HF(t) smallest monomials, the differences
Prints a transcript (one line per weight/cell, flushed)."""
import argparse, sys, time
sys.path.insert(0, '.')
import check_t9_resj_module_membership as T
import check_t9_resj_variable_powers as V

ap = argparse.ArgumentParser()
ap.add_argument('mode'); ap.add_argument('--d', type=int, required=True)
ap.add_argument('--weights', type=int, nargs=2); ap.add_argument('--exact', action='store_true')
ap.add_argument('--cert-cap', type=int, default=8000)
a = ap.parse_args()
t0 = time.time(); d = a.d; D = 3 * d
M = T.build_rows(d); W = T.build_module(M)
ps = T.split_prime(D); p0 = T.next_primes(1)[0]
names = ['q%d' % r for r in range(1, d - 1)] + ['c']
def mstr(e):
    return '*'.join('%s^%d' % (n, k) if k > 1 else n for n, k in zip(names, e) if k) or '1'
print('d=%d rows built %.1fs; split prime %d, certificate prime %d' % (d, time.time() - t0, ps, p0), flush=True)
if a.mode == 'monfree':
    for t in range(a.weights[0], a.weights[1] + 1):
        t1 = time.time()
        r = V.standard_monomials(W, t, ps, 1, 'ring')
        line = 'd=%d weight %d: rows %d cols %d rank %d HF %d (generic %d) monomials in I_d mod %d: %d %s; standard: %s' % (
            d, t, r['rows'], r['cols'], r['rank'], r['HF'], max(r['rows'] - r['cols'], 0), ps, len(r['in_ideal']),
            ' '.join(mstr(e) for e in r['in_ideal'][:20]), ' '.join(mstr(e) for e in r['std'][:60]))
        print(line + ' (%.1fs)' % (time.time() - t1), flush=True)
        if a.exact:
            t2 = time.time()
            out, R, c = V.monomials_outside(W, t, D, p0)
            print('  EXACT weight %d: %d of %d monomials certified outside I_d (functional height %s bits, sha256 %s) (%.1fs)' % (
                t, len(out), R, c.get('height_bits'), c.get('sha256'), time.time() - t2), flush=True)
elif a.mode == 'full':
    for t in range(a.weights[0], a.weights[1] + 1):
        t1 = time.time(); ok, rk, R, C = T.full_component_in_ideal(W, t, ps)
        print('d=%d weight %d: full row rank %s (rank %d rows %d cols %d) mod %d (%.1fs)' % (d, t, ok, rk, R, C, ps, time.time() - t1), flush=True)
elif a.mode == 'socle':
    for t in range(a.weights[0], a.weights[1] + 1):
        for sign in (1, -1):
            t1 = time.time()
            r = V.standard_monomials(W, t, ps, sign, 'ring')
            allm = sorted(r['exps'].values(), key=V.monomial_key)
            small = allm[:r['HF']]
            seg = small == r['std']
            print('d=%d weight %d embedding %+d: rows %d cols %d rank %d HF %d, monomials in I_d mod p: %d, segment property %s (%.1fs)' % (
                d, t, sign, r['rows'], r['cols'], r['rank'], r['HF'], len(r['in_ideal']), seg, time.time() - t1), flush=True)
            if not seg:
                ss = set(r['std'])
                print('  smallest-but-not-standard: %s' % ' '.join(mstr(e) for e in small if e not in ss), flush=True)
                print('  standard-but-not-smallest: %s' % ' '.join(mstr(e) for e in r['std'] if e not in set(small)), flush=True)
            print('  STANDARD %s' % ' '.join(mstr(e) for e in r['std']), flush=True)
elif a.mode == 'powers':
    for var, w in V.variables(d):
        N, hist = V.least_power(W, var, ps, p0, verbose=True, cert_cap=a.cert_cap)
        print('N_%s(%d) = %s' % (var, d, N), flush=True)
print('done %.1fs' % (time.time() - t0), flush=True)
