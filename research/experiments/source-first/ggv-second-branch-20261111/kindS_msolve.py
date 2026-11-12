# Chart mu1 = 1 (or mu2 = 1 with extra variable) of the kind-S conditions modulo a prime with msolve (F4):
# a Groebner basis {1} means: no solution with mu1 != 0 over the algebraic closure of GF(p) (evidence only for QQ).
# usage: python3 kindS_msolve.py n prime timeout
import sys, subprocess, time, os, tempfile, re
from kindS_conditions import conditions
n = int(sys.argv[1]); p = int(sys.argv[2]); tmo = sys.argv[3]
S, names, wts, a, conds = conditions(n)
rest = [v for v in names if v != 'mu1']
polys = []
for f in conds:
    g = (f * f.denominator()).subs({S.gens_dict()['mu1']: 1})
    polys.append(str(g).replace(' ', ''))
d = tempfile.mkdtemp(dir=os.environ.get('SCR', '.'))
inp = os.path.join(d, 'in.ms'); out = os.path.join(d, 'out.ms')
open(inp, 'w').write(','.join(rest) + '\n%d\n' % p + ',\n'.join(polys) + '\n')
t0 = time.time()
pr = subprocess.run(['timeout', tmo, 'msolve', '-g', '2', '-t', '8', '-f', inp, '-o', out], capture_output=True, text=True)
res = open(out).read().strip() if os.path.exists(out) else ''
body = ''.join(l for l in res.splitlines() if not l.startswith('#')).replace(' ', '')
m = re.search(r'length of basis:\s*(\d+)', res)
unit = body in ('[1]:', '[1]', '[1]:\n')
print('n=%d chart mu1=1 over GF(%d) [evidence only], msolve: basis length %s, %s (exit %d, %.1fs)' % (n, p,
      m.group(1) if m else '?', 'basis = [1]: no solution with mu1 != 0' if unit else ('NOT unit: ' + body[:200] if body else 'no result (timeout)'),
      pr.returncode, time.time() - t0), flush=True)
