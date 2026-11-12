"""Independent transcription of GGHV17a (arXiv:1708.07936v1) section 6, pp. 27-28, and of the
family table p. 25 (m = r + s j, n = t + u j); recount of claim C1. Does not import triage.py.
Each row: (table, A0, rest of chain as printed, (m,n), printed max degree)."""
from fractions import Fraction as F
from math import gcd

FAMILY_TABLE = {  # p. 25: family -> (A0, m(j), n(j))
    'F1': ((4, 12), lambda j: 2 * j + 3, lambda j: 3 * j + 4),
    'F2': ((5, 20), lambda j: j + 2, lambda j: 2 * j + 3),
    'F3': ((5, 20), lambda j: 4 * j + 3, lambda j: 3 * j + 2),
    'F7': ((6, 15), lambda j: j + 2, lambda j: 4 * j + 7),
    'F8': ((6, 15), lambda j: 2 * j + 3, lambda j: 5 * j + 7),
    'F9': ((7, 21), lambda j: j + 2, lambda j: 2 * j + 3),
    'F11': ((7, 21), lambda j: j + 2, lambda j: 3 * j + 5),
    'F17': ((9, 24), lambda j: 5 * j + 2, lambda j: 8 * j + 3),
    'F22': ((8, 24), lambda j: j + 2, lambda j: 2 * j + 3),
    'F24': ((8, 24), lambda j: 2 * j + 3, lambda j: 3 * j + 4),
}
# p. 27 first table: family, (m,n), printed max degree
FAM_ROWS = [('F1', (3, 4), 64), ('F1', (5, 7), 112), ('F2', (2, 3), 75), ('F2', (3, 5), 125),
            ('F3', (3, 2), 75), ('F7', (2, 7), 147), ('F8', (3, 7), 147), ('F9', (2, 3), 84),
            ('F9', (3, 5), 140), ('F11', (2, 5), 140), ('F17', (2, 3), 99), ('F22', (2, 3), 96),
            ('F24', (3, 4), 128)]
L1 = [((7, 35), [(F(19, 7), 5)], (2, 3), 126), ((7, 42), [(F(13, 7), 6)], (3, 2), 147),
      ((7, 42), [(F(13, 7), 6)], (2, 3), 147), ((8, 28), [(F(7, 4), 3)], (3, 4), 144),
      ((8, 28), [(F(11, 4), 7)], (3, 2), 108), ((9, 36), [(F(17, 9), 4)], (3, 2), 135),
      ((9, 36), [(F(17, 9), 4)], (2, 3), 135), ((11, 33), [(F(19, 4), 8)], (2, 3), 132),
      ((12, 33), [(F(11, 3), 8)], (2, 3), 135)]
L2 = [((8, 32), [(8, 28), (F(11, 4), 7)], (3, 2), 120), ((8, 40), [(8, 28), (F(11, 4), 7)], (3, 2), 144),
      ((9, 27), [(9, 24), (F(11, 3), 8)], (2, 3), 108), ((9, 36), [(9, 24), (F(11, 3), 8)], (2, 3), 135),
      ((10, 40), [(F(16, 5), 6), (F(23, 10), 3)], (3, 2), 150),
      ((10, 40), [(F(18, 5), 8), (F(8, 5), 3)], (3, 2), 150),
      ((12, 30), [(F(16, 3), 10), (F(11, 6), 3)], (3, 2), 126),
      ((12, 36), [(12, 33), (F(11, 3), 8)], (2, 3), 144), ((12, 36), [(9, 24), (F(11, 3), 8)], (2, 3), 144),
      ((12, 36), [(F(21, 4), 9), (F(19, 4), 8)], (2, 3), 144),
      ((12, 36), [(F(21, 4), 9), (F(12, 4), 5)], (2, 3), 144)]
L3 = [((12, 36), [(12, 30), (F(16, 3), 10), (F(11, 6), 3)], (3, 2), 144)]


def degs(A0, mn):
    s = A0[0] + A0[1]
    return (mn[0] * s, mn[1] * s)


rows = []
for fam, mn, pmax in FAM_ROWS:
    A0, mf, nf = FAMILY_TABLE[fam]
    js = [j for j in range(0, 20) if (mf(j), nf(j)) == mn]
    assert len(js) == 1, (fam, mn)
    rows.append(('fam', fam, A0, mn, pmax, js[0]))
for tab, L in (('L1', L1), ('L2', L2), ('L3', L3)):
    for A0, rest, mn, pmax in L:
        rows.append((tab, str(rest), A0, mn, pmax, None))

print('rows transcribed:', len(rows))
for r in rows:
    d = degs(r[2], r[3])
    assert max(d) == r[4], ('printed max degree mismatch', r, d)
print('all printed max degrees reproduced from (m,n)(a+b)')
low = [r for r in rows if max(degs(r[2], r[3])) < 125]
mid = [r for r in rows if 125 <= max(degs(r[2], r[3])) <= 150]
print('max < 125:', len(low), sorted(degs(r[2], r[3]) for r in low))
print('max in [125,150]:', len(mid))
from collections import Counter
print('  by table:', dict(Counter(r[0] for r in mid)))
mid23 = [r for r in mid if not (r[1] == 'F11')]
pairs = sorted({tuple(sorted(degs(r[2], r[3]))) for r in mid23})
print('without F11: %d rows, %d unordered degree pairs: %s' % (len(mid23), len(pairs), pairs))
gs = sorted({gcd(*degs(r[2], r[3])) for r in mid23})
print('gcds:', gs)


def isprime(n):
    return n > 1 and all(n % p for p in range(2, int(n ** 0.5) + 1))


print('any gcd prime:', any(isprime(g) for g in gs), '; any gcd = 2p:', any(g % 2 == 0 and isprime(g // 2) for g in gs))
print('family j-values used:', [(r[1], r[3], 'j=%d' % r[5]) for r in rows if r[0] == 'fam'])
# GGHV22 section 2 table (arXiv:2204.14178v1 p. 3): A0, (m,n), max degree
GGHV22 = sorted([((4, 12), (3, 4), 64), ((4, 12), (5, 7), 112), ((5, 20), (2, 3), 75), ((5, 20), (3, 2), 75),
                 ((7, 21), (2, 3), 84), ((8, 24), (2, 3), 96), ((8, 28), (3, 2), 108), ((8, 32), (3, 2), 120),
                 ((9, 24), (2, 3), 99), ((9, 27), (2, 3), 108)])
print('rows below 125 coincide with GGHV22 table (A0,(m,n),max):',
      sorted((r[2], r[3], r[4]) for r in low) == GGHV22)
