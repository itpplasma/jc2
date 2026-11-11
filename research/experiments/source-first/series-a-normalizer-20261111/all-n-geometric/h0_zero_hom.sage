# Rigorous version of the first-order test, valid in characteristic 0.
# Weighted-homogeneous system (weights: u_j, k_j -> j, lam -> 1):
#     3 (K^2 - K - lam r) = 2 U (r U - r)',   U = 1 - 3 lam r + u_2 r^2 + ...,  K = 1 - 3 lam r + k_2 r^2 + ...
# If modulo a prime p its only solution is the origin, the same holds over the algebraic closure of Q
# (a nonzero solution could be scaled by the weighted action to be p-integral with a unit coordinate and reduced),
# in particular there is no solution with lam = 1, i.e. no solution of (III) with U'(0) = K'(0) = -3.
# The origin is the only solution  <=>  the quotient ring has finite dimension  <=>  the ideal of leading
# monomials of a Groebner basis has dimension 0.   usage: sage h0_zero_hom.sage d p workdir
import sys, time, subprocess
d = int(sys.argv[1]); p = int(sys.argv[2]); work = sys.argv[3]
F = GF(p)
names = ['u%d'%i for i in range(2,d+1)] + ['k%d'%i for i in range(2,d+1)] + ['lam']
S = PolynomialRing(F, names, order='degrevlex'); g = S.gens_dict(); lam = g['lam']
T.<r> = PolynomialRing(S)
U = 1 - 3*lam*r + sum(g['u%d'%i]*r^i for i in range(2,d+1))
K = 1 - 3*lam*r + sum(g['k%d'%i]*r^i for i in range(2,d+1))
e = 3*(K^2-K-lam*r) - 2*U*(r*U-r).derivative()
eqs = [c for c in e.coefficients() if c != 0]
wt = {g['u%d'%i]: i for i in range(2,d+1)}; wt.update({g['k%d'%i]: i for i in range(2,d+1)}); wt[lam] = 1
def wdeg(m): return sum(wt[v]*m.degree(v) for v in S.gens())
assert all(len(set(wdeg(m) for m in q.monomials())) == 1 for q in eqs)      # weighted homogeneous
fn = '%s/h0hom_%d_%d' % (work, d, p)
with open(fn+'.ms','w') as f:
    f.write(','.join(names) + '\n%d\n' % p + ',\n'.join(str(q) for q in eqs) + '\n')
t0 = time.time()
subprocess.run(['msolve','-g','2','-t','8','-f',fn+'.ms','-o',fn+'.out'], check=True)
out = open(fn+'.out').read()
body = out[out.find('[')+1: out.rfind(']')]
G = [S(s) for s in body.replace('\n','').split(',') if s.strip()]
assert all(q in S.ideal(eqs) for q in G[:3])                                   # spot check: basis elements lie in the ideal
LT = S.ideal([q.lm() for q in G])
dimLT = LT.dimension()
vd = LT.vector_space_dimension() if dimLT == 0 else None
print('d=%d GF(%d): %d unknowns (incl. lam), %d weighted-homogeneous equations; Groebner basis has %d elements; '
      'dimension of the solution set: %d; length at the origin: %s (binomial(2d,d) = %d)  (%.1fs)'
      % (d, p, len(names), len(eqs), len(G), dimLT, vd, binomial(2*d,d), time.time()-t0), flush=True)
