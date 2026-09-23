"""Reviewer oracle (Opus, fresh). Different code path from engine1/engine2:
(1) regex-parse EVERY integer pair and every family (m,n) formula from the
    extracted [ALG] text (no hand transcription, no awk first-pair rule);
(2) REVERSE scan: from each table row (A0,(m,n)) solve for chart (d,G)
    instead of scanning (d,G) forward;
(3) random-rational check of the chart top-form lemma (a) at d=10."""
import re, random, sys
from fractions import Fraction as Fr
T5 = open('../alg-sec5-pp24-25.txt').read(); T6 = open('../alg-sec6-pp26-29.txt').read()
PAIR = re.compile(r'\(\s*(\d+)\s*,\s*(\d+)\s*\)')
allpairs = {(int(a), int(b)) for a, b in PAIR.findall(T5 + T6)}
for A in [(5, 13), (5, 15), (5, 16)]:
    print('d=10 A0', A, 'occurs anywhere in sec5/sec6 text:', A in allpairs)
# sec5 family rows: "F<k> (a, b) ... <k> <m-expr> <n-expr>" ; expr like "2j + 3" or "j+2"
EX = r'(\d*)j\s*\+\s*(\d+)'
fam = {}
for line in T5.splitlines():
    s = line.strip()
    mm = re.match(r'F(\d+)\s+\(\s*(\d+)\s*,\s*(\d+)\s*\)', s)
    ex = re.findall(EX, s)
    if mm and len(ex) >= 2:
        (a1, b1), (a2, b2) = ex[-2], ex[-1]
        fam[int(mm.group(1))] = ((int(mm.group(2)), int(mm.group(3))),
                                 (int(a1 or 1), int(b1)), (int(a2 or 1), int(b2)))
print('sec5 families parsed:', len(fam))
rows = []  # (A0, set{m,n}, source)
for k, (A, (p, q), (r, s)) in sorted(fam.items()):
    for j in range(0, 40):
        rows.append((A, frozenset({p*j+q, r*j+s}), f'F{k} j={j}'))
# sec6 chain rows: lines starting with a pair and containing "(m,n) maxdeg" at end
n6 = 0
for line in T6.splitlines():
    s = line.strip()
    if re.match(r'\(\s*\d+\s*,\s*\d+\s*\)', s):
        ps = PAIR.findall(s); md = re.findall(r'(\d+)\s*$', s)
        if md and len(ps) >= 2:
            A = tuple(map(int, ps[0])); mn = tuple(map(int, ps[-1]))
            n6 += 1; rows.append((A, frozenset(mn), f'sec6 row maxdeg {md[0]}'))
print('sec6 chain rows parsed:', n6)
hits = set()
for A, mn, src in rows:
    a, b = A; d, G = 2*a, a+b
    if mn == frozenset({2, 3}) and 2*d-2 <= G <= 2*d+1 and 16 <= G <= 50:
        hits.add((d, G, A, src.split(' j=')[0] if src.startswith('F') else 'sec6'))
for h in sorted(hits): print('reverse-scan survivor', h)
# d=10 cells directly
for G in (18, 20, 21):
    A = (5, G-5)
    print('d=10 G=%d A0=%s rows with this A0: %s' % (G, A, [s for B, _, s in rows if B == A]))
# (3) top-form lemma check at d=10, exact rationals, random Laurent b_j with t_j<=min(2,36-4j)
def mul(P, Q):
    R = {}
    for (i, j), c in P.items():
        for (k, l), e in Q.items(): R[(i+k, j+l)] = R.get((i+k, j+l), 0) + c*e
    return {m: c for m, c in R.items() if c}
random.seed(7); bad = 0
for trial in range(20):
    beta = {(e-2, 0): Fr(random.randint(-9, 9), random.randint(1, 9)) for e in range(5)}
    L = dict(beta); L[(3, 1)] = L.get((3, 1), 0) + 1          # f^3 u + f^-2 beta(f)
    P = {}; Lp = {(0, 0): Fr(1)}
    for j in range(11):
        t = min(2, 36-4*j)
        b = {(e, 0): Fr(random.randint(1, 9), random.randint(1, 9)) for e in range(t-3, t+1)}
        for m, c in mul(b, Lp).items(): P[m] = P.get(m, 0) + c
        Lp = mul(Lp, L)
    P = {m: c for m, c in P.items() if c}
    top = max(i+j for (i, j) in P); topu = sorted(j for (i, j) in P if i+j == top)
    if top != 36 or topu != [9, 10]: bad += 1
print('top-form lemma random trials: top degree 36 with u-exponents {9,10} in 20/20:', bad == 0)
