# Rigorous modular decision for one n (see notes.md, section "Method").
# usage: python3 decide.py n p workdir [threads] [timeout_s] [only]   (only = aff or top runs one test)
# Runs two exact Groebner basis computations over GF(p) with msolve (F4, exact linear algebra):
#   aff: the conditions u_k(b, lam=1), 2n+2 <= k <= 4n+2      -> must be the unit ideal
#   top: their weighted leading forms u_k(b, lam=0)            -> must be zero-dimensional
# Both together show that GF(p)[b,lam]/(u_k(b,lam)) is finite-dimensional, which implies the same over QQ.
import sys, os, re, time, subprocess
from sage.all import GF, PolynomialRing
from common import conditions_beta
n = int(sys.argv[1]); p = int(sys.argv[2]); wd = sys.argv[3]
thr = sys.argv[4] if len(sys.argv) > 4 else '1'
tmo = int(sys.argv[5]) if len(sys.argv) > 5 else 570
only = sys.argv[6] if len(sys.argv) > 6 else None
assert p > 8 * n + 3
os.makedirs(wd, exist_ok=True)
CAP = '/home/ert/code/prompts/scripts/local-cap.sh'
F = GF(p)

def write(form):
    R, w, u, gens = conditions_beta(n, F, homog=False, lamval=(1 if form == 'aff' else 0))
    fn = os.path.join(wd, '%s_n%d_p%d.ms' % (form, n, p))
    with open(fn, 'w') as fh:
        fh.write(','.join(map(str, R.gens())) + '\n%d\n' % p)
        fh.write(',\n'.join(str(f).replace(' ', '') for f in gens) + '\n')
    return R, fn

def run(fn, g):
    out = fn[:-3] + '.out'
    if os.path.exists(out): os.remove(out)
    t0 = time.time()
    cmd = ['/usr/bin/time', '-f', 'maxrss_kB %M', 'timeout', str(tmo), CAP, '--mem', '15G', 'msolve', '-g', str(g), '-t', thr, '-f', fn, '-o', out]
    pr = subprocess.run(cmd, capture_output=True, text=True)
    dt = time.time() - t0
    m = re.search(r'maxrss_kB (\d+)', pr.stderr)
    rss = int(m.group(1)) / 1e6 if m else float('nan')
    return out, pr.returncode, dt, rss

res = {}; unit = None
if only != 'top':
  R, fn = write('aff')
  out, rc, dt, rss = run(fn, 2)
  if rc != 0 or not os.path.exists(out):
    res['aff'] = 'NOT DECIDED (exit code %d: timeout or memory limit) after %.0fs, %.1f GB' % (rc, dt, rss)
  else:
    body = [l.strip() for l in open(out) if not l.startswith('#') and l.strip()]
    unit = (body == ['[1]:'])
    res['aff'] = 'unit ideal: %s (%.1fs, %.2f GB)' % (unit, dt, rss)
  print('n=%d p=%d aff (lam=1, %d variables): %s' % (n, p, n, res['aff'])); sys.stdout.flush()
if only == 'aff': sys.exit(0)

R, fn = write('top')
out, rc, dt, rss = run(fn, 1)
zero = None
if rc != 0 or not os.path.exists(out):
    res['top'] = 'NOT DECIDED (exit code %d: timeout or memory limit) after %.0fs, %.1f GB' % (rc, dt, rss)
else:
    txt = ''.join(l for l in open(out) if not l.startswith('#'))
    txt = txt.strip().rstrip(':').strip().strip('[]')
    lms = [R(s.strip()) for s in txt.replace('\n', '').split(',') if s.strip()]
    pure = {}
    for m in lms:
        if len(m.variables()) == 1: pure[str(m.variables()[0])] = m.degree()
    zero = all(str(x) in pure for x in R.gens())
    vd = R.ideal(lms).vector_space_dimension() if zero else None
    res['top'] = 'zero-dimensional: %s, pure powers %s, vdim %s, %d leading monomials (%.1fs, %.2f GB)' % (zero, pure, vd, len(lms), dt, rss)
print('n=%d p=%d top (lam=0, %d variables): %s' % (n, p, n, res['top'])); sys.stdout.flush()
if only == 'top': sys.exit(0)
if unit and zero:
    print('n=%d p=%d VERDICT: no solution over C (rigorous: affine ideal is the unit ideal mod p and the leading forms have only the zero solution mod p)' % (n, p))
elif unit is False:
    print('n=%d p=%d VERDICT: affine system has solutions mod p; nothing follows over QQ from this prime' % (n, p))
else:
    print('n=%d p=%d VERDICT: undecided' % (n, p))
