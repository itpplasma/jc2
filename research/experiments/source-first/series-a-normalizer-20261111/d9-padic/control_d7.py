# Control at d = 7 against the exact msolve data: (a) the recovered characteristic polynomial of g_1 equals
# msolve's eliminant; (b) for every j the multiset of v_2(u_j) over all 264 solutions equals the per-orbit
# data of ../all-n-structure/padic_clusters_d7.log weighted by orbit size.
# usage: sage -python control_d7.py summary_d7_DIGITS.json charpoly_d7_g1_DIGITS.txt.gz msolve_dir
import sys, os, re, ast, gzip, json
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'all-n-structure'))
from padic_clusters import load
from sage.all import ZZ, QQ, PolynomialRing, lcm, gcd
here = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(sys.argv[1]))
Pz = PolynomialRing(ZZ, 'x')
G = Pz([ZZ(l) for l in gzip.open(sys.argv[2], 'rt').read().split()])
P, w, wp, names, prm = load(7, sys.argv[3])
den = lcm([c.denominator() for c in w.list()]); W = Pz(w * den); W = W // gcd(W.list())
if W.leading_coefficient() * G.leading_coefficient() < 0: W = -W
print('(a) g_1: recovered polynomial == msolve eliminant:', G == W, '(degree %d, %d digits)' % (G.degree(), max(len(str(abs(c))) for c in G.list())))
orbit = []
for line in open(os.path.join(here, '..', 'all-n-structure', 'padic_clusters_d7.log')):
    m = re.search(r"factor of degree (\d+) .*v\(u_j\) (\[[^\]]*\])", line)
    if m: orbit.append((int(m.group(1)), [QQ(s) for s in ast.literal_eval(m.group(2))]))
ok = True
for j in range(1, 8):
    exact = Counter()
    for size, vu in orbit: exact[vu[j - 1]] += size
    rec = Counter({QQ(a): b for a, b in S['u%d' % j]['radii']})
    ok &= exact == rec
    print('(b) u_%d: multiset of v_2 agrees: %s' % (j, exact == rec))
print('all controls pass:', ok and G == W)
