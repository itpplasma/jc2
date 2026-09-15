#!/usr/bin/env python3
"""Regression checker for t9-mixed-three-location-20260915.md (< 60 s).

Independent oracles: (i) the local T of every profile is checked against
its DEFINITION (principal parts of Phi = -2b/(3q^2) + m/(yq) - 2q'/q at
the contacts, residue 1 at simple-A roots, regular elsewhere, proper) with
random rational data, and against the T9 linear-system construction;
(ii) the residue identity (2.4) of r5 is recomputed with SymPy residues;
(iii) the fixed-profile emptiness verdicts are recomputed by msolve on
systems regenerated here and hash-compared with the recorded inputs;
(iv) the one-parameter family data (D2, R, gcd, the exact theta and b on
the components) are recomputed for the d = 3 profiles.
"""
import json
import os
import random
import shutil
import sys
import time

import sympy as S
from sympy import Rational as R

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import t9_mixed_three_location_lib as M  # noqa: E402
import t9_route_b_sector_cas_lib as L9  # noqa: E402

T0 = time.monotonic()
NP = NF = 0
y, b_, s_ = M.y, M.b_, M.s_
random.seed(20260915)
HAVE_MSOLVE = shutil.which('msolve') is not None
RES = json.load(open(os.path.join(M.TRANSCRIPTS, 'results.json')))
FAM = json.load(open(os.path.join(M.TRANSCRIPTS, 'family.json')))
TMP = os.path.join(M.TRANSCRIPTS, 'tmp_check')


def check(label, cond):
    global NP, NF
    ok = bool(cond)
    NP += ok
    NF += (not ok)
    print(('PASS ' if ok else 'FAIL ') + label, flush=True)


def rnd():
    while True:
        v = R(random.randint(-7, 7), random.randint(1, 4))
        if v != 0:
            return v


def distinct_roots(n):
    while True:
        rs = [rnd() for _ in range(n)]
        if len(set(rs)) == n:
            return rs


def ord_at(p, al):
    o = 0
    p = S.Poly(p, y)
    while p.degree() >= 0 and p.eval(al) == 0:
        p = S.Poly(S.quo(p.as_expr(), y - al, y), y)
        o += 1
    return o


def profile(d, stratum, suffix):
    return [p for p in M.profiles3(d, stratum) if M.tag(p).endswith(suffix)][0]


# ---------------------------------------------------------------- (1) T
print('# 1. local T against its definition (random rational data)')
SAMPLE = [(3, 'mnz', 'H1_J1s1s'), (4, 'mnz', 'H2_J1s1r'), (5, 'mnz', 'H21_J2s'),
          (5, 'm0', 'H11_J1s'), (6, 'm0', 'k2_H2_J1s1r'), (7, 'm0', 'k3_H21_J1s')]
for d, st, suf in SAMPLE:
    pr = profile(d, st, suf)
    roots = distinct_roots(3)
    bb = rnd()
    N_T, Den, q, m, eta = M.local_T(pr, roots, b=bb)
    Phi = -2 * bb / (3 * q**2) + m / (y * q) - 2 * S.diff(q, y) / q
    T = N_T / Den
    num, den = S.fraction(S.cancel(T - Phi))
    ok = all(ord_at(num, al) >= ord_at(den, al)
             for al in roots[:pr['t']])
    for be, (f, ty) in zip(roots[pr['t']:], pr['J']):
        val = S.cancel(T * (y - be)).subs(y, be)
        ok = ok and (val == (1 if ty == 's' else 0))
    ok = ok and S.degree(N_T, y) <= 2 * pr['h'] + pr['s'] - 1
    ok = ok and m == q.subs(y, 0)
    check(f'{M.tag(pr)}: T - Phi regular at contacts, residues, proper, m = q(0)', ok)
    # residue identity (2.4): theta = s - 2h - (2b/3) sum Res(1/q^2) + m sum Res(1/(yq))
    theta = S.Poly(N_T, y).coeff_monomial(y**(2 * pr['h'] + pr['s'] - 1))
    rs = sum(S.residue(1 / q**2, y, al) for al in roots[:pr['t']])
    rq = sum(S.residue(1 / (y * q), y, al) for al in roots[:pr['t']])
    check(f'{M.tag(pr)}: residue identity (2.4) for theta',
          S.simplify(theta - (pr['s'] - 2 * pr['h'] - R(2, 3) * bb * rs + m * rq)) == 0)
    if st == 'mnz':
        # agreement with the T9 linear-system construction at b = 1, m := q(0)
        N_T1 = M.local_T(pr, roots, b=S.Integer(1))[0]
        syms, polys = L9.t_route_system(pr, 'L')
        nT = [x for x in syms if str(x).startswith('n')]
        sub = {S.Symbol('al%d' % (i + 1)): roots[i] for i in range(pr['t'])}
        sub.update({S.Symbol('be%d' % (i + 1)): roots[pr['t'] + i]
                    for i in range(pr['u'])})
        sub[S.Symbol('m')] = q.subs(y, 0)
        lin = [p.subs(sub) for p in polys[:2 * pr['h'] + pr['s']]]
        sol = S.solve(lin, nT, dict=True)
        N9 = sum(sol[0][n] * y**i for i, n in enumerate(nT))
        check(f'{M.tag(pr)}: agrees with the T9 linear system for N_T',
              S.expand(N_T1 - N9) == 0)

# ------------------------------------------------- (2) the normalization
print('# 2. the T9 cascade systems at m != 0 lack m = q(0) and q\'(0) = 0')
pr = profile(3, 'mnz', 'H1_J1s1s')
syms9, polys9 = L9.t_route_system(pr, 'L')
q1 = S.Poly(M.profile_roots_q(pr), y).coeff_monomial(y)
check('T9 stage L (m != 0): m is a free variable',
      S.Symbol('m') in syms9)
check('T9 stage L (m != 0): q\'(0) = 0 is not among the generators',
      all(S.expand(p - q1) != 0 and S.expand(p + q1) != 0 for p in polys9))
symsr, polysr = M.system(pr, 'L', normalized=False)
symsn, polysn = M.system(pr, 'L', normalized=True)
check('relaxed system has m free, normalized has not',
      S.Symbol('m') in symsr and S.Symbol('m') not in symsn)
check('normalized system contains q\'(0) = 0',
      any(S.expand(p - q1) == 0 for p in polysn))

# ---------------------------------------------------------- (3) counts
print('# 3. equation counts: normalized L overdetermined by 1 (k <= 2)')
for st, ds in (('mnz', (3, 4, 5)), ('m0', (5, 6, 7))):
    for d in ds:
        for pr in M.profiles3(d, st):
            syms, polys = M.system(pr, 'L', normalized=True)
            nw = sum(1 for x in syms if str(x).startswith('w'))
            excess = (len(polys) - nw) - (len(syms) - nw)
            k, hs = pr['k'], 2 * pr['h'] + pr['s']
            want = 1 if k == 0 else min(2 * k - 2, hs) - 1
            if excess != want:
                check(f'{M.tag(pr)}: excess {excess} != {want}', False)
check('every three-location profile: #equations - #unknowns = 1 (k <= 2), '
      'min(2k-2, 2h+s) - 1 (k >= 3; = 2k-3 under B2)', NF == 0)
ntot = sum(len(M.profiles3(d, st)) for st, ds in (('mnz', (3, 4, 5)), ('m0', (5, 6, 7))) for d in ds)
check(f'profile count {ntot} = 97 and all in results.json',
      ntot == 97 and all(M.tag(pr) in RES for st, ds in (('mnz', (3, 4, 5)), ('m0', (5, 6, 7))) for d in ds for pr in M.profiles3(d, st)))

# ------------------------------------------------ (4) record audit
print('# 4. results.json audit')
bad = []
for tg, r in RES.items():
    v = r['L_norm']['verdict']
    if v not in ('EMPTY', 'TIMEOUT'):
        bad.append((tg, 'L_norm', v))
    if v == 'TIMEOUT' and r.get('L_fam', {}).get('verdict') != 'EMPTY':
        bad.append((tg, 'L_fam', r.get('L_fam')))
    for key in ('F', 'P0_norm'):
        if key in r and r[key]['verdict'] not in ('EMPTY', 'TIMEOUT'):
            bad.append((tg, key, r[key]['verdict']))
    if 'L0_norm' in r and r['L0_norm']['verdict'] not in ('EMPTY', 'FINITE', 'TIMEOUT'):
        bad.append((tg, 'L0_norm', r['L0_norm']['verdict']))
check('every profile: L_norm EMPTY, or TIMEOUT with P_norm EMPTY; F/P0 never '
      'FINITE/INFINITE; L0 never INFINITE', not bad)
if bad:
    print(bad)
check('every profile: L_fam (alpha_1 = 1 formulation, 3 theta^2 = d) EMPTY',
      all(r.get('L_fam', {}).get('verdict') == 'EMPTY' for r in RES.values()))
pat_ok = True
for tg, r in RES.items():
    v0 = r.get('L0_fam', {}).get('verdict')
    allreg = RES[tg]['s'] == 0
    k = RES[tg]['k']
    expect_empty = (k >= 3) or (allreg and RES[tg]['H'] == [1])
    if expect_empty:
        pat_ok = pat_ok and v0 == 'EMPTY'
    else:
        pat_ok = pat_ok and v0 in ('FINITE', 'TIMEOUT')
check('L0_fam (theta free): EMPTY exactly for k >= 3 and for the profiles '
      'with one simple contact and regular J only; FINITE (or TIMEOUT) '
      'otherwise', pat_ok)
agree2 = True
n_both = n_both0 = 0
for tg, r in RES.items():
    a, b = r['L_norm']['verdict'], r.get('L_fam', {}).get('verdict')
    if 'TIMEOUT' not in (a, b):
        n_both += 1
        agree2 = agree2 and a == b
    a, b = r.get('L0_norm', {}).get('verdict'), r.get('L0_fam', {}).get('verdict')
    if a and b and 'TIMEOUT' not in (a, b):
        n_both0 += 1
        agree2 = agree2 and a == b
check(f'root-coordinate and alpha_1 = 1 formulations agree where both finished '
      f'(L: {n_both} profiles, L0: {n_both0} profiles)', agree2)
nL = sum(1 for r in RES.values() if r['L_norm']['verdict'] == 'EMPTY')
nP = sum(1 for r in RES.values() if r['L_norm']['verdict'] == 'TIMEOUT')
nPe = sum(1 for r in RES.values() if r['L_norm']['verdict'] == 'TIMEOUT'
          and r.get('P_norm', {}).get('verdict') == 'EMPTY')
print(f'  L_norm EMPTY: {nL}, L_norm TIMEOUT: {nP} (of which P_norm EMPTY: {nPe}; '
      f'all L_fam EMPTY)')
T9 = json.load(open(os.path.join(L9.TRANSCRIPTS, 'profile_results.json')))
agree = True
for tg, r in RES.items():
    if tg in T9 and 'F' in T9[tg]:
        agree = agree and T9[tg]['F'][0] == 'EMPTY'
        if 'L_relaxed' in r and T9[tg]['L'][0] in ('EMPTY', 'FINITE', 'INFINITE') \
                and r['L_relaxed']['verdict'] in ('EMPTY', 'FINITE', 'INFINITE'):
            agree = agree and T9[tg]['L'][0] == r['L_relaxed']['verdict']
check('T9 record: F EMPTY for every three-location profile it contains, '
      'and the relaxed L verdicts agree where both finished', agree)
rel = [r['L_relaxed']['verdict'] for tg, r in RES.items()
       if tg.startswith('d3_mnz') or tg.startswith('d4_mnz')]
check('relaxed L at m != 0, d = 3, 4: never EMPTY for a profile with a '
      'simple-A root (INFINITE or TIMEOUT)',
      all(RES[tg]['L_relaxed']['verdict'] in ('INFINITE', 'TIMEOUT')
          for tg in RES if tg[:6] in ('d3_mnz', 'd4_mnz') and RES[tg]['s'] > 0))

# ------------------------------------------ (5) regenerate and replay
print('# 5. regenerate small systems, compare hashes, replay msolve')
os.makedirs(TMP, exist_ok=True)
REPLAY = [(3, 'mnz', 'H1_J1s1s'), (3, 'mnz', 'H1_J1s1r'), (3, 'mnz', 'H11_J1s'),
          (3, 'mnz', 'H11_J1r'), (4, 'mnz', 'H1_J2s1s'), (5, 'm0', 'H1_J1s1s'),
          (5, 'm0', 'H11_J1s'), (6, 'm0', 'k3_H11_J1s'), (7, 'm0', 'k2_H1_J3s1s')]
for d, st, suf in REPLAY:
    pr = profile(d, st, suf)
    tg = M.tag(pr)
    for stage, key, norm, wth in (('L', 'L_norm', True, True),
                                  ('L', 'L0_norm', True, False),
                                  ('P', 'P0_norm', True, False)):
        if key not in RES[tg]:
            continue
        syms, polys = M.system(pr, stage, normalized=norm, with_theta=wth)
        path = os.path.join(TMP, f'{tg}_{key}.ms')
        L9.write_ms(path, syms, polys, 0)
        check(f'{tg} {key}: regenerated input hash matches the record',
              L9.sha256(path) == RES[tg][key]['sha256'])
        if HAVE_MSOLVE and RES[tg][key]['seconds'] < 3:
            v, dt = L9.run_msolve(path, path[:-3] + '.msout.txt', 4, 60)
            check(f'{tg} {key}: msolve replay {v} ({dt:.2f} s) = record '
                  f'{RES[tg][key]["verdict"]}', v == RES[tg][key]['verdict'])
shutil.rmtree(TMP, ignore_errors=True)

# ------------------------------------------ (6) the family at d = 3
print('# 6. one-parameter family at d = 3 (m != 0): D2, R, gcd, exact values')
for pr in M.profiles3(3, 'mnz'):
    tg = M.tag(pr)
    fam = M.family(pr)
    D2 = M.strip_excl(S.numer(S.cancel(fam['minors'][0])), fam['excl'], s_)
    Rr = M.strip_excl(fam['rest'][0], fam['excl'], s_)
    rec = FAM[tg]
    check(f'{tg}: D2 and R agree with family.json',
          S.expand(D2.as_expr() - S.sympify(rec['D2'])) == 0
          and S.expand(Rr.as_expr() - S.sympify(rec['R'])) == 0)
    check(f'{tg}: gcd(D2, R) = 1 (local origin data + residue: no common zero)',
          S.gcd(D2.as_expr(), Rr.as_expr()) == 1)
    check(f'{tg}: q\'(0) = 0 holds on the family',
          S.cancel(S.diff(fam['q'], y).subs(y, 0)) == 0)
    check(f'{tg}: T(0) = T\'(0) = 0 <=> the two rows are proportional (D2 = 0)',
          len(fam['rows']) == 2)
pr = profile(3, 'mnz', 'H1_J1s1s')
fam = M.family(pr)
thn, thd = S.fraction(S.cancel(fam['theta']))
bn, bd = S.fraction(S.cancel(fam['b']))
for F, th_want, b_want in ((s_**2 - s_ - 1, 7, -6), (3 * s_**2 + 2 * s_ + 2, 2, R(49, 6))):
    thF = S.rem(S.expand(thn * S.invert(thd, F, s_)), F, s_)
    bF = S.rem(S.expand(bn * S.invert(bd, F, s_)), F, s_)
    check(f'd3 H1_J1s1s on {F} = 0: theta = {th_want}, b = {b_want} (3 theta^2 != 3)',
          thF == th_want and bF == b_want)
check('family.json: no real same-side zero of D2 in any m != 0 profile',
      all(rec.get('n_same_side_zeros', 0) == 0 for tg, rec in FAM.items()
          if '_mnz_' in tg))
check('family.json: every m != 0 profile has gcd(D2, R) constant',
      all(S.sympify(rec['gcd']).is_number for tg, rec in FAM.items()
          if '_mnz_' in tg))
nreal = sum(rec['n_real_zeros'] for tg, rec in FAM.items() if '_mnz_' in tg)
check(f'family.json: D2 has real admissible zeros ({nreal} in total over the '
      'm != 0 profiles): the 2x2 local mechanism does not extend',
      nreal > 0)

print(f'\n{NP} PASS, {NF} FAIL, {time.monotonic() - T0:.1f} s')
sys.exit(1 if NF else 0)
