# Independent check from GGV's four equations (J3)-(J0), without (S), A or the shear:
# q = 2 + Q1_1 y + ... + Q1_{n+1} y^{n+1} (q'(0) kept free), p1 = sum P1_k y^k (deg <= 2n+1), mu3 = 2.
# (J3) solved for p2 with p2(0)=2, p2'(0)=0 (needs its y^1 coefficient = 0 as an equation);
# (J2) 3y q0' = N2: equation N2(0)=0 and q0' = (N2 - N2(0))/(3y); (J1) 2y p0' = N1: equation N1(0)=0, p0' = (N1-N1(0))/(2y);
# (J0) all coefficients of p1 q0' - p0' q - mu0.  mode chart: add mu1*z - 1.
import sys, subprocess, time
import sympy as sp
n = int(sys.argv[1]); mode = sys.argv[2]; ch = sys.argv[3]; tmo = sys.argv[4]; ordr = sys.argv[5] if len(sys.argv) > 5 else 'dp'
y = sp.Symbol('y'); mu0, mu1, mu2, z = sp.symbols('mu0 mu1 mu2 z'); m3 = 2
QQ1 = sp.symbols('Q1_1:%d' % (n + 2)); P1 = sp.symbols('P1_0:%d' % (2 * n + 2))
q = m3 + sum(QQ1[i] * y**(i + 1) for i in range(len(QQ1)))
p1 = sum(P1[i] * y**i for i in range(len(P1)))
d = lambda f: sp.diff(f, y)
rhs = sp.expand(m3 + q - 3 * y * d(q))             # (J3): 2 p2 - 2 y p2' = rhs
eqs = [rhs.coeff(y, 1)]
p2 = sum((rhs.coeff(y, k) / (2 - 2 * k)) * y**k for k in range(0, n + 2) if k != 1)
assert sp.expand(3*y*d(q) - q + 2*p2 - 2*y*d(p2) - m3 - (-rhs.coeff(y, 1)*y)) == 0
N2 = sp.expand(mu2 - 2 * p2 * d(q) + d(p2) * q - p1 + 2 * y * d(p1))
eqs.append(N2.coeff(y, 0)); q0p = sp.expand((N2 - N2.coeff(y, 0)) / (3 * y))
assert sp.expand(3*y*q0p + 2*p2*d(q) - d(p2)*q + p1 - 2*y*d(p1) - mu2 - (-N2.coeff(y, 0))) == 0
N1 = sp.expand(2 * p2 * q0p + p1 * d(q) - d(p1) * q - mu1)
eqs.append(N1.coeff(y, 0)); p0p = sp.expand((N1 - N1.coeff(y, 0)) / (2 * y))
J0 = sp.expand(p1 * q0p - p0p * q - mu0)
eqs += [c for c in sp.Poly(J0, y).all_coeffs() if c != 0]
eqs = [sp.expand(e) for e in eqs if sp.expand(e) != 0]
vs = [mu0, mu1, mu2] + list(QQ1) + list(P1)
if mode == 'chart':
    eqs.append(mu1 * z - 1); vs.append(z)
def s(e):
    e = sp.expand(e); den = sp.lcm([sp.fraction(t)[1] for t in sp.Add.make_args(e)])
    return str(sp.expand(e * den)).replace('**', '^').replace(' ', '')
prog = 'LIB "primdec.lib";\nring R=%s,(%s),%s;\noption(redSB);\nideal I=\n%s;\n' % (ch, ','.join(map(str, vs)), ordr, ',\n'.join(s(e) for e in eqs))
if mode == 'chart':
    prog += 'ideal G=std(I);\nprintf("GB size %s, G[1] = %s", size(G), G[1]);\n'
else:
    prog += 'ideal G=std(I);\nprintf("dim %s", dim(G));\nlist L=minAssGTZ(I);\nint i; for(i=1;i<=size(L);i++){printf("prime %s: %s", i, string(L[i]));}\n'
prog += 'quit;\n'
t0 = time.time()
pr = subprocess.run(['timeout', tmo, 'Singular', '-q'], input=prog, capture_output=True, text=True)
out = ' | '.join(l for l in pr.stdout.splitlines() if l.strip() and not l.startswith('//'))
print('four-eq n=%d mode=%s char=%s vars=%d eqs=%d: %s (exit %d, %.1fs)' % (n, mode, ch, len(vs), len(eqs), out[:1500] or 'no result', pr.returncode, time.time() - t0), flush=True)
