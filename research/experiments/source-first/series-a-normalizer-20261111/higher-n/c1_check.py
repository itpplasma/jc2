# Equation (III) alone with the extra condition U - K = O(r^lo), lo = 2 or 3 (g_1 = 0, or g_1 = g_2 = 0):
# is the weighted-homogeneous ideal (u_k(g_lo..g_d, lam), d+1 <= k <= 2d) zero-dimensional over GF(p)?
# If yes, (III) has no polynomial solution of degree <= d with U - K = O(r^lo) over C (same argument as
# for the main system: semicontinuity of the Hilbert function of a homogeneous ideal).
# msolve (exact F4 over GF(p)); variables are written as x^w so that degrevlex acts as the weighted order.
# usage: python3 c1_check.py d lo p workdir [threads] [timeout_s]
import sys, os, re, time, subprocess
from sage.all import GF, PolynomialRing, binomial
from common import conditions_g
d = int(sys.argv[1]); lo = int(sys.argv[2]); p = int(sys.argv[3]); wd = sys.argv[4]
thr = sys.argv[5] if len(sys.argv) > 5 else '1'; tmo = int(sys.argv[6]) if len(sys.argv) > 6 else 570
assert p > 4 * d
os.makedirs(wd, exist_ok=True)
R, w, u, gens = conditions_g(d, GF(p), homog=True, lo=lo)
names = [str(v) for v in R.gens()]
def sub(f):
    return '+'.join('%d*%s' % (int(c), '*'.join('%s^%d' % (names[i], e[i] * w[i]) for i in range(len(names)) if e[i]) or '1') for e, c in f.dict().items())
fn = os.path.join(wd, 'c1_d%d_lo%d_p%d.ms' % (d, lo, p)); out = fn[:-3] + '.out'
open(fn, 'w').write(','.join(names) + '\n%d\n' % p + ',\n'.join(sub(f) for f in gens) + '\n')
if os.path.exists(out): os.remove(out)
t0 = time.time()
pr = subprocess.run(['/usr/bin/time', '-f', 'maxrss_kB %M', 'timeout', str(tmo), '/home/ert/code/prompts/scripts/local-cap.sh', '--mem', '15G',
                     'msolve', '-g', '1', '-t', thr, '-f', fn, '-o', out], capture_output=True, text=True)
dt = time.time() - t0
mm = re.search(r'maxrss_kB (\d+)', pr.stderr); rss = int(mm.group(1)) / 1e6 if mm else float('nan')
if pr.returncode != 0 or not os.path.exists(out):
    print('d=%d U-K=O(r^%d) p=%d: NOT DECIDED (exit code %d: timeout or memory limit) after %.0fs, %.2f GB' % (d, lo, p, pr.returncode, dt, rss)); sys.exit(0)
txt = ''.join(l for l in open(out) if not l.startswith('#')).strip().rstrip(':').strip().strip('[]')
pure = {}
for s in txt.replace('\n', '').split(','):
    s = s.strip()
    m = re.fullmatch(r'([a-z]+\d*)(?:\^(\d+))?', s)
    if m: pure[m.group(1)] = int(m.group(2) or 1)
zero = all(nm in pure for nm in names)
print('d=%d U-K=O(r^%d) p=%d: %d conditions in %d variables; zero-dimensional (only the zero solution): %s; pure powers in the leading ideal %s (%.1fs, %.2f GB)'
      % (d, lo, p, len(gens), len(names), zero, {nm: pure[nm] // w[i] for i, nm in enumerate(names) if nm in pure}, dt, rss))
