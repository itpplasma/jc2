#!/usr/bin/env python3
"""T10: uniform-n cube-face table for m=3 (control, no proof claimed).

Independent-oracle construction. P_n = [F^(n/3)]_+ is built AB INITIO from
the Laurent/binomial definition F^(n/3) = A^n (1+B/A^2+C/A^3)^(n/3), NOT
from the note's hand-derived closed forms for P4, P5 -- those are only used
below as a CROSS-CHECK (the def-based and closed-form routes must agree).
The (k,l) split (A^e B^k C^l, e=n-2k-3l) is exactly the finite binomial
producer of chart-system-m3-reduction.md; e>=0 terms are literal ring
polynomials, e<0 terms use the u=1/w Laurent expansion of A^(-|e|) tracked
as explicit (ring_element, power-of-r) pairs (the ONLY denominator that can
ever appear, since A's w^0-in-u coefficient is exactly r) and then reduced
by exact division -- a genuine, checked POLYNOMIALITY fact (descent-ring membership not checked; scoped at integration) for n=7, 8 that
was NOT previously verified in this repository.

PREDICTIONS (stated before running; see the note for the reasoning):
  (P1) compute_Pn(1) == A, compute_Pn(2) == A^2+2B/3 exactly (no residual
       1/r after exact-division reduction).
  (P2) compute_Pn(4), compute_Pn(5) agree exactly with the closed-form P4,
       P5 already used by controller-uniform/m3-weight-tables/auto_table_ring.py
       (an independent construction route, not a copy of it).
  (P3) compute_Pn(7), compute_Pn(8) come back with NO residual 1/r (full
       descent), matching the pattern of P4, P5 -- this is new evidence,
       not previously checked for n=7, 8.
  (P4) walking the 19 weights of m3-weighted-collapse-and-pole-endgame.md
       section 3 (in the stated order, using J(F, P_n+lower modes)+kappa(r+w)
       built fresh from the full 57-parameter form) forces the SAME SIX
       named coefficients v11, x9, z8, u7, y5, v10, IN THIS ORDER, for every
       n in {4,5,7,8}, then stops at a joint condition in w4, x8 for all
       four n (s-coordinate-reduction.md section 7 checked only n=4,5).
  (P5) the stopping equation at (4,3) has the shared shape
       w4*x8*(homogeneous in w4^2,x8) for n=4,5,7 (only the homogeneous
       factor's degree and coefficients change with n).
  (P6) eps=B/A^2+C/A^3 is O(w^-4) as a Laurent series in 1/w at fixed r,
       for ANY m=3 chart (deg_w B,C<=2 < deg_w A^2=6), independent of n and
       of the (a_w,b_w) grading -- this is the m=3 case of R1's claim in
       m3-weighted-collapse-and-pole-endgame.md, proved directly from the
       definitions (no computation).
  (P7) face(A) at grading (3,2) equals (up to the r^9 scale) exactly
       e - v^3, matching the note's stated root face at that row.

Runtime: default tier (n=4,5) under a minute. `--full` adds n=7,8 (all four
n together took about 110 s in development; well inside the 10-minute
second-tier budget) and is the one run once, by hand, before committing.
No Groebner basis, no msolve, no run over 60 s in the default tier.
"""
import sys
import time
import sympy as S
from sympy.polys.rings import ring

FULL = '--full' in sys.argv

# ---------------------------------------------------------------- ring setup
NAMES = ('r w a b d e f g h '
         + ' '.join(f'w{i}' for i in range(5)) + ' '
         + ' '.join(f'y{i}' for i in range(6)) + ' '
         + ' '.join(f'u{i}' for i in range(8)) + ' '
         + ' '.join(f'z{i}' for i in range(9)) + ' '
         + ' '.join(f'x{i}' for i in range(10)) + ' '
         + ' '.join(f'v{i}' for i in range(12)) + ' '
         + 'lambda7 lambda5 lambda4 lambda2 lambda1 kappa')
NAMES_LIST = NAMES.split()
R, *gens = ring(NAMES, S.QQ)
G = dict(zip(NAMES_LIST, gens))
rr, ww = G['r'], G['w']


def _polyr(prefix, deg):
    return sum((G[prefix + str(i)] * rr**i for i in range(deg + 1)), R.zero)


a, b, d, e, f, g, h = (G[x] for x in 'a b d e f g h'.split())
A2 = a * rr - 1
A1 = b * rr**2 + d * rr + a
A0 = e * rr**3 + f * rr**2 + g * rr + h
Wp, Yp, Up = _polyr('w', 4), _polyr('y', 5), _polyr('u', 7)
Zp, Xp, Vp = _polyr('z', 8), _polyr('x', 9), _polyr('v', 11)
Kp = rr * Yp - A2 * Wp
Lp = rr * Xp - A2 * Zp
A = -rr * ww**3 + A2 * ww**2 + A1 * ww + A0
B = rr * Wp * ww**2 + Kp * ww + Up
C = rr * Zp * ww**2 + Lp * ww + Vp
F = A**3 + A * B + C

# --------------------------------------------------- Laurent pairs (val=p/r^k)
Z0 = (R.zero, 0)
O0 = (R.one, 0)


def lnorm(x):
    return x if isinstance(x, tuple) else (x, 0)


def ladd(x, y):
    px, kx = lnorm(x); py, ky = lnorm(y)
    if kx < ky:
        px = px * rr**(ky - kx); kx = ky
    elif ky < kx:
        py = py * rr**(kx - ky)
    s = px + py
    return (s, kx) if s != 0 else Z0


def lneg(x):
    p, k = lnorm(x)
    return (-p, k)


def lmul(x, y):
    px, kx = lnorm(x); py, ky = lnorm(y)
    p = px * py
    return (p, kx + ky) if p != 0 else Z0


def series_mul(A_, B_, N):
    out = [Z0] * (N + 1)
    for i, ai0 in enumerate(A_[:N + 1]):
        ai = lnorm(ai0)
        if ai[0] == 0:
            continue
        for j, bj0 in enumerate(B_[:N - i + 1]):
            bj = lnorm(bj0)
            if bj[0] == 0:
                continue
            out[i + j] = ladd(out[i + j], lmul(ai, bj))
    return out


def series_inv(S_, N):
    """Invert a series with S_[0] exactly equal to r (the only base case ever
    needed: ahat's own u^0 coefficient)."""
    p0, k0 = lnorm(S_[0])
    assert p0 == rr and k0 == 0
    inv0 = (R.one, 1)
    T = [Z0] * (N + 1)
    T[0] = inv0
    for i in range(1, N + 1):
        acc = Z0
        for j in range(1, i + 1):
            sj = lnorm(S_[j]) if j < len(S_) else Z0
            if sj[0] == 0:
                continue
            acc = ladd(acc, lmul(sj, T[i - j]))
        T[i] = lneg(lmul(inv0, acc))
    return T


def series_pow_laurent(Base, exponent, N, inv_cache):
    if exponent == 0:
        return [O0] + [Z0] * N
    if exponent < 0:
        if 'inv' not in inv_cache:
            inv_cache['inv'] = series_inv(Base, inv_cache['maxN'])
        src = inv_cache['inv']
        exponent = -exponent
    else:
        src = Base
    result = [O0] + [Z0] * N
    base_pow = src[:N + 1] + [Z0] * max(0, N + 1 - len(src))
    ee = exponent
    first = True
    while ee > 0:
        if ee & 1:
            result = base_pow if first else series_mul(result, base_pow, N)
            first = False
        ee >>= 1
        if ee:
            base_pow = series_mul(base_pow, base_pow, N)
    return result


def _rmul(a_, b_, N):
    out = [R.zero] * (N + 1)
    for i, ai in enumerate(a_[:N + 1]):
        if ai == 0:
            continue
        for j, bi in enumerate(b_[:N - i + 1]):
            if bi == 0:
                continue
            out[i + j] += ai * bi
    return out


def poly_pow_ring(coeffs, p, cap):
    base = coeffs[:cap + 1] + [R.zero] * max(0, cap + 1 - len(coeffs))
    cur = [R.one] + [R.zero] * cap
    ee = p; first = True
    while ee > 0:
        if ee & 1:
            cur = base if first else _rmul(cur, base, cap)
            first = False
        ee >>= 1
        if ee:
            base = _rmul(base, base, cap)
    return cur


def reduce_by_r_power(p, k):
    if p == 0:
        return p
    out = {}
    for mono, coeff in p.terms():
        exr = mono[0]
        if exr < k:
            return None
        out[(exr - k,) + mono[1:]] = coeff
    return R.from_dict(out)


def wcoeff_full(poly, j):
    out = {}
    for mono, co in poly.terms():
        if mono[1] == j:
            out[(mono[0], 0) + mono[2:]] = co
    return R.from_dict(out) if out else R.zero


def compute_Pn(n):
    """P_n = [F^(n/3)]_+, ab initio, via the (k,l) finite binomial producer.
    Returns (dict{m: ring element with w-slot 0} = coeff of w^m, list of
    (k,l,j,denom) entries where an exact 1/r division failed -- expected
    empty for a genuine chart)."""
    ahat = [rr, -A2, -A1, -A0]
    Bhat = [rr * Wp, rr * Yp - A2 * Wp, Up]
    Chat = [rr * Zp, rr * Xp - A2 * Zp, Vp]
    Pn = {m: R.zero for m in range(3 * n + 1)}
    bad = []
    kmax, lmax = (3 * n) // 4, (3 * n) // 7
    inv_cache = {'maxN': 3 * n}
    for k in range(kmax + 1):
        Bk = poly_pow_ring(Bhat, k, 2 * k)
        for l in range(lmax + 1):
            if 4 * k + 7 * l > 3 * n:
                continue
            coef = S.binomial(S.Rational(n, 3), k + l) * S.binomial(k + l, k)
            if coef == 0:
                continue
            eint = n - 2 * k - 3 * l
            Cl = poly_pow_ring(Chat, l, 2 * l)
            BC = _rmul(Bk, Cl, 2 * (k + l))
            if eint >= 0:
                Ae = A**eint if eint > 0 else R.one
                term = Ae * B**k * C**l
                for m in range(0, 3 * eint + 2 * k + 2 * l + 1):
                    cm = wcoeff_full(term, m)
                    if cm != 0:
                        Pn[m] += R(coef) * cm
                continue
            absE = -eint
            M = 3 * n - 4 * k - 7 * l
            Ainv_pow = series_pow_laurent(ahat, -absE, M, inv_cache)
            BC_l = [(c, 0) for c in BC[:M + 1]] + [Z0] * max(0, M + 1 - len(BC))
            prod = series_mul(Ainv_pow, BC_l, M)
            sign = R.one if absE % 2 == 0 else -R.one
            base_w = 2 * (k + l) - 3 * absE
            for j in range(0, M + 1):
                mm = base_w - j
                if mm < 0:
                    continue
                p, dk = lnorm(prod[j])
                if p == 0:
                    continue
                if dk != 0:
                    p2 = reduce_by_r_power(p, dk)
                    if p2 is None:
                        bad.append((k, l, j, dk)); continue
                    p = p2
                Pn[mm] += R(coef) * sign * p
    return Pn, bad


def Pn_as_ring(Pn_dict):
    return sum((v * ww**m for m, v in Pn_dict.items() if v != 0), R.zero)


# ------------------------------------------------------------ (P1),(P2),(P3)
def cross_checks():
    ok = True
    Pn1, bad1 = compute_Pn(1)
    if Pn_as_ring(Pn1) != A or bad1:
        print('FAIL P1: compute_Pn(1) != A'); ok = False
    else:
        print('PASS P1: compute_Pn(1) == A exactly, no residual 1/r')

    Pn2, bad2 = compute_Pn(2)
    P2_closed = A * A + S.Rational(2, 3) * B
    if Pn_as_ring(Pn2) != P2_closed or bad2:
        print('FAIL P2: compute_Pn(2) != A^2+2B/3'); ok = False
    else:
        print('PASS P2: compute_Pn(2) == A^2+2B/3 exactly, no residual 1/r')

    Q = -rr * Wp * Zp * ww - Wp * Lp - Zp * Kp - A2 * Wp * Zp
    Rterm = rr * Wp**3
    P4_closed = (A**4 + S.Rational(4, 3) * (A * A * B + A * C)
                 + S.Rational(2, 9) * B * B + S.Rational(4, 9) * Q
                 - S.Rational(4, 81) * Rterm)
    Pn4, bad4 = compute_Pn(4)
    if Pn_as_ring(Pn4) != P4_closed or bad4:
        print('FAIL P4: compute_Pn(4) != note closed form'); ok = False
    else:
        print('PASS P4: compute_Pn(4) == note closed form exactly, no residual 1/r')

    qbb = -rr * Wp * Wp * ww - 2 * Wp * Kp - A2 * Wp * Wp
    sig = B * B - A * qbb
    w2c, w1c = wcoeff_full(sig, 2), wcoeff_full(sig, 1)
    ee = reduce_by_r_power(w2c, 1)
    if ee is None:
        print('FAIL P5 setup: [w^2](B^2-A qbb) not divisible by r'); ok = False
    else:
        q3 = B * qbb - rr * Wp * ee * ww - Wp * w1c - (Kp + A2 * Wp) * ee
        qcc = -rr * Zp * Zp * ww - 2 * Zp * Lp - A2 * Zp * Zp
        P5_closed = (A**5 + S.Rational(5, 3) * (A**3 * B + A * A * C)
                     + S.Rational(5, 9) * A * B * B + S.Rational(10, 9) * B * C
                     + S.Rational(5, 9) * qcc - S.Rational(5, 81) * q3
                     - S.Rational(5, 27) * rr * Wp * Wp * Zp)
        Pn5, bad5 = compute_Pn(5)
        if Pn_as_ring(Pn5) != P5_closed or bad5:
            print('FAIL P5: compute_Pn(5) != note closed form'); ok = False
        else:
            print('PASS P5: compute_Pn(5) == note closed form exactly, no residual 1/r')

    if FULL:
        for n in (7, 8):
            t0 = time.time()
            Pnn, badn = compute_Pn(n)
            nterms = sum(len(v) for v in Pnn.values())
            if badn:
                print(f'FAIL P{n}: {len(badn)} residual-1/r entries, e.g. {badn[:3]} '
                      '-- full descent NOT confirmed'); ok = False
            else:
                print(f'PASS P{n}: ab initio construction is a genuine polynomial '
                      f'(no residual 1/r), {nterms} ring terms, {time.time()-t0:.1f}s '
                      '-- NEW independent confirmation, not previously checked')
    else:
        print('(n=7,8 full-descent check skipped in the fast default tier; run --full)')
    return ok


# ----------------------------------------------------------------- (P4),(P5)
WEIGHTS = [(9, 8), (8, 7), (7, 6), (6, 5), (5, 4), (9, 7), (4, 3), (7, 5), (3, 2),
           (8, 5), (5, 3), (7, 4), (9, 5), (2, 1), (9, 4), (7, 3), (5, 2), (8, 3), (3, 1)]
MODES = {4: [1, 2], 5: [1, 2, 4], 7: [1, 2, 4, 5], 8: [1, 2, 4, 5, 7]}
LAM = {1: 'lambda1', 2: 'lambda2', 4: 'lambda4', 5: 'lambda5', 7: 'lambda7'}


def build_G(n, Pn_cache):
    Gp = Pn_as_ring(Pn_cache[n][0])
    for j in MODES[n]:
        Gp = Gp + G[LAM[j]] * Pn_as_ring(Pn_cache[j][0])
    return Gp


def top_slice(poly, aw, bw):
    best = None; terms = []
    for mono, co in poly.terms():
        wt = aw * mono[0] + bw * mono[1]
        if best is None or wt > best:
            best = wt; terms = [(mono, co)]
        elif wt == best:
            terms.append((mono, co))
    return best, terms


def conv(top1, top2):
    w1, t1 = top1; w2, t2 = top2
    out = {}
    for m1, c1 in t1:
        for m2, c2 in t2:
            key = (m1[0] + m2[0], m1[1] + m2[1])
            rest = tuple(x + y for x, y in zip(m1[2:], m2[2:]))
            out.setdefault(key, {})
            out[key][rest] = out[key].get(rest, 0) + c1 * c2
    return w1 + w2, out


def zero_out(poly, idxs):
    if not idxs:
        return poly
    d = {mono: co for mono, co in poly.terms() if all(mono[i] == 0 for i in idxs)}
    return R.from_dict(d) if d else R.zero


def walk(n, Pn_cache, weights=WEIGHTS):
    """Weight-by-weight top-face extraction, using additivity of weighted
    degree under multiplication (top of Fr*Gw = top(Fr)*top(Gw)) to avoid
    ever materializing the full Jacobian -- essential for n=7,8, where the
    naive product has 1e6+ terms. Cross-checked against the naive
    full-Jacobian computation for n=4,5 (exact match, see the note)."""
    t0 = time.time()
    Gp = build_G(n, Pn_cache)
    Fr, Fw = F.diff(rr), F.diff(ww)
    Gr, Gw = Gp.diff(rr), Gp.diff(ww)
    tbuild = time.time() - t0
    zeros = []
    log = []
    cache = {'zeros': None}

    def refresh():
        idxs = [NAMES_LIST.index(z) for z in zeros]
        cache['Frz'] = zero_out(Fr, idxs)
        cache['Fwz'] = zero_out(Fw, idxs)
        cache['Grz'] = zero_out(Gr, idxs)
        cache['Gwz'] = zero_out(Gw, idxs)
        cache['zeros'] = list(zeros)
    refresh()
    for (aw, bw) in weights:
        if cache['zeros'] != zeros:
            refresh()
        Frz, Fwz, Grz, Gwz = cache['Frz'], cache['Fwz'], cache['Grz'], cache['Gwz']
        wA, dA = conv(top_slice(Frz, aw, bw), top_slice(Gwz, aw, bw))
        wB, dB = conv(top_slice(Fwz, aw, bw), top_slice(Grz, aw, bw))
        if wA > wB:
            combo, wt = dA, wA
        elif wB > wA:
            combo = {k: {kk: -vv for kk, vv in v.items()} for k, v in dB.items()}
            wt = wB
        else:
            wt = wA; combo = {}
            for k in set(dA) | set(dB):
                da, db = dA.get(k, {}), dB.get(k, {})
                dd = {}
                for rk in set(da) | set(db):
                    val = da.get(rk, 0) - db.get(rk, 0)
                    if val != 0:
                        dd[rk] = val
                if dd:
                    combo[k] = dd
        if not combo or wt <= max(aw, bw):
            log.append((aw, bw, 'below source weight or empty')); continue
        forced = None; chosen = None
        for (i, j), restdict in combo.items():
            p = R.from_dict({(0, 0) + rk: v for rk, v in restdict.items()})
            if p == 0:
                continue
            ex = p.as_expr()
            fl = S.factor_list(ex)[1]
            chosen = (i, j, ex)
            if len(fl) == 1 and fl[0][0].is_Symbol:
                forced = str(fl[0][0]); break
        if forced:
            log.append((aw, bw, f'wt {wt} r^{chosen[0]}w^{chosen[1]}: forces {forced}=0'))
            zeros.append(forced)
        elif chosen:
            log.append((aw, bw, f'wt {wt} r^{chosen[0]}w^{chosen[1]} STOP: '
                                 f'{str(S.factor(chosen[2]))[:160]}'))
        else:
            log.append((aw, bw, f'wt {wt}: top terms cancel (not probed further)'))
    return {'zeros': zeros, 'log': log, 'tbuild': tbuild, 'ttotal': time.time() - t0}


EXPECTED_SIX = ['v11', 'x9', 'z8', 'u7', 'y5', 'v10']


def table_checks(ns):
    ok = True
    Pn_cache = {}
    needed = sorted(set(j for n in ns for j in MODES.get(n, []) + [n]))
    for j in needed:
        Pn_cache[j] = compute_Pn(j)
    for n in ns:
        res = walk(n, Pn_cache)
        print(f'\n--- n={n} (build {res["tbuild"]:.1f}s, total {res["ttotal"]:.1f}s) ---')
        for aw, bw, msg in res['log']:
            print(f'  ({aw},{bw}): {msg}')
        if res['zeros'] == EXPECTED_SIX:
            print(f'PASS n={n}: forces exactly {EXPECTED_SIX} in this order (uniform cube cut)')
        else:
            print(f'FAIL n={n}: forced {res["zeros"]}, expected {EXPECTED_SIX}')
            ok = False
    return ok


# ------------------------------------------------------------------- (P6),(P7)
def face_A(aw, bw):
    return top_slice(A, aw, bw)


def kside_checks():
    ok = True
    # (P7): face(A) at (3,2) is e - v^3 up to the r^9 scale, i.e. the two
    # surviving monomials are r^3 (coeff e-slot) and r^1 w^3 (coeff -1), and
    # NO other monomial of A ties at that weight.
    wt, terms = face_A(3, 2)
    is_e_v3 = (wt == 9 and len(terms) == 2
               and any(m[0] == 3 and m[1] == 0 and m[NAMES_LIST.index('e')] == 1 and co == 1 for m, co in terms)
               and any(m[0] == 1 and m[1] == 3 and co == -1 for m, co in terms))
    if is_e_v3:
        print('PASS P7: face(A) at grading (3,2) is exactly e*r^3 - r*w^3 = r^3*(e - v^3), '
              'v=w/r^(2/3) -- matches the note\'s stated squarefree cubic root face')
    else:
        print(f'FAIL P7: face(A) at (3,2) is {terms} at weight {wt}, expected {{e*r^3, -r*w^3}}')
        ok = False

    # (P6): eps=B/A^2+C/A^3 = O(w^-4) at fixed r -- a direct consequence of
    # deg_w B, deg_w C <= 2 < deg_w A^2 = 6 (checked on the actual A,B,C, not
    # merely asserted): the top weight of B under a PURE-w grading (0,1)
    # must be <= 2 below that of A^2's 6, i.e. no term of B has w-degree > 2.
    maxdegB = max(mono[1] for mono, _ in B.terms())
    maxdegC = max(mono[1] for mono, _ in C.terms())
    maxdegA = max(mono[1] for mono, _ in A.terms())
    if maxdegB <= 2 and maxdegC <= 2 and maxdegA == 3:
        print(f'PASS P6: deg_w(A)={maxdegA}, deg_w(B)={maxdegB}, deg_w(C)={maxdegC} '
              '=> B/A^2, C/A^3 = O(w^-4), O(w^-7): eps is O(w^-4) for every m=3 '
              'chart, independent of n and of the (a_w,b_w) grading (R1 for m=3, proved)')
    else:
        print('FAIL P6: unexpected degree pattern in A,B,C'); ok = False

    # Honest corroborating computation, NOT claimed as a proof of a uniform
    # margin: individual terms of P_n (not just the naive A^n) can exceed the
    # naive weight n*D under a LOW-b_w grading, because B,C's own high
    # r-degree freedom (deg<=7,11) outweighs their low w-degree there. Shown
    # at (3,2), n=4 (D=9, naive top=36):
    def topwt(poly, aw, bw):
        return max(aw * mono[0] + bw * mono[1] for mono, _ in poly.terms())
    wA4, wA2B, wAC, wBB = (topwt(A**4, 3, 2), topwt(A * A * B, 3, 2),
                           topwt(A * C, 3, 2), topwt(B * B, 3, 2))
    print(f'  cross-term weights at (3,2): wt(A^4)={wA4} (naive top), '
          f'wt(A^2 B)={wA2B}, wt(A C)={wAC}, wt(B^2)={wBB}')
    if not (wA2B > wA4 and wAC > wA4):
        print('  NOTE: expected the B,C cross-terms to exceed the naive A^n weight '
              'here; margin picture needs revision (see note, "K-side", first gap)')
    return ok


def main():
    print('=== cross-checks: ab initio P_n vs closed forms, full descent for n=7,8 ===')
    ok = cross_checks()
    print('\n=== K-side: face(A) example and the eps=O(w^-4) lemma for m=3 ===')
    ok = kside_checks() and ok
    ns = (4, 5) if not FULL else (4, 5, 7, 8)
    print(f'\n=== cube-face table, n in {ns} ===')
    ok = table_checks(ns) and ok
    print('\n' + ('ALL PASS' if ok else 'SOME FAILED'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
