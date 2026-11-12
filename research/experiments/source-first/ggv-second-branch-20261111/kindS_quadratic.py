# Kind S, "unexpanded" formulation: unknowns mu2, a3..a_{2n+2}, c2..c_{n+1} (mu3 = 2, mu1 = 1 chart, or mu2 = 1 chart
# with mu1 kept), equations = coefficients of y^4..y^{4n+4} of (S):
#   2yAA' - 3A^2 + A((3/2)q^2 - 3q + mu2 y) - [(3/16)q^4 - (3/4)q^3 + (3/4)mu2 y q^2 - (3/2)mu1 y^2 q + 3 mu0 y^3] = 0,
#   A = -1 + mu2 y - (3/2) mu1 y^2 + a3 y^3 + ... + a_{2n+2} y^{2n+2},  q = 2 + c2 y^2 + ... + c_{n+1} y^{n+1},  mu0 = -mu1 mu2/2.
# Equivalent to kindS_conditions.py (the a_k, k <= 2n+2, are solved linearly there).  msolve modulo p, chart mu1 = 1.
# usage: python3 kindS_quadratic.py n prime timeout [threads]
import sys, subprocess, time, os, tempfile, re
import sympy as sp
n = int(sys.argv[1]); p = int(sys.argv[2]); tmo = sys.argv[3]; th = sys.argv[4] if len(sys.argv) > 4 else '8'
y = sp.Symbol('y'); mu2 = sp.Symbol('mu2'); mu1 = sp.Integer(1); mu0 = -mu1 * mu2 / 2
av = sp.symbols('a3:%d' % (2 * n + 3)); cv = sp.symbols('c2:%d' % (n + 2))
A = -1 + mu2 * y - sp.Rational(3, 2) * mu1 * y**2 + sum(av[i] * y**(i + 3) for i in range(len(av)))
q = 2 + sum(cv[i] * y**(i + 2) for i in range(len(cv)))
E = sp.expand(2*y*A*sp.diff(A, y) - 3*A**2 + A*(sp.Rational(3, 2)*q**2 - 3*q + mu2*y)
              - (sp.Rational(3, 16)*q**4 - sp.Rational(3, 4)*q**3 + sp.Rational(3, 4)*mu2*y*q**2 - sp.Rational(3, 2)*mu1*y**2*q + 3*mu0*y**3))
P = sp.Poly(E, y)
for k in range(4):
    assert sp.expand(P.coeff_monomial(y**k)) == 0
eqs = []
for k in range(4, 4 * n + 5):
    e = sp.expand(P.coeff_monomial(y**k)); den = sp.lcm([sp.fraction(t)[1] for t in sp.Add.make_args(e)])
    eqs.append(str(sp.expand(e * den)).replace(' ', '').replace('**', '^'))
vars_ = ['mu2'] + [str(v) for v in av] + [str(v) for v in cv]
d = tempfile.mkdtemp(dir=os.environ.get('SCR', '.')); inp = os.path.join(d, 'in.ms'); out = os.path.join(d, 'out.ms')
open(inp, 'w').write(','.join(vars_) + '\n%d\n' % p + ',\n'.join(eqs) + '\n')
t0 = time.time()
pr = subprocess.run(['timeout', tmo, 'msolve', '-g', '2', '-t', th, '-f', inp, '-o', out], capture_output=True, text=True)
res = open(out).read() if os.path.exists(out) else ''
body = ''.join(l for l in res.splitlines() if not l.startswith('#')).replace(' ', '')
print('n=%d quadratic form, %d vars, %d eqs, chart mu1=1 over GF(%d) [evidence only]: %s (exit %d, %.1fs)' % (
      n, len(vars_), len(eqs), p, 'basis = [1]: no solution with mu1 != 0' if body in ('[1]:', '[1]') else ('NOT unit: ' + body[:150] if body else 'no result'),
      pr.returncode, time.time() - t0), flush=True)
