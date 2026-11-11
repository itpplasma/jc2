# (III) with U'(0) = K'(0) = -3 modulo a prime, Groebner basis by msolve (F4).  Basis [1] <=> no solution modulo p.
# usage: sage h0_zero_msolve.sage d p workdir
import sys, time, subprocess
d = int(sys.argv[1]); p = int(sys.argv[2]); work = sys.argv[3]
F = GF(p)
names = ['u%d'%i for i in range(2,d+1)] + ['k%d'%i for i in range(2,d+1)]
S = PolynomialRing(F, names, order='degrevlex'); g = S.gens_dict()
T.<r> = PolynomialRing(S)
U = 1 - 3*r + sum(g['u%d'%i]*r^i for i in range(2,d+1))
K = 1 - 3*r + sum(g['k%d'%i]*r^i for i in range(2,d+1))
e = 3*(K^2-K-r) - 2*U*(r*U-r).derivative()
eqs = [c for c in e.coefficients() if c != 0]
fn = '%s/h0_%d_%d' % (work, d, p)
with open(fn+'.ms','w') as f:
    f.write(','.join(names) + '\n%d\n' % p + ',\n'.join(str(q) for q in eqs) + '\n')
t0 = time.time()
subprocess.run(['msolve','-g','2','-t','8','-f',fn+'.ms','-o',fn+'.out'], check=True)
out = open(fn+'.out').read()
body = ' '.join(out[out.find('['):].split())
print('d=%d GF(%d): %d unknowns, %d equations; reduced Groebner basis: %s  unit ideal: %s  (%.1fs)'
      % (d, p, len(names), len(eqs), body[:40], body.startswith('[1]'), time.time()-t0), flush=True)
