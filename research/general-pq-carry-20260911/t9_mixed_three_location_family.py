#!/usr/bin/env python3
"""One-parameter (m != 0) / two-parameter (m = 0) family analysis of every
three-location profile: the moment rows (p_n, w_n) of T = -b Phat + What,
the first 2x2 minor D2, the residue condition R, their gcd, the real
admissible zeros of D2 with their configuration class and theta^2, and
(m != 0) the sign structure of the coefficient vector in the pole basis.
Writes controller-uniform/cas-pipeline/t9-mixed-three/family.json."""
import json
import os
import sys
import time

import sympy as S

import t9_mixed_three_location_lib as M

s = M.s_
r3 = S.Symbol('r3')
OUT = os.path.join(M.TRANSCRIPTS, 'family.json')
os.makedirs(M.TRANSCRIPTS, exist_ok=True)
rec = json.load(open(OUT)) if os.path.exists(OUT) else {}
ONLY = sys.argv[1] if len(sys.argv) > 1 else None


def same_side(vals, t):
    """All contacts real of one sign, all noncontacts real of the other."""
    if any(abs(S.im(v)) > 1e-12 for v in vals):
        return False
    cs = [S.re(v) for v in vals[:t]]
    ns = [S.re(v) for v in vals[t:]]
    return (all(c > 0 for c in cs) and all(n < 0 for n in ns)) or \
        (all(c < 0 for c in cs) and all(n > 0 for n in ns))


def analyse_mnz(pr, fam):
    D2 = M.strip_excl(S.numer(S.cancel(fam['minors'][0])), fam['excl'], s)
    R = M.strip_excl(fam['rest'][0], fam['excl'], s)
    g = S.gcd(D2.as_expr(), R.as_expr())
    zeros = []
    for z in D2.nroots(n=25, maxsteps=200):
        vals = [S.N(x.subs(s, z), 20) for x in fam['roots']]
        real = abs(S.im(z)) < 1e-12
        th = S.N(fam['theta'].subs(s, z), 20)
        bval = S.N(fam['b'].subs(s, z), 20)
        entry = {'s': str(S.N(z, 12)), 'real': bool(real),
                 'same_side': bool(same_side(vals, pr['t'])),
                 'roots': [str(S.N(v, 10)) for v in vals],
                 'theta2': str(S.N(th**2, 12)), 'b': str(S.N(bval, 12))}
        if real:
            cols = M.pole_basis(pr, fam, S.re(z), S.re(bval))
            entry['sign_changes_v'] = M.sign_changes([c['v'] for c in cols])
            entry['V01_TP2'] = bool(all(S.re(c['l0']) > 0 for c in cols))
        zeros.append(entry)
    return {'D2': str(D2.as_expr()), 'R': str(R.as_expr()),
            'deg_D2': D2.degree(), 'deg_R': R.degree(), 'gcd': str(g),
            'n_real_zeros': sum(1 for z in zeros if z['real']),
            'n_same_side_zeros': sum(1 for z in zeros if z['same_side']),
            'zeros': zeros}


def analyse_m0(pr, fam):
    out = {'minors': [str(S.numer(S.cancel(mm))) for mm in fam['minors']],
           'Q': str(fam['rest'][0]), 'R': str(fam['rest'][1])}
    if pr['k'] == 2:
        D2 = S.numer(S.cancel(fam['minors'][0]))
        Q, R = fam['rest']
        A = S.resultant(D2, Q, r3)
        B = S.resultant(D2, R, r3)
        A = M.strip_excl(A, [e for e in fam['excl'] if not e.has(r3)]
                         + [s], s)
        B = M.strip_excl(B, [e for e in fam['excl'] if not e.has(r3)]
                         + [s], s)
        out['res_r_D2_Q_deg'] = A.degree()
        out['res_r_D2_R_deg'] = B.degree()
        out['gcd_projections'] = str(S.gcd(A.as_expr(), B.as_expr()))
    return out


t0 = time.monotonic()
for stratum, ds in (('mnz', (3, 4, 5)), ('m0', (5, 6, 7))):
    for d in ds:
        for pr in M.profiles3(d, stratum):
            tg = M.tag(pr)
            if tg in rec or (ONLY and ONLY not in tg):
                continue
            t1 = time.monotonic()
            fam = M.family(pr)
            entry = {'feasible': pr['feasible'], 't': pr['t'], 'u': pr['u'],
                     'rows': [[str(p), str(w)] for p, w in fam['rows']],
                     'rinf': [str(x) for x in fam['rinf']],
                     'roots': [str(x) for x in fam['roots']]}
            entry.update(analyse_mnz(pr, fam) if stratum == 'mnz'
                         else analyse_m0(pr, fam))
            entry['seconds'] = round(time.monotonic() - t1, 1)
            rec[tg] = entry
            json.dump(rec, open(OUT, 'w'), indent=1, sort_keys=True)
            print(tg, entry.get('gcd', entry.get('gcd_projections')),
                  'real zeros', entry.get('n_real_zeros'),
                  'same-side', entry.get('n_same_side_zeros'),
                  entry['seconds'], flush=True)
print('total', round(time.monotonic() - t0, 1))
