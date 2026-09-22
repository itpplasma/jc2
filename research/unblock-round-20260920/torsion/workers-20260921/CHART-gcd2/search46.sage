# search46.sage -- exact search for (4,6) constant-leading pairs with J(A,B) in C[u]
# A = (Z^2 + u^t)^2 + a_2(u) Z^2 + a_1(u) Z + a_0(u)   (t = 2w, top face H^2, H = Z^2+u^t)
# B = Z^6 + sum_{k<6} b_k(u) Z^k,  deg b_k <= floor((6-k) w)  (degree bound of the cascade)
# All lower coefficients free; equations = coefficients of Z^m u^k (m>=1) of J(A,B).
# Output: minimal associated primes of the solution ideal, and on each component
# whether J != 0 and the leading u-coefficient of Res_Z(A-X, B-Y).
import sys
from sage.all import *

t = Integer(sys.argv[1]) if len(sys.argv) > 1 else 1   # t = 2w
w = t / 2
d, N = 4, 6
names = []
def dg_a(i):            # strict lower weight: deg a_i < (d-i) w
    return ceil((d - i) * w) - 1
def dg_b(k):
    return floor((N - k) * w)
avars = [(i, j) for i in range(d - 1) for j in range(dg_a(i) + 1)]
bvars = [(k, j) for k in range(N) for j in range(dg_b(k) + 1)]
names = ['a%d_%d' % v for v in avars] + ['b%d_%d' % v for v in bvars]
R = PolynomialRing(QQ, names + ['Z', 'u'], order='degrevlex')
gens = dict(zip(names, R.gens()[:len(names)]))
Z, u = R.gens()[-2], R.gens()[-1]
A = (Z**2 + u**t)**2 + sum(gens['a%d_%d' % (i, j)] * u**j * Z**i for (i, j) in avars)
B = Z**N + sum(gens['b%d_%d' % (k, j)] * u**j * Z**k for (k, j) in bvars)
# collect coefficients of Z^m u^k in the parameter ring
P = PolynomialRing(QQ, names)
S = PolynomialRing(P, ['Z', 'u'])
Zs, us = S.gens()
A_s = S(A); B_s = S(B)
J_s = A_s.derivative(Zs) * B_s.derivative(us) - A_s.derivative(us) * B_s.derivative(Zs)
eqs = [c for (mon, c) in J_s.dict().items() if mon[0] >= 1]
J0 = {mon[1]: c for (mon, c) in J_s.dict().items() if mon[0] == 0}
print("t=%s w=%s  #A-vars=%d #B-vars=%d #eqs=%d" % (t, w, len(avars), len(bvars), len(eqs)))
I = P.ideal(eqs)
t0 = cputime()
comps = I.minimal_associated_primes()
print("minimal associated primes: %d  (cpu %.1fs)" % (len(comps), cputime() - t0))
for ci, Q in enumerate(comps):
    gb = Q.groebner_basis()
    print("--- component %d: dim %d, %d generators" % (ci, Q.dimension(), len(gb)))
    for g_ in gb:
        print("   ", g_)
    # J on the component
    Jred = {k: Q.reduce(c) for k, c in J0.items()}
    Jnz = {k: v for k, v in Jred.items() if v != 0}
    print("    J mod component:", {k: str(v) for k, v in Jnz.items()} if Jnz else "0 (excluded)")
