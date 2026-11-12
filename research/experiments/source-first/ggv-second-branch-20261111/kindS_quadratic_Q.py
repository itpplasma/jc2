# Exact over QQ: Singular std of the quadratic formulation (kindS_quadratic.py) in the chart mu1 = 1.
# Output "basis = [1]" is an exact proof (rational arithmetic) that no polynomial solution of kind S with mu1 != 0
# exists for this n.  usage: python3 kindS_quadratic_Q.py n timeout [std|slimgb] [dp|wp]
import sys, subprocess, time
import sympy as sp
n = int(sys.argv[1]); tmo = sys.argv[2]; alg = sys.argv[3] if len(sys.argv) > 3 else 'std'; ordr = sys.argv[4] if len(sys.argv) > 4 else 'dp'
y = sp.Symbol('y'); mu2 = sp.Symbol('mu2'); mu1 = sp.Integer(1); mu0 = -mu1 * mu2 / 2
av = sp.symbols('a3:%d' % (2 * n + 3)); cv = sp.symbols('c2:%d' % (n + 2))
A = -1 + mu2 * y - sp.Rational(3, 2) * mu1 * y**2 + sum(av[i] * y**(i + 3) for i in range(len(av)))
q = 2 + sum(cv[i] * y**(i + 2) for i in range(len(cv)))
E = sp.expand(2*y*A*sp.diff(A, y) - 3*A**2 + A*(sp.Rational(3, 2)*q**2 - 3*q + mu2*y)
              - (sp.Rational(3, 16)*q**4 - sp.Rational(3, 4)*q**3 + sp.Rational(3, 4)*mu2*y*q**2 - sp.Rational(3, 2)*mu1*y**2*q + 3*mu0*y**3))
P = sp.Poly(E, y)
assert all(sp.expand(P.coeff_monomial(y**k)) == 0 for k in range(4))
eqs = []
for k in range(4, 4 * n + 5):
    e = sp.expand(P.coeff_monomial(y**k)); den = sp.lcm([sp.fraction(t)[1] for t in sp.Add.make_args(e)])
    eqs.append(str(sp.expand(e * den)).replace(' ', ''))
vars_ = ['mu2'] + [str(v) for v in av] + [str(v) for v in cv]
wts = [1] + list(range(3, 2 * n + 3)) + list(range(2, n + 2))
o = 'dp' if ordr == 'dp' else 'wp(%s)' % ','.join(map(str, wts))
prog = 'ring R=0,(%s),%s;\noption(redSB);\nideal I=\n%s;\nideal G=%s(I);\nprintf("GB size %%s, G[1] = %%s", size(G), G[1]);\nquit;\n' % (
    ','.join(vars_), o, ',\n'.join(eqs), alg)
t0 = time.time()
pr = subprocess.run(['timeout', tmo, 'Singular', '-q'], input=prog, capture_output=True, text=True)
out = ' | '.join(l for l in pr.stdout.splitlines() if l.strip() and not l.startswith('//'))
print('n=%d quadratic form over QQ (exact), chart mu1=1, %s %s: %s (exit %d, %.1fs)' % (n, alg, o, out[:200] or 'no result', pr.returncode, time.time() - t0), flush=True)
