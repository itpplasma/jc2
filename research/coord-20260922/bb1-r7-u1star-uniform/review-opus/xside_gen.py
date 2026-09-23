# Reviewer oracle (x-side, conjugate formulation; not the author's psi(u) system).
# x - B(-A(x)) = x*Q(x)^2 with A = x^k + a_{k-1}x^{k-1}+...+a_1 x (A(0)=0, monic),
# B monic deg m (full support), Q monic deg N=(km-1)/2; simple root moved to x=0.
# Writes an msolve input file; optional extra variable z with z*Q(0)-1 (saturation by Q(a)).
import sys, sympy as sp
k, m, p, sat = map(int, sys.argv[1:5])
N = (k*m - 1)//2
x, z = sp.symbols('x z')
a = sp.symbols('a1:%d' % k) if k > 1 else ()
b = sp.symbols('b0:%d' % m)
q = sp.symbols('q0:%d' % N)
A = x**k + sum(a[i-1]*x**i for i in range(1, k))
v = -A
B = v**m + sum(b[i]*v**i for i in range(m))
Q = x**N + sum(q[i]*x**i for i in range(N))
F = sp.Poly(sp.expand(x - B - x*Q**2), x)
eqs = [c for c in F.all_coeffs() if c != 0]
vars_ = list(a) + list(b) + list(q)
if sat:
    eqs.append(z*q[0] - 1); vars_.append(z)
with open('xside_k%d_m%d_p%d_s%d.ms' % (k, m, p, sat), 'w') as f:
    f.write(','.join(map(str, vars_)) + '\n' + str(p) + '\n')
    f.write(',\n'.join(str(sp.expand(e)).replace('**', '^') for e in eqs) + '\n')
print('k', k, 'm', m, 'N', N, 'unknowns', len(vars_), 'eqs', len(eqs))
