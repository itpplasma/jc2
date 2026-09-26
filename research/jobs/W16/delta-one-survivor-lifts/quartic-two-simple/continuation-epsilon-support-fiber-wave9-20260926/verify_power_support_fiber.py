#!/usr/bin/env python3
"""Exact fiber test of epsilon=1 power support through z^27."""
import shutil
import subprocess
import sympy as sp

z = sp.symbols('z')
# x=2; C2/A0 is free at this fiber, and the remaining P tail is free.
c, *tail = sp.symbols('c f3 f4 f5 f6 f7 f8')
f = [sp.Integer(1), sp.Rational(97, 48), sp.Rational(7, 4) + c, *tail]
# Corrected R2 determines g2 from f2; earlier rows determine each g_m.
g = [sp.Integer(1), sp.Rational(485, 96), sp.Rational(5, 2) * f[2] + sp.Rational(15, 2)]
for m in range(3, 21):
    prior = sum(g[i] * g[m-i] for i in range(1, m))
    f5 = sp.Poly(sum(f[i] * z**i for i in range(min(m, 8)+1))**5, z).nth(m)
    g.append(sp.expand((f5 - prior) / 2))

f5poly = sp.Poly(sum(f[i] * z**i for i in range(9))**5, z)
def residual(m):
    g2 = sum(g[i] * g[m-i] for i in range(21) if 0 <= m-i <= 20)
    return sp.expand(g2 - f5poly.nth(m))

c0 = sp.Rational(1, 2**52 * 3**13)
H2 = sp.Rational(8, 4) + sp.Rational(1, 16*3)
g1factor = sp.Rational(1, 2*2**3) + sp.Rational(7, 4) * H2
G1target = c0 * g1factor
eqs = [residual(m) for m in range(21, 26)]
eqs += [residual(26) - c0, residual(27) - G1target]
unknowns = (c, *tail)

def singular_poly(expr):
    poly = sp.Poly(sp.together(expr).as_numer_denom()[0], *unknowns)
    terms = []
    for monom, coeff in poly.terms():
        q = sp.Rational(coeff)
        parts = [str(q.p) if q.q == 1 else f'({q.p}/{q.q})']
        parts += [f'{v}^{power}' for v, power in zip(unknowns, monom) if power]
        terms.append('*'.join(parts))
    return '(' + '+'.join(terms or ['0']) + ')'

singular = shutil.which('Singular')
if singular is None:
    raise SystemExit('Singular is required for this exact ideal check')
lines = ['ring r=0,(c,f3,f4,f5,f6,f7,f8),dp;']
lines += [f'poly e{i}={singular_poly(eq)};' for i, eq in enumerate(eqs, 21)]
lines += ['ideal I=e21,e22,e23,e24,e25,e26,e27;', 'I=std(I);',
          'print("GB_SIZE "+string(size(I)));',
          'print("ONE_REMAINDER "+string(reduce(1,I)));', 'quit;']
run = subprocess.run([singular, '-q'], input='\n'.join(lines)+'\n',
                     capture_output=True, text=True, timeout=115, check=True)
print(run.stdout.strip())
if 'ONE_REMAINDER 0' in run.stdout:
    print('PASS: this fixed epsilon=1 fiber has no power-compatible array through z^27.')
else:
    print('BLOCK: the fiber ideal is not certified unit; inspect its exact basis.')
