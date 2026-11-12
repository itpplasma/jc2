# msolve modulo p, chart mu1 = 1, four-equation formulation (independent of the author's (S)).
import sys, subprocess, time, os, tempfile
import sympy as sp
n = int(sys.argv[1]); p = int(sys.argv[2]); tmo = sys.argv[3]; th = sys.argv[4] if len(sys.argv) > 4 else '8'
y = sp.Symbol('y'); mu0, mu2 = sp.symbols('mu0 mu2'); mu1 = sp.Integer(1); m3 = 2
QQ1 = sp.symbols('Q1_1:%d' % (n + 2)); P1 = sp.symbols('P1_0:%d' % (2 * n + 2))
q = m3 + sum(QQ1[i] * y**(i + 1) for i in range(len(QQ1))); p1 = sum(P1[i] * y**i for i in range(len(P1)))
d = lambda f: sp.diff(f, y)
rhs = sp.expand(m3 + q - 3 * y * d(q)); eqs = [rhs.coeff(y, 1)]
p2 = sum((rhs.coeff(y, k) / (2 - 2 * k)) * y**k for k in range(0, n + 2) if k != 1)
N2 = sp.expand(mu2 - 2 * p2 * d(q) + d(p2) * q - p1 + 2 * y * d(p1)); eqs.append(N2.coeff(y, 0)); q0p = sp.expand((N2 - N2.coeff(y, 0)) / (3 * y))
N1 = sp.expand(2 * p2 * q0p + p1 * d(q) - d(p1) * q - mu1); eqs.append(N1.coeff(y, 0)); p0p = sp.expand((N1 - N1.coeff(y, 0)) / (2 * y))
J0 = sp.expand(p1 * q0p - p0p * q - mu0); eqs += [c for c in sp.Poly(J0, y).all_coeffs() if c != 0]
eqs = [sp.expand(e) for e in eqs if sp.expand(e) != 0]
vs = [mu0, mu2] + list(QQ1) + list(P1)
def s(e):
    den = sp.lcm([sp.fraction(t)[1] for t in sp.Add.make_args(e)])
    return str(sp.expand(e * den)).replace('**', '^').replace(' ', '')
dd = tempfile.mkdtemp(dir=os.environ.get('SCR', tempfile.gettempdir())); inp = os.path.join(dd, 'in.ms'); out = os.path.join(dd, 'out.ms')
open(inp, 'w').write(','.join(map(str, vs)) + '\n%d\n' % p + ',\n'.join(s(e) for e in eqs) + '\n')
t0 = time.time()
pr = subprocess.run(['timeout', tmo, 'msolve', '-g', '2', '-t', th, '-f', inp, '-o', out], capture_output=True, text=True)
res = open(out).read() if os.path.exists(out) else ''
body = ''.join(l for l in res.splitlines() if not l.startswith('#')).replace(' ', '')
print('four-eq msolve n=%d GF(%d) vars=%d eqs=%d: %s (exit %d, %.1fs)' % (n, p, len(vs), len(eqs),
      'basis = [1]' if body in ('[1]:', '[1]') else ('NOT unit: ' + body[:150] if body else 'no result'), pr.returncode, time.time() - t0), flush=True)
