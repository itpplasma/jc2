"""Triage of the GGHV 2017a survivors with max degree in [125,150].

Sources (read from the local PDFs, see result.md):
  GGHV17a = Guccione, Guccione, Horruitiner, Valqui, arXiv:1708.07936v1: families pp. 25-26,
            list of the 34 pairs with max degree <= 150 in section 6, pp. 27-28;
            Algorithm 1 (possible last lower corners, PLLC) p. 3.
  GGV16   = arXiv:1605.09430v2: Proposition 3.26, Proposition 3.29, Remark 3.31 (pp. 15-17).
  GGV17   = J. Algebra 471 (2017), arXiv:1401.1784v3: Theorem 7.6 (q0 | d_i, d_j | D_j).
  GGHV22  = arXiv:2204.14178v1: section 3, the case (8,32).
Parts:
  (1) the 34 rows, degrees, gcd; the 10 rows below 125 must be GGHV22's 10 cases;
  (2) Orevkov's one-dicritical equations (8)-(16) (enumerator of the pole-count packet);
  (3) the vertical-first-edge shift test for the chains whose first edge has direction (1,0).
Exact integer and rational arithmetic only.
"""
import importlib.util, os, sys
from fractions import Fraction as Fr
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))

# (label, kind, A0, A1 (second corner as printed), A2 or None, (m,n)); kind: F = family row,
# L1/L2/L3 = complete chain of that length (section 6 tables).  Fractions a/l written exactly.
ROWS = [
 ('F1 (3,4)', 'F', (4, 12), (Fr(7, 4), 3), None, (3, 4)),
 ('F1 (5,7)', 'F', (4, 12), (Fr(7, 4), 3), None, (5, 7)),
 ('F2 (2,3)', 'F', (5, 20), (Fr(7, 5), 2), None, (2, 3)),
 ('F2 (3,5)', 'F', (5, 20), (Fr(7, 5), 2), None, (3, 5)),
 ('F3 (3,2)', 'F', (5, 20), (Fr(8, 5), 3), None, (3, 2)),
 ('F7 (2,7)', 'F', (6, 15), (Fr(7, 3), 4), None, (2, 7)),
 ('F8 (3,7)', 'F', (6, 15), (Fr(8, 3), 5), None, (3, 7)),
 ('F9 (2,3)', 'F', (7, 21), (Fr(11, 7), 2), None, (2, 3)),
 ('F9 (3,5)', 'F', (7, 21), (Fr(11, 7), 2), None, (3, 5)),
 ('F11 (2,5)', 'F', (7, 21), (Fr(13, 7), 3), None, (2, 5)),
 ('F17 (2,3)', 'F', (9, 24), (Fr(11, 3), 8), None, (2, 3)),
 ('F22 (2,3)', 'F', (8, 24), (Fr(14, 4), 6), (Fr(5, 4), 2), (2, 3)),
 ('F24 (3,4)', 'F', (8, 24), (Fr(14, 4), 6), (Fr(19, 8), 3), (3, 4)),
 ('L1 (7,35)', 'L1', (7, 35), (Fr(19, 7), 5), None, (2, 3)),
 ('L1 (7,42)', 'L1', (7, 42), (Fr(13, 7), 6), None, (3, 2)),
 ('L1 (7,42)', 'L1', (7, 42), (Fr(13, 7), 6), None, (2, 3)),
 ('L1 (8,28) (7/4,3)', 'L1', (8, 28), (Fr(7, 4), 3), None, (3, 4)),
 ('L1 (8,28) (11/4,7)', 'L1', (8, 28), (Fr(11, 4), 7), None, (3, 2)),
 ('L1 (9,36)', 'L1', (9, 36), (Fr(17, 9), 4), None, (3, 2)),
 ('L1 (9,36)', 'L1', (9, 36), (Fr(17, 9), 4), None, (2, 3)),
 ('L1 (11,33)', 'L1', (11, 33), (Fr(19, 4), 8), None, (2, 3)),   # A1 printed as 19/4
 ('L1 (12,33)', 'L1', (12, 33), (Fr(11, 3), 8), None, (2, 3)),
 ('L2 (8,32)', 'L2', (8, 32), (8, 28), (Fr(11, 4), 7), (3, 2)),
 ('L2 (8,40)', 'L2', (8, 40), (8, 28), (Fr(11, 4), 7), (3, 2)),
 ('L2 (9,27)', 'L2', (9, 27), (9, 24), (Fr(11, 3), 8), (2, 3)),
 ('L2 (9,36)', 'L2', (9, 36), (9, 24), (Fr(11, 3), 8), (2, 3)),
 ('L2 (10,40) a', 'L2', (10, 40), (Fr(16, 5), 6), (Fr(23, 10), 3), (3, 2)),
 ('L2 (10,40) b', 'L2', (10, 40), (Fr(18, 5), 8), (Fr(8, 5), 3), (3, 2)),
 ('L2 (12,30)', 'L2', (12, 30), (Fr(16, 3), 10), (Fr(11, 6), 3), (3, 2)),
 ('L2 (12,36) (12,33)', 'L2', (12, 36), (12, 33), (Fr(11, 3), 8), (2, 3)),
 ('L2 (12,36) (9,24)', 'L2', (12, 36), (9, 24), (Fr(11, 3), 8), (2, 3)),
 ('L2 (12,36) (21/4,9) (19/4,8)', 'L2', (12, 36), (Fr(21, 4), 9), (Fr(19, 4), 8), (2, 3)),
 ('L2 (12,36) (21/4,9) (12/4,5)', 'L2', (12, 36), (Fr(21, 4), 9), (Fr(12, 4), 5), (2, 3)),
 ('L3 (12,36) (12,30)', 'L3', (12, 36), (12, 30), (Fr(16, 3), 10), (3, 2)),
]


def degs(r):
    s = sum(r[2]); m, n = r[5]
    return (m * s, n * s)


def part1():
    print('(1) GGHV17a section 6: %d rows' % len(ROWS))
    assert len(ROWS) == 34
    low = [r for r in ROWS if max(degs(r)) < 125]
    print('rows with max < 125:', len(low), sorted({tuple(sorted(degs(r))) for r in low}))
    assert len(low) == 10          # GGHV22, section 2: "There are 10 cases"
    rng = [r for r in ROWS if 125 <= max(degs(r)) <= 150]
    print('rows with max in [125,150]:', len(rng), '(F11 (2,5) = (56,140) belongs to another front)')
    for r in rng:
        d = degs(r)
        print('  %-32s A0=%-8s gcd=%2d degrees=%s' % (r[0], r[2], gcd(*d), d))
    return rng


def part2(rng, NMAX=300):
    p = os.path.join(HERE, '..', 'orevkov-family-pole-count-20261110', 'family.py')
    sys.argv = ['family.py', '0']
    spec = importlib.util.spec_from_file_location('fam', p); fam = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(fam)
    except SystemExit:
        pass
    sols = [s for N in range(1, NMAX + 1) for s in fam.solutions(N)]
    print('\n(2) Orevkov (8)-(16): %d integer solutions with N <= %d' % (len(sols), NMAX))
    small = [s for s in sols if max(s['degP'], s['degQ']) <= 150]
    print('largest N with max degree <= 150:', max(s['N'] for s in small))
    keys = ['N', 'a', 'n', 'x', 'm', 'd1', 'd2', 'R1', 'S1', 'k0', 'k1', 'k2', 'D1', 'D2', 'Qt2']
    gg = {}
    for r in ROWS:
        gg.setdefault(frozenset(degs(r)), []).append(r[0])
    for s in sorted(small, key=lambda s: (max(s['degP'], s['degQ']), s['N'])):
        d = (s['degP'], s['degQ'])
        if max(d) < 125:
            continue
        shape = 'in builder shape' if (s['m'], s['d1'], s['d2'], s['S1'], s['k2']) == (1, 1, 1, 1, 1) else 'outside builder shape'
        print('  %-10s %s | %s | %s' % (d, ' '.join(f'{k}={s[k]}' for k in keys), shape,
                                       '; '.join(gg.get(frozenset(d), ['NOT IN GGHV LIST']))))
    alld = {frozenset((s['degP'], s['degQ'])) for s in sols}
    print('GGHV rows in [125,150] with no Orevkov solution of the same degrees:')
    for r in rng:
        if frozenset(degs(r)) not in alld:
            print('  ', r[0], degs(r))


# ---------- (3) PLLC (GGHV17a Algorithm 1) and the shift test ----------
def less(d1, d2):            # GGV order of directions: d1 < d2 iff d2 is counterclockwise of d1
    return d1[0] * d2[1] - d1[1] * d2[0] > 0


def pllc(xmax):
    PFL, out = [], set()
    for a in range(1, xmax + 1):
        for b in range(0, a):
            if b > (a - b - 1) ** 2:          # Remark 1.5 bound (GGV16 Prop. 3.26)
                continue
            if b == 0:
                PFL.append(((a, b), (0, -1))); out.add((a, b)); continue
            if a > 2 * b:
                PFL.append(((a, b), (1, -2))); out.add((a, b)); continue
            best = (1, -1)
            for (r, s), drs in PFL:
                if not (r < a and s < b and r - s < a - b):
                    continue
                N1, N2 = gcd(a - r, b - s), gcd(r, s)
                rho, sig = (b - s) // N1, (r - a) // N1
                val = rho * a + sig * b
                g = gcd(abs(rho + sig), abs(val))
                th = Fr(val, g)
                if less(drs, (rho, sig)) and less((rho, sig), best) and val >= rho and \
                        (th <= N1 or (th.denominator == 1 and N2 % th.numerator == 0)):
                    best = (rho, sig)
            if less(best, (1, -1)):
                PFL.append(((a, b), best)); out.add((a, b))
    return out


def partitions(n, mx=None):
    mx = n if mx is None else mx
    if n == 0:
        yield []
        return
    for k in range(min(n, mx), 0, -1):
        for p in partitions(n - k, k):
            yield [k] + p


def part3():
    PL = pllc(60)
    print('\n(3) PLLC up to x <= 60: %d points' % len(PL))
    for c in [(2, 1), (3, 2), (6, 3), (8, 4)]:
        print('  control GGV16 Rem. 3.31: %s in PLLC? %s' % (c, c in PL))
        assert c not in PL
    bad = [(p * n, p * (n - 1)) for n in range(2, 61) for p in range(1, 61) if p * n <= 60 and (p * n, p * (n - 1)) in PL]
    print('  control GGV16 Prop. 3.29 (no p(n,n-1) in PLLC):', 'ok' if not bad else bad)
    assert not bad
    listed = {(r[2], tuple(r[3]) if not isinstance(r[3][0], Fr) else r[3]) for r in ROWS}
    vert = [r for r in ROWS if r[3][0] == r[2][0] and not isinstance(r[3][0], Fr)]
    for r in vert:
        A0, A1, A2, mn = r[2], r[3], r[4], r[5]
        d = degs(r)
        # direction of the edge A1 -> A2 (A2 lies on the same (rho,sigma)-line, GGHV17a (2.5))
        dx, dy = Fr(A1[0]) - A2[0], Fr(A1[1]) - A2[1]
        rho, sig = Fr(dy), -dx
        den = gcd(rho.numerator * sig.denominator, sig.numerator * rho.denominator)
        l = rho.denominator * sig.denominator // gcd(rho.denominator, sig.denominator)
        rho, sig = int(rho * l), int(sig * l)
        gg = gcd(rho, abs(sig)); rho, sig = rho // gg, sig // gg
        if rho < 0:
            rho, sig = -rho, -sig
        vA1 = rho * A1[0] + sig * A1[1]
        q0 = Fr(rho + sig, vA1).denominator               # en(F0) = ((rho+sig)/v(A1)) A1, GGV17 Thm 7.6(3)
        D1 = gcd(gcd(A0[0], A0[1]), gcd(A1[0], A1[1]))      # GGV17 Thm 7.6(7): d | D
        print('\n  chain %s, degrees %s: first edge (1,0) from %s to %s; next edge direction (%d,%d), q0 = %d, D = %d'
              % (r[0], d, A0, A1, rho, sig, q0, D1))
        closed = True
        for dd in [x for x in range(1, D1 + 1) if D1 % x == 0 and x % q0 == 0]:   # Thm 7.6(8): q0 | d
            a1, b1 = A1[0] // dd, A1[1] // dd
            degr = (A0[1] - A1[1]) // dd
            print('    d = %d: R = x^%d y^%d r(y), deg r = %d' % (dd, a1, b1, degr))
            for part in partitions(degr):
                if gcd(gcd(a1, b1), gcd(*part) if len(part) > 1 else part[0]) > 1:
                    print('      roots %s: R is a proper power, contradicts maximality of d' % part)
                    continue
                verdicts = []
                for e in sorted(set(part)):
                    S = (A1[0], dd * e)                     # start of the (1,0)-edge after y -> y + root
                    if S[0] > S[1]:
                        v = 'below diagonal, in PLLC' if S in PL else 'below diagonal, NOT in PLLC -> excluded'
                        ok = S not in PL
                    elif S[0] == S[1]:
                        v, ok = 'on the diagonal -> not decided here', False
                    else:
                        ok = (A0, S) not in listed
                        v = 'above diagonal, chain (%s,%s) %s' % (A0, S, 'NOT listed -> excluded' if ok else 'listed')
                    verdicts.append((e, S, v, ok))
                kill = any(ok for _, _, _, ok in verdicts)
                closed &= kill
                print('      roots %-12s %s => %s' % (part, '; '.join('shift by mult-%d root: start %s, %s' % (e, S, v) for e, S, v, _ in verdicts),
                                                        'EXCLUDED' if kill else 'survives'))
        print('    chain verdict:', 'CLOSED' if closed else 'not closed by this test')




def control_orevkov():
    """Orevkov, jci-e.pdf p. 13: exactly four solutions with max(deg P, deg Q) < 100,
    the four difficult cases of Moh (Heitmann Cor. 2.26: (64,48), (75,50), (84,56), (99,66))."""
    p = os.path.join(HERE, '..', 'orevkov-family-pole-count-20261110', 'family.py')
    sys.argv = ['family.py', '0']
    spec = importlib.util.spec_from_file_location('fam', p); fam = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(fam)
    except SystemExit:
        pass
    sols = [s for N in range(1, 301) for s in fam.solutions(N)]
    below = sorted({(s['degP'], s['degQ']) for s in sols if max(s['degP'], s['degQ']) < 100})
    print('\n(4) control: enumerator solutions with max degree < 100:', below)
    alld = {frozenset((s['degP'], s['degQ'])) for s in sols}
    for d in [(64, 48), (75, 50), (84, 56), (99, 66)]:
        print('    Moh/Heitmann case %s produced by the enumerator (N <= 300)? %s' % (d, frozenset(d) in alld))


if __name__ == '__main__':
    rng = part1()
    part2(rng)
    part3()
    control_orevkov()
