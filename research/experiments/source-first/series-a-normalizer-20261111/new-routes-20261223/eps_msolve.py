# msolve input for the Keller system (*) of eps_chart.sage at degree <= d, eliminating towards eps.
# usage: python3 eps_msolve.py d > f.ms; msolve -P 1 -f f.ms -o f.out
import sys, sympy as sp
d = int(sys.argv[1]); r, e = sp.symbols('r e')
us = sp.symbols('u2:%d' % (d+1)); ks = sp.symbols('k2:%d' % (d+1))
U = 1 + r + sum(us[i]*r**(i+2) for i in range(d-1)); K = 1 + r + sum(ks[i]*r**(i+2) for i in range(d-1))
E = sp.expand(2*(K**2 - K) - 2*e*r - (1 - e)*U*(sp.diff(r*U, r) - 1))
eqs = [E.coeff(r, j) for j in range(2, 2*d+1)]
print(','.join(map(str, list(us) + list(ks) + [e]))); print(0)
print(',\n'.join(str(sp.expand(q)).replace('**', '^') for q in eqs))
