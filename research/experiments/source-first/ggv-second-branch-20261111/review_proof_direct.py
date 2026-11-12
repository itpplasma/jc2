# Independent check, from the Jacobian itself (no reduction to (S), no use of the author's modules):
# P = x^3 y + x^2 p2 + x p1 + p0, Q = x^2 y + x q + q0, mu3 = 2, p2(0) = q(0) = 2, p2'(0) = 0 (P -> P - a21 Q),
# GGV (j,1)-shape degree bounds with j = n: deg p2, deg q <= n+1, deg p1, deg q0 <= 2n+1, deg p0 <= 3n+1; q'(0), mu0 free.
# Equations: all coefficients of [P,Q] - (x^4 y + 2 x^3 + mu2 x^2 + mu1 x + mu0).
# mode 'chart': add mu1*z - 1 (solutions with mu1 != 0); mode 'printed': chart plus the printed GGV condition.
import sys, subprocess, time
import sympy as sp
n = int(sys.argv[1]); mode = sys.argv[2]; ch = sys.argv[3]; tmo = sys.argv[4]
x, y = sp.symbols('x y')
mu0, mu1, mu2, z = sp.symbols('mu0 mu1 mu2 z')
P2 = sp.symbols('P2_2:%d' % (n + 2)); QQ1 = sp.symbols('Q1_1:%d' % (n + 2))
P1 = sp.symbols('P1_0:%d' % (2 * n + 2)); Q0 = sp.symbols('Q0_1:%d' % (2 * n + 2)); P0 = sp.symbols('P0_1:%d' % (3 * n + 2))
p2 = 2 + sum(P2[i] * y**(i + 2) for i in range(len(P2)))
q = 2 + sum(QQ1[i] * y**(i + 1) for i in range(len(QQ1)))
p1 = sum(P1[i] * y**i for i in range(len(P1)))
q0 = sum(Q0[i] * y**(i + 1) for i in range(len(Q0)))
p0 = sum(P0[i] * y**(i + 1) for i in range(len(P0)))
P = x**3 * y + x**2 * p2 + x * p1 + p0; Q = x**2 * y + x * q + q0
J = sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x) - (x**4 * y + 2 * x**3 + mu2 * x**2 + mu1 * x + mu0))
eqs = [e for e in sp.Poly(J, x, y).coeffs() if e != 0]
vs = [mu0, mu1, mu2] + list(P2) + list(QQ1) + list(P1) + list(Q0) + list(P0)
if mode in ('chart', 'printed'):
    eqs.append(mu1 * z - 1); vs.append(z)
if mode == 'printed':
    A = sp.expand(y * p1 - q * p2 + sp.Rational(3, 4) * q**2)
    App0 = sp.diff(A, y, 2).subs(y, 0); qpp0 = sp.diff(q, y, 2).subs(y, 0)
    eqs.append(sp.expand(2 * App0 + 6 * mu1 + 2 * 2 * qpp0))      # mu3 A''(0) = -6 mu1 - 2 mu3 q''(0), mu3 = 2
if mode == 'free':   # solution set; report dimension and minimal primes
    pass
s = lambda e: str(sp.expand(e)).replace('**', '^').replace(' ', '')
prog = 'LIB "primdec.lib";\nring R=%s,(%s),dp;\noption(redSB);\nideal I=\n%s;\n' % (ch, ','.join(map(str, vs)), ',\n'.join(s(e) for e in eqs))
if mode in ('chart', 'printed'):
    prog += 'ideal G=std(I);\nprintf("GB size %s, G[1] = %s", size(G), G[1]);\n'
elif mode == 'free':
    prog += 'ideal G=std(I);\nprintf("dim %s", dim(G));\nlist L=minAssGTZ(I);\nint i; for(i=1;i<=size(L);i++){printf("prime %s: %s", i, string(L[i]));}\n'
prog += 'quit;\n'
t0 = time.time()
pr = subprocess.run(['timeout', tmo, 'Singular', '-q'], input=prog, capture_output=True, text=True)
out = ' | '.join(l for l in pr.stdout.splitlines() if l.strip() and not l.startswith('//'))
print('n=%d mode=%s char=%s vars=%d eqs=%d: %s (exit %d, %.1fs)' % (n, mode, ch, len(vs), len(eqs), out[:1500] or 'no result', pr.returncode, time.time() - t0), flush=True)
