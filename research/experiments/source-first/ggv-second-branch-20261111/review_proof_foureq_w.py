# Weighted-homogeneous membership mu1^N in I for the four-equation formulation (see foureq.py), exact over QQ.
import sys, subprocess, time, re
import sympy as sp
n = int(sys.argv[1]); Nmax = int(sys.argv[2]); ch = sys.argv[3]; tmo = sys.argv[4]
y = sp.Symbol('y'); mu0, mu1, mu2 = sp.symbols('mu0 mu1 mu2'); m3 = 2
QQ1 = sp.symbols('Q1_1:%d' % (n + 2)); P1 = sp.symbols('P1_0:%d' % (2 * n + 2))
q = m3 + sum(QQ1[i] * y**(i + 1) for i in range(len(QQ1))); p1 = sum(P1[i] * y**i for i in range(len(P1)))
d = lambda f: sp.diff(f, y)
rhs = sp.expand(m3 + q - 3 * y * d(q)); eqs = [rhs.coeff(y, 1)]
p2 = sum((rhs.coeff(y, k) / (2 - 2 * k)) * y**k for k in range(0, n + 2) if k != 1)
N2 = sp.expand(mu2 - 2 * p2 * d(q) + d(p2) * q - p1 + 2 * y * d(p1)); eqs.append(N2.coeff(y, 0)); q0p = sp.expand((N2 - N2.coeff(y, 0)) / (3 * y))
N1 = sp.expand(2 * p2 * q0p + p1 * d(q) - d(p1) * q - mu1); eqs.append(N1.coeff(y, 0)); p0p = sp.expand((N1 - N1.coeff(y, 0)) / (2 * y))
J0 = sp.expand(p1 * q0p - p0p * q - mu0); eqs += [c for c in sp.Poly(J0, y).all_coeffs() if c != 0]
eqs = [sp.expand(e) for e in eqs if sp.expand(e) != 0]
vs = [mu0, mu1, mu2] + list(QQ1) + list(P1)
wt = {mu0: 3, mu1: 2, mu2: 1}; wt.update({QQ1[i]: i + 1 for i in range(len(QQ1))}); wt.update({P1[k]: k + 1 for k in range(len(P1))})
for e in eqs:   # weighted homogeneity check
    ws = {sum(wt[v] * m for v, m in zip(vs, mon)) for mon in sp.Poly(e, *vs).monoms()}
    assert len(ws) == 1, ws
def s(e):
    e = sp.expand(e); den = sp.lcm([sp.fraction(t)[1] for t in sp.Add.make_args(e)])
    return str(sp.expand(e * den)).replace('**', '^').replace(' ', '')
prog = 'ring R=%s,(%s),wp(%s);\noption(redSB); degBound=%d;\nideal I=\n%s;\n' % (ch, ','.join(map(str, vs)), ','.join(str(wt[v]) for v in vs), 2 * Nmax, ',\n'.join(s(e) for e in eqs))
prog += 'ideal G=std(I);\nint N; int found=0;\nfor(N=1;N<=%d;N++){ if(found==0){ if(reduce(mu1^N,G)==0){found=N;} } }\nprintf("smallest N<=%d with mu1^N in I: %%s", found);\nquit;\n' % (Nmax, Nmax)
t0 = time.time()
pr = subprocess.run(['timeout', tmo, 'Singular', '-q'], input=prog, capture_output=True, text=True)
out = ' | '.join(l for l in pr.stdout.splitlines() if l.strip() and not l.startswith('//'))
print('four-eq weighted n=%d char=%s vars=%d eqs=%d: %s (exit %d, %.1fs)' % (n, ch, len(vs), len(eqs), out[:500] or 'no result', pr.returncode, time.time() - t0), flush=True)
