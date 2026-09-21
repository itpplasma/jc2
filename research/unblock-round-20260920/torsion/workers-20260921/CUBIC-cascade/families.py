"""Polynomial points on R_N = delta in the (2:3) direction: f = s^2 + f0, g = beta s^3 + g2 s^2 + g1 s + g0
(shift of s kills f1; weight scaling Z -> lambda Z normalizes the leading coefficient of f to 1; beta is a
root of the top face R_N^0(1, beta) = 0, sign fixed by s -> -s).  Solves the coefficient system exactly.
Usage: python3 families.py N"""
import sys
from sympy import symbols, Poly, solve, expand, factor, S, sqrt, Rational, nsimplify
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from cascade import cascade, F, G

N = int(sys.argv[1])
b, R, consts, J = cascade(N, verbose=False)
s, delta, beta = symbols('s delta beta')
f0, g2, g1, g0 = symbols('f0 g2 g1 g0')
R0 = R.subs({c: 0 for c in consts.values()})
betas = solve(R0.subs({F: 1, G: beta}), beta)
print("N =", N, " top face roots beta (F=1):", betas)
active = [consts[k] for k in sorted(consts, reverse=True) if k % 3 != 0 and k >= 1]
for bt in betas:
    if bt == 0:
        continue
    # choose the representative with positive real part (s -> -s symmetry)
    if bt.is_real and bt < 0:
        continue
    f = s**2 + f0
    g = bt * s**3 + g2 * s**2 + g1 * s + g0
    eqs = Poly(expand(R.subs({F: f, G: g}) - delta), s).all_coeffs()
    eqs = [e for e in eqs if e != 0]
    unknowns = [f0, g2, g1, g0] + active + [delta]
    print(f"beta = {bt}: {len(eqs)} equations, unknowns {unknowns}")
    sols = solve(eqs, unknowns, dict=True)
    for i, sol in enumerate(sols):
        free = [v for v in unknowns if v not in sol]
        print(f"  family {i}: free = {free}")
        for k, v in sol.items():
            print(f"     {k} = {factor(v)}")
