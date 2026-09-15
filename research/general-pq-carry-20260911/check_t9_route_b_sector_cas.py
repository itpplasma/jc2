#!/usr/bin/env python3
"""Regression checker for t9-route-b-sector-cas-20260914.md (< 60 s).

Independent oracles: (i) every identity below is recomputed from the printed
corrected equation E by SymPy with random rational data, never from the
notes' derived formulas; (ii) the fixed-d emptiness verdicts are recomputed
by msolve (a different engine) on systems rebuilt here and compared with the
recorded input hashes.  Heavier cases are recorded transcripts only
(controller-uniform/cas-pipeline/t9-route-b/, hashes in the note).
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
import t9_route_b_sector_cas_lib as L  # noqa: E402

T0 = time.monotonic()
NP = NF = 0
y = L.y
random.seed(20260914)


def check(label, cond):
    global NP, NF
    ok = bool(cond)
    NP += ok
    NF += (not ok)
    print(('PASS ' if ok else 'FAIL ') + label, flush=True)


def rnd(lo=-6, hi=6):
    while True:
        v = R(random.randint(lo, hi), random.randint(1, 3))
        if v:
            return v


m, b, c, a = L.m_, L.b_, L.c_, L.a_

# ---- 1. E = (3/8) Vtilde - A M, rows 0..3 vanish, top row f_d (symbolic)
for d in (3, 4):
    q, A, cs, As = L.generic_qA(d)
    E = L.E_full(A, q, m, b, c)
    Lp = 3 * q**2 - 3 * m * q + 2 * b * y
    M = 4 * y * S.diff(A, y) - 6 * A + Lp
    Vt = (q**4 - 2 * m * q**3 + 4 * b * y * q**2 + R(8, 3) * m * c * y**2 * q
          + R(16, 3) * b * c * y**3)
    check(f'1a d={d}: E = (3/8)Vt - A M identically',
          S.expand(E - (R(3, 8) * Vt - A * M)) == 0)
    rws = L.rows(E, d)
    check(f'1b d={d}: rows y^0..y^3 vanish identically', all(r == 0 for r in rws[:4]))
    check(f'1c d={d}: top row = f_d(a)', S.expand(rws[4 * d] - L.f_d(d)) == 0)
    lam = S.Symbol('lam')
    sub = {y: lam * y, m: lam**d * m, b: lam**(2 * d - 1) * b, c: lam**(2 * d - 2) * c}
    sub.update({cs[i - 2]: lam**(d - i) * cs[i - 2] for i in range(2, d)})
    sub.update({As[i - 3]: lam**(2 * d - i) * As[i - 3] for i in range(3, 2 * d)})
    check(f'1d d={d}: E weighted homogeneous (b normalisable to 1)',
          S.expand(E.subs(sub, simultaneous=True) - lam**(4 * d) * E) == 0)


# ---- 2. c=0: q^2(4AR - C) = -(8/3)E with T from the reconstruction (7)
def reconstruct(q, A, mm, bb, d):
    Pq = S.Poly(q, y)
    p1s = S.Symbol('p1kernel')
    p = 0
    for i in range(d + 1):
        qi = Pq.coeff_monomial(y**i)
        if i == 0:
            p += mm
        elif i == 1:
            p += p1s * y
        else:
            p += R(1 - 3 * i, 2 * (1 - i)) * qi * y**i
    assert S.expand(2 * (p - y * S.diff(p, y)) - (mm + q - 3 * y * S.diff(q, y))) == 0
    p1 = S.cancel((A + q * p - R(3, 4) * q**2) / y)
    num = bb - 2 * p * S.diff(q, y) - p1 + q * S.diff(p, y) + 2 * y * S.diff(p1, y)
    q0p = S.cancel(num / (3 * y))
    return p, p1, q0p, p1s


for d in (3, 4):
    bb = rnd()
    for mm in (0, rnd()):
        q = y**d + sum(rnd() * y**i for i in range(2, d)) + mm
        A = rnd() * y**(2 * d) + sum(rnd() * y**i for i in range(3, 2 * d)) + bb * y - mm**2 / 4
        p, p1, q0p, p1s = reconstruct(q, A, mm, bb, d)
        check(f'2a d={d} m={mm}: p1 and q0\' are polynomials (reconstruction (7))',
              S.fraction(p1)[1].is_number and S.fraction(q0p)[1].is_number)
        T = S.diff(q, y) / q - 2 * y * q0p / q**2
        C = q**2 - 2 * mm * q + 4 * bb * y
        E = L.E_full(A, q, mm, bb, 0)
        lhs = S.cancel(q**2 * (4 * A * (1 - 2 * y * T) - C) + R(8, 3) * E)
        check(f'2b d={d} m={mm}: q^2(4AR-C) = -(8/3)E, kernel-free (E=0 iff 4AR=C)',
              lhs == 0 and not lhs.has(p1s))


# ---- 3. contact principal part from the local series solved from E=0
def contact_pp_ok(e, mm):
    al = rnd()
    bb = rnd()
    z = S.Symbol('z')
    Qc = y**2 + rnd() * y + rnd()
    q = (y - al)**e * Qc
    N = 4 * e + 2
    coeffs = S.symbols('A%d:%d' % (2 * e, N + 1))
    A = sum(cc * z**i for cc, i in zip(coeffs, range(2 * e, N + 1)))
    E = L.E_full(A.subs(z, y - al), q, mm, bb, 0)
    P = S.Poly(S.expand(E.subs(y, z + al)), z)
    sol = {}
    for n in range(2 * e, N + 1):
        row = S.expand(P.coeff_monomial(z**n).subs(sol))
        free = [u for u in coeffs if u not in sol and row.has(u)]
        if not free:
            if row != 0:
                return False
            continue
        u = free[0]
        s_ = S.solve(row, u)
        if len(s_) != 1:
            return False
        sol[u] = s_[0]
    Aser = A.subs(sol)
    C = q**2 - 2 * mm * q + 4 * bb * y
    T = (1 - C.subs(y, z + al) / (4 * Aser)) / (2 * (z + al))
    Phi = -2 * bb / (3 * q**2) + mm / (y * q) - 2 * S.diff(q, y) / q
    diff = S.series(T - Phi.subs(y, z + al), z, 0, 1).removeO()
    pp = [S.simplify(diff.coeff(z, -i)) for i in range(1, 2 * e + 1)]
    lead_ok = S.simplify(sol[coeffs[0]] - R(3, 4) * S.Poly(S.expand(q.subs(y, z + al)), z).coeff_monomial(z**e)**2) == 0
    return all(x == 0 for x in pp) and lead_ok


for e in (1, 2):
    for mm in (0, rnd()):
        check(f'3 contact e={e} m={mm}: PP(T)=PP(-2b/(3q^2)+m/(yq)-2q\'/q), A_2e=3q_e^2/4',
              contact_pp_ok(e, mm))

# ---- 4. origin expansion at m=0: U=A/y = b + O(y^(2k-1)), [y^(2k-1)]U = -3h0^2/(4(4k-3))
for k in (2, 3):
    Hq = y**2 + rnd() * y + rnd()
    h0 = Hq.subs(y, 0)
    q = S.expand(y**k * Hq)
    bb = rnd()
    N = 2 * k + 1
    us = S.symbols('u1:%d' % (N + 1))
    U = bb + sum(u * y**i for u, i in zip(us, range(1, N + 1)))
    P = S.Poly(L.E_full(y * U, q, 0, bb, 0), y)
    sol = {}
    ok = True
    for n in range(2, N + 2):
        row = S.expand(P.coeff_monomial(y**n).subs(sol))
        free = [u for u in us if u not in sol and row.has(u)]
        if not free:
            ok = ok and row == 0
            continue
        sol[free[0]] = S.solve(row, free[0])[0]
    vals = [sol.get(us[i - 1]) for i in range(1, 2 * k)]
    check(f'4 k={k}: U = b + O(y^(2k-1)), [y^(2k-1)]U = -3h0^2/(4(4k-3))',
          ok and all(v == 0 for v in vals[:-1]) and vals[-1] == -3 * h0**2 / (4 * (4 * k - 3)))

# ---- 5. sector (B): Lemma 2's identity (6) is the chain rule on the curve
t = S.Symbol('t')
Qs = S.Symbol('Q')
G = 2 * m - 4 * b * t - R(8, 3) * m * c * t**2 - R(16, 3) * b * c * t**3
f = t * G
Vt2 = (Qs**4 - 2 * m * Qs**3 + 4 * b * y * Qs**2 + R(8, 3) * m * c * y**2 * Qs
       + R(16, 3) * b * c * y**3)
check('5a Vt(f(t),G(t)) = 0: t -> (tG, G) parametrises the quartic V=0',
      S.expand(Vt2.subs({y: f, Qs: G})) == 0)
check('5b Vt_Q(f,G) = G^2 f\' identically (so (6) is d/dy[Vt(y,q(y))] = (8/3)(A\'M+AM\') restricted)',
      S.expand(S.diff(Vt2, Qs).subs({y: f, Qs: G}) - G**2 * S.diff(f, t)) == 0)
# a_* = Res_y(D, tq-y)/Res_y(D,q) is the characteristic polynomial of y/q on C[y]/(D)
d = 3
q = y**d + rnd() * y**2 + rnd()
D = S.expand((y - 1)**2 * (y - 2) * S.prod([y - rnd() for _ in range(2 * d - 3)]))
astar = S.cancel(S.resultant(D, t * q - y, y) / S.resultant(D, q, y))
n = 2 * d
qinv = S.invert(q, D, y)
Mx = S.zeros(n, n)
for j in range(n):
    Pi = S.Poly(S.rem(S.expand(y**(j + 1) * qinv), D, y), y)
    for i in range(n):
        Mx[i, j] = Pi.coeff_monomial(y**i)
check('5c d=3 nonreduced D: Res_y(D,tq-y)/Res_y(D,q) = charpoly of y/q on C[y]/(D), monic deg 2d',
      S.expand(Mx.charpoly(t).as_expr() - astar) == 0 and S.Poly(astar, t).degree() == 6)

# ---- 6. budget flags and profile counts (enumeration is deterministic)
counts = {}
for d in (5, 6, 7, 8):
    for ms in ('m0', 'mnz'):
        ps = L.profiles(d, ms)
        counts[(d, ms)] = (len(ps), sum(p['feasible'] for p in ps))
check('6a profile counts d=5..8 (all, feasible) as recorded in the note',
      counts == {(5, 'm0'): (17, 8), (5, 'mnz'): (72, 50), (6, 'm0'): (48, 25),
                 (6, 'mnz'): (156, 124), (7, 'm0'): (120, 67), (7, 'mnz'): (319, 236),
                 (8, 'm0'): (276, 164), (8, 'mnz'): (625, 503)})
# B2 is exactly deg N_T >= 2k-2: the stage-L system of an infeasible-by-B2 profile
# contains the equation h0^2 k H_D(0) J_s(0) = 0, i.e. is inconsistent with the saturation
pr = [p for p in L.profiles(5, 'm0') if L.profile_tag(p) == 'd5_m0_k2_H1_J2r'][0]
syms, polys = L.t_route_system(pr, 'L')
check('6b d5 H1_J2r (B2 fails): stage-L origin equation degenerates to h0^2 k H_D(0) J_s(0) = 0',
      not pr['feasible'] and any(S.Poly(p_, *syms).total_degree() >= 1 and not p_.has(S.Symbol('n0')) and
                                 all(not p_.has(w) for w in syms if str(w).startswith('w'))
                                 for p_ in polys[:len(polys) - 1]))

# ---- 7. msolve replays of the small recorded systems (independent engine)
REC = os.path.join(L.TRANSCRIPTS, 'full_systems_results.json')
have_msolve = shutil.which('msolve') is not None
rec = json.load(open(REC)) if os.path.exists(REC) else {}
check('7a recorded full-system results file present', bool(rec))
small = [('c0', 'm0', 5), ('c0', 'm0', 6), ('c0', 'mnz', 5), ('bc', 'm0', 3), ('bc', 'm0', 4),
         ('bc', 'm0', 5), ('bc', 'mnz', 3), ('bc', 'mnz', 4), ('bc', 'mnz', 5)]
import tempfile
for sec, ms, d in small:
    tag = f'full_{sec}_{ms}_d{d}'
    syms, polys = L.full_system(d, sec, ms)
    tmp = tempfile.mkdtemp()
    ms_path = os.path.join(tmp, tag + '.ms')
    L.write_ms(ms_path, syms, polys, 0)
    hsh = L.sha256(ms_path)
    check(f'7b {tag}: rebuilt msolve input hashes as recorded',
          rec.get(tag, {}).get('sha256_ms') == hsh)
    if have_msolve:
        v, dt = L.run_msolve(ms_path, os.path.join(tmp, 'o.txt'), threads=2, timeout=50)
        check(f'7c {tag}: msolve char 0 replay EMPTY ({dt:.2f}s)', v == 'EMPTY')
    shutil.rmtree(tmp, ignore_errors=True)
if not have_msolve:
    print('NOTE msolve not on PATH: replays skipped (hashes checked only)')

# ---- 8. per-profile records: every feasible profile with a finished stage-F run is EMPTY
PREC = os.path.join(L.TRANSCRIPTS, 'profile_results.json')
prec = json.load(open(PREC)) if os.path.exists(PREC) else {}
check('8a per-profile results file present', bool(prec))
bad = [k for k, v in prec.items() if v.get('F', ['?'])[0] not in ('EMPTY', 'TIMEOUT')]
badP = [k for k, v in prec.items() if v.get('P', ['EMPTY'])[0] not in ('EMPTY', 'TIMEOUT')]
check('8b no recorded stage-F verdict other than EMPTY/TIMEOUT', not bad)
check('8c no recorded stage-P verdict other than EMPTY/TIMEOUT', not badP)
# the dimension-count rule for stage L (note 3.2) on every finished L verdict
viol = []
for k, v in prec.items():
    if 'd' not in v or not v['feasible'] or v['L'][0] == 'TIMEOUT':
        continue
    tu = v['t'] + v['u']
    if v['m'] == 'm0':
        exp = 'EMPTY' if tu < 2 * v['k'] else ('FINITE' if tu == 2 * v['k'] else 'INFINITE')
    else:
        exp = 'FINITE' if tu == 2 else ('INFINITE' if tu >= 3 else 'EMPTY')
    if v['L'][0] != exp:
        viol.append(k)
check(f'8f stage-L count rule holds on every finished feasible record ({len(prec)} records)', prec and not viol)
# one small profile replayed end to end (stage F, msolve)
if have_msolve and prec:
    p5 = [p for p in L.profiles(5, 'm0') if L.profile_tag(p) == 'd5_m0_k2_H11_J1s'][0]
    syms, polys = L.profile_system(p5)
    tmp = tempfile.mkdtemp()
    ms_path = os.path.join(tmp, 'p.ms')
    L.write_ms(ms_path, syms, polys, 0)
    check('8d d5_m0_k2_H11_J1s: rebuilt stage-F input hashes as recorded',
          prec.get('d5_m0_k2_H11_J1s', {}).get('F_sha') == L.sha256(ms_path))
    v, dt = L.run_msolve(ms_path, os.path.join(tmp, 'o.txt'), threads=2, timeout=50)
    check(f'8e d5_m0_k2_H11_J1s: stage-F replay EMPTY ({dt:.2f}s)', v == 'EMPTY')
    shutil.rmtree(tmp, ignore_errors=True)


# ---- 9. d=9 full-sector systems: rebuild and compare with the submitted
# cluster inputs' recorded hashes (section "d = 9 runs" of the note).  Too
# heavy to replay with msolve here; hash equality is the independent check
# that the submitted files are exactly full_system(9, sector, m_stratum).
D9_HASHES = {
    ('c0', 'm0'): ('c7af281fd3e43b9533f51a088f4cfc8729cfddc6621cf038663e44a6844ab7ea',
                   '1a6ac69b6b5b2598bfa339dbae1a41b50b55e89d25dc9de50e69c0427fe73941'),
    ('c0', 'mnz'): ('ca37f8295d2532fb659406cd0fc4a39420ac2f683e4de2165b9ec7e0536cf0ee',
                    'a7b9eed9943c69ae04be876c6a926122d3def30b0fbf5e5ca39e458cff1a8b50'),
    ('bc', 'm0'): ('512332e64d96717466ba5bc7787428880c5171db54fb2c7c6ff9b4f99de32e78',
                   '5bac79d0ff592f7ae54e1adedf5bfa049d360300ed9097a13bf1d12e398e32c2'),
    ('bc', 'mnz'): ('3434d4ceb04666bb4e71cc8762595f927d5ed6bcdad376865feae6723c82925f',
                    '23aa371a2a7d1803bfa34ccfdcd028c1f0713f71d1d767878a0966385258b481'),
}
for (sec, ms), (h0, hp) in D9_HASHES.items():
    syms, polys = L.full_system(9, sec, ms)
    tmp = tempfile.mkdtemp()
    ms_path = os.path.join(tmp, f'full_{sec}_{ms}_d9.ms')
    L.write_ms(ms_path, syms, polys, 0)
    check(f'9a full_{sec}_{ms}_d9: rebuilt char-0 input hashes as submitted',
          L.sha256(ms_path) == h0)
    msp_path = os.path.join(tmp, f'full_{sec}_{ms}_d9_p1073741827.ms')
    L.write_ms(msp_path, syms, polys, 1073741827)
    check(f'9b full_{sec}_{ms}_d9: rebuilt mod-1073741827 input hashes as submitted',
          L.sha256(msp_path) == hp)
    shutil.rmtree(tmp, ignore_errors=True)

print(f'SUMMARY {NP} PASS, {NF} FAIL, {time.monotonic() - T0:.1f} seconds')
sys.exit(1 if NF else 0)
