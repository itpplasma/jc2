#!/usr/bin/env python3
"""Independent exact filter of the printed GGHV17 section 6 rows.

This is a literal transcription of the 13 family instances and 21 complete
chains printed on pp.27-28, followed by integer/rational arithmetic using only
the Python standard library.  It does not reimplement Algorithm 8/9 or certify
the paper's claim that its printed tables are complete.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, lcm


# Each section-6 family instance: (family, initial corner, m, n, printed max degree).
FAMILY_ROWS = [
    ("F1", (4, 12), 3, 4, 64),
    ("F1", (4, 12), 5, 7, 112),
    ("F2", (5, 20), 2, 3, 75),
    ("F2", (5, 20), 3, 5, 125),
    ("F3", (5, 20), 3, 2, 75),
    ("F7", (6, 15), 2, 7, 147),
    ("F8", (6, 15), 3, 7, 147),
    ("F9", (7, 21), 2, 3, 84),
    ("F9", (7, 21), 3, 5, 140),
    ("F11", (7, 21), 2, 5, 140),
    ("F17", (9, 24), 2, 3, 99),
    ("F22", (8, 24), 2, 3, 96),
    ("F24", (8, 24), 3, 4, 128),
]


def point(x, y):
    return (F(str(x)), F(str(y)))


# Each complete chain: (A0, later corners, (m,n), printed maximum degree).
# The rows are kept in their printed order within the length-1, length-2, and
# length-3 tables.  No author's edges.py/cells.py data are read.
CHAIN_ROWS = [
    ((7, 35), (point("19/7", 5),), (2, 3), 126),
    ((7, 42), (point("13/7", 6),), (3, 2), 147),
    ((7, 42), (point("13/7", 6),), (2, 3), 147),
    ((8, 28), (point("7/4", 3),), (3, 4), 144),
    ((8, 28), (point("11/4", 7),), (3, 2), 108),
    ((9, 36), (point("17/9", 4),), (3, 2), 135),
    ((9, 36), (point("17/9", 4),), (2, 3), 135),
    ((11, 33), (point("19/4", 8),), (2, 3), 132),
    ((12, 33), (point("11/3", 8),), (2, 3), 135),
    ((8, 32), (point(8, 28), point("11/4", 7)), (3, 2), 120),
    ((8, 40), (point(8, 28), point("11/4", 7)), (3, 2), 144),
    ((9, 27), (point(9, 24), point("11/3", 8)), (2, 3), 108),
    ((9, 36), (point(9, 24), point("11/3", 8)), (2, 3), 135),
    ((10, 40), (point("16/5", 6), point("23/10", 3)), (3, 2), 150),
    ((10, 40), (point("18/5", 8), point("8/5", 3)), (3, 2), 150),
    ((12, 30), (point("16/3", 10), point("11/6", 3)), (3, 2), 126),
    ((12, 36), (point(12, 33), point("11/3", 8)), (2, 3), 144),
    ((12, 36), (point(9, 24), point("11/3", 8)), (2, 3), 144),
    ((12, 36), (point("21/4", 9), point("19/4", 8)), (2, 3), 144),
    ((12, 36), (point("21/4", 9), point("12/4", 5)), (2, 3), 144),
    ((12, 36), (point(12, 30), point("16/3", 10), point("11/6", 3)), (3, 2), 144),
]
assert len(FAMILY_ROWS) == 13
assert len(CHAIN_ROWS) == 21
assert [sum(len(rest) == n for _, rest, _, _ in CHAIN_ROWS) for n in (1, 2, 3)] == [9, 11, 1]


def verify_degree(corner, m, n, reported):
    total = sum(corner)
    assert max(m, n) * total == reported, (corner, m, n, reported)


for family, a0, m, n, maximum in FAMILY_ROWS:
    verify_degree(a0, m, n, maximum)
for a0, rest, (m, n), maximum in CHAIN_ROWS:
    verify_degree(a0, m, n, maximum)

ratio23 = {(2, 3), (3, 2)}
family_hits = [(fam, a0, (m, n), sum(a0))
               for fam, a0, m, n, _ in FAMILY_ROWS if (m, n) in ratio23]
chain_hits = [(a0, rest, (m, n), sum(a0))
              for a0, rest, (m, n), _ in CHAIN_ROWS if (m, n) in ratio23]

raw = defaultdict(set)
for _, a0, _, g0 in family_hits:
    raw[g0].add(a0)
for a0, _, _, g0 in chain_hits:
    raw[g0].add(a0)

expected = {
    25: {(5, 20)}, 28: {(7, 21)}, 32: {(8, 24)}, 33: {(9, 24)},
    36: {(8, 28), (9, 27)}, 40: {(8, 32)},
    42: {(7, 35), (12, 30)}, 44: {(11, 33)},
    45: {(9, 36), (12, 33)}, 48: {(8, 40), (12, 36)},
    49: {(7, 42)}, 50: {(10, 40)},
}
assert dict(raw) == expected, (dict(raw), expected)

print("family ratio-2:3/3:2 instances:")
for row in family_hits:
    print(" ", row)
print("raw ratio-2:3/3:2 initial corners by G0:")
for g0, corners in sorted(raw.items()):
    label = "inside d=24 bound" if g0 <= 49 else "outside d=24 bound"
    print(f"  {g0}: {sorted(corners)} ({label})")

# The chart transport inputs are reviewed theorems, not outputs of this oracle.
# Recheck their exact d=24 arithmetic after importing them:
g, Gmax = 12, 49
assert min(raw) == 25 > g
corner12 = sorted(a0 for corners in raw.values() for a0 in corners
                  if sum(a0) <= Gmax and g in a0)
assert corner12 == [(12, 30), (12, 33), (12, 36)]
assert all(b != g for corners in raw.values() for a, b in corners if a + b <= Gmax)

cells_by_corner = defaultdict(list)
for a0, rest, (m, n), maximum in CHAIN_ROWS:
    if (m, n) in ratio23 and a0 in corner12:
        cells_by_corner[a0].append((rest, (m, n), maximum))
assert [len(cells_by_corner[a0]) for a0 in corner12] == [1, 1, 5]
assert [len(cells_by_corner[(12, 36)][i][0]) for i in range(5)] == [2, 2, 2, 2, 3]


def first_normal(a0, a1):
    dx, dy = a0[0] - a1[0], a0[1] - a1[1]
    den = lcm(dx.denominator, dy.denominator)
    rx, sy = int(dy * den), int(-dx * den)
    common = gcd(abs(rx), abs(sy))
    rx, sy = rx // common, sy // common
    if rx < 0:
        rx, sy = -rx, -sy
    return (rx, sy)


print("d=24 chart-filter survivors; first normal computed by exact orthogonality:")
index48 = 0
for a0, rest, (m, n), maximum in CHAIN_ROWS:
    if (m, n) not in ratio23 or a0 not in corner12:
        continue
    if a0 == (12, 30):
        name = "C42"
    elif a0 == (12, 33):
        name = "C45"
    else:
        name = f"C48{'abcde'[index48]}"
        index48 += 1
    normal = first_normal(point(*a0), rest[0])
    a1den = lcm(rest[0][0].denominator, rest[0][1].denominator)
    print(f"  {name}: G0={sum(a0)}, A0={a0}, chain={rest}, (m,n)={(m, n)}, "
          f"length={len(rest)}, first_normal={normal}, den(A1)={a1den}, maxdeg={maximum}")
assert index48 == 5

# For a=12, b>=30, positive M,N and 12*M+b*N<=49 force M=N=1.
for a0 in corner12:
    a, b = a0
    solutions = [(M, N, a * M + b * N)
                 for M in range(1, Gmax // a + 1)
                 for N in range(1, Gmax // b + 1)
                 if a * M + b * N <= Gmax]
    assert solutions == [(1, 1, a + b)], (a0, solutions)
    print(f"  transport {a0}: (M,N,G)={solutions[0]}")

print("PASS: exact table filtering and d=24 transport arithmetic")
