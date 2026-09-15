#!/usr/bin/env python3
"""Cluster driver for check_t9_resj_module_membership.py (python-flint).
  cert  --d D --N N   exact left-kernel certificate of b^N not in (13)
  full  --d D --weights A B   full-row-rank tests at weights A..B (one embedding)
Prints a transcript; the certificate vector is saved as JSON (hex)."""
import argparse, gzip, json, sys, time
sys.path.insert(0, '.')
import check_t9_resj_module_membership as T

ap = argparse.ArgumentParser()
ap.add_argument('mode'); ap.add_argument('--d', type=int, required=True)
ap.add_argument('--N', type=int, default=3); ap.add_argument('--weights', type=int, nargs=2)
a = ap.parse_args()
t0 = time.time(); d = a.d; D = 3 * d
M = T.build_rows(d); W = T.build_module(M)
print('d=%d rows built %.1fs; eta norm %s' % (d, time.time() - t0, W['eta'].norm_const()), flush=True)
ps = T.split_prime(D); p0 = T.next_primes(1)[0]
if a.mode == 'cert':
    S = T.build_system(W, a.N)
    print('weight-%d K-system %dx%d built %.1fs' % (S['T'], S['nrows'], len(S['columns']), time.time() - t0), flush=True)
    for sign in (1, -1):
        rk, R, C = T.embedded_rank(S, D, ps, sign); rka = T.embedded_rank(S, D, ps, sign, with_target=True)[0]
        print('embedding %+d mod %d: rank %d augmented %d rows %d (%.1fs)' % (sign, ps, rk, rka, R, time.time() - t0), flush=True)
    cert = T.exact_nonmembership_certificate(S, D, p0, verbose=True)
    summary = {k: v for k, v in cert.items() if k != 'y'} if cert else None
    print('CERTIFICATE d=%d N=%d: %s (%.1fs)' % (d, a.N, summary, time.time() - t0), flush=True)
    if cert and 'y' in cert:
        with gzip.open('t9_resj_d%d_N%d_kernel_vector.json.gz' % (d, a.N), 'wt') as f:
            json.dump({str(i): [format(v.numerator, 'x'), format(v.denominator, 'x')] for i, v in cert['y'].items()}, f)
        print('kernel vector saved', flush=True)
elif a.mode == 'full':
    for t_ in range(a.weights[0], a.weights[1] + 1):
        t = time.time(); ok, rk, R, C = T.full_component_in_ideal(W, t_, ps)
        print('d=%d weight %d: full row rank %s (rank %d rows %d cols %d) mod %d (%.1fs)' % (d, t_, ok, rk, R, C, ps, time.time() - t), flush=True)
print('done %.1fs' % (time.time() - t0))
