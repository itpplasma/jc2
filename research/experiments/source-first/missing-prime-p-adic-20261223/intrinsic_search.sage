# Intrinsic falsifier, no normal form: is there a Keller pair J_{x,y}(P,Q) = 1 with P, Q in
# A_e (q = x) of total (x,y)-degree <= D over the algebraic closure of GF(p)?
# Basis of A_e: x^i y^k (i <= e k) and w^n z^k (n >= 1) (structure.log).  Bilinear system,
# unit-ideal test with msolve.  usage: sage intrinsic_search.sage e p D
import sys, subprocess, time
e, p, D = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
K = GF(p)
t0 = time.time()
B = PolynomialRing(K, 'x,y'); x, y = B.gens()
wv = x**(e + 1)*y - x; zv = x**e*y
els = [x**i*y**k for i in range(D + 1) for k in range(1, D + 1 - i) if i <= e*k]
els += [wv**n*zv**k for n in range(1, D + 1) for k in range(D + 1) if n*(e + 2) + k*(e + 1) <= D]
n = len(els)
names = ['p%d' % i for i in range(n)] + ['q%d' % i for i in range(n)]
U = PolynomialRing(K, names)
pv, qv = U.gens()[:n], U.gens()[n:]
dx = [g.derivative(x) for g in els]; dy = [g.derivative(y) for g in els]
eqs = {}
for i in range(n):
    for j in range(n):
        Jij = dx[i]*dy[j] - dy[i]*dx[j]
        for m, c in zip(Jij.monomials(), Jij.coefficients()):
            eqs[m] = eqs.get(m, U(0)) + c*pv[i]*qv[j]
eqs[B(1)] = eqs.get(B(1), U(0)) - 1
eqs = [v for v in eqs.values() if v != 0]
fn = '/tmp/intr_%d_%d_%d' % (e, p, D)
used = sorted(set(str(v) for q in eqs for v in q.variables()))
with open(fn + '.ms', 'w') as f:
    f.write(','.join(used) + '\n' + str(p) + '\n' + ',\n'.join(str(q).replace(' ', '') for q in eqs) + '\n')
try:
    subprocess.run(['msolve', '-g', '1', '-t', '8', '-f', fn + '.ms', '-o', fn + '.out'],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=240, check=True)
    out = open(fn + '.out').read()
    body = out[out.index('[', out.index('#---', out.index('#---') + 4)):]
    verdict = 'unit ideal (no pair)' if body.strip().startswith('[1]') else 'NOT unit (pairs exist)'
except subprocess.TimeoutExpired:
    verdict = 'msolve timeout 240 s'
print('e=%d p=%d D=%d: basis elements %d, unknowns %d, equations %d: %s (%.1fs)' % (
    e, p, D, n, 2*n, len(eqs), verdict, time.time() - t0))
