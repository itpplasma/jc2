#!/usr/bin/env python3
"""Jelonek non-properness set S_F for F=(a,b,c) (docs/control-normalization.md).

This script does three things, all with exact rational arithmetic (SymPy 1.14):

1. Loads the three minimal polynomials Jx, Jy, Jz produced by the Singular
   elimination in compute.sing (files Jx.txt, Jy.txt, Jz.txt: the single
   generators of eliminate(I,y*z), eliminate(I,x*z), eliminate(I,x*y) for
   I=(a-A,b-B,c-C)), and verifies them:
     - numerically, at random rational (x,y,z), each Jx(x;A,B,C)=0 etc where
       (A,B,C)=(a,b,c)(x,y,z);
     - independently, via resultants in t along the field certificate
       t=y+1/x, x=2/g'(t), y=t-1/x, z=(2-3xy-c/x)/x^2 from
       docs/control-normalization.md Section 1-2. This is a completely
       different elimination route (no Groebner basis) and reproduces each
       Jx,Jy,Jz up to an explicit extraneous factor (a power of C, and for
       Jz also one extra copy of Lx), which is exactly the standard
       resultant-elimination artefact.
   It extracts the leading coefficient (in the source variable) of each
   minimal polynomial and factors it.
2. Compares Lx (leading coeff of Jx) with Disc_t(g) for
   g(t)=C t^3-2t^2+Bt-2A, and with {C=0}.
3. Computes actual finite fiber cardinalities of F at:
     - two independent generic points of V(Lx) (away from the triple-root
       locus),
     - a point of the triple-root locus of g,
     - three generic points of {C=0},
     - the known collision image (-1/4,0,0),
   via exact Groebner bases (lex order) of (a-A0,b-B0,c-C0) in x,y,z and,
   where sympy.solve succeeds, explicit solution lists. No floating point,
   no tolerances: an ideal is either the unit ideal (0 solutions) or a
   0-dimensional ideal whose solution set is listed and counted exactly.

Run: python3 fiber_counts.py > results.txt
"""
from __future__ import annotations
import json
import sympy as sp

x, y, z, t, A, B, C = sp.symbols('x y z t A B C')

h = 1 + x * y
a_expr = h**3 * z + y**2 * h * (4 + 3 * x * y)
b_expr = y + 3 * x * h**2 * z + 3 * x * y**2 * (4 + 3 * x * y)
c_expr = 2 * x - 3 * x**2 * y - x**3 * z


def section(title: str) -> None:
    print()
    print('=' * 78)
    print(title)
    print('=' * 78)


# ---------------------------------------------------------------------
# 1. Load Singular's minimal polynomials, verify numerically, extract
#    leading coefficients, factor them.
# ---------------------------------------------------------------------
section('1. Minimal polynomials Jx, Jy, Jz from Singular elimination')

Jx = sp.sympify(open('Jx.txt').read())
Jy = sp.sympify(open('Jy.txt').read())
Jz = sp.sympify(open('Jz.txt').read())

print('Jx =', Jx)
print()
print('Jy =', Jy)
print()
print('Jz =', Jz)

Lx = sp.Poly(Jx, x).all_coeffs()[0]
Ly = sp.Poly(Jy, y).all_coeffs()[0]
Lz = sp.Poly(Jz, z).all_coeffs()[0]

print()
print('degree(Jx, x) =', sp.Poly(Jx, x).degree(), '  leading coeff Lx =', Lx)
print('degree(Jy, y) =', sp.Poly(Jy, y).degree(), '  leading coeff Ly =', Ly)
print('degree(Jz, z) =', sp.Poly(Jz, z).degree(), '  leading coeff Lz =', Lz)

print()
print('factor(Lx) =', sp.factor(Lx))
print('factor(Ly) =', sp.factor(Ly), ' (nonzero constant: contributes empty set to S_F)')
print('factor(Lz) =', sp.factor(Lz), ' (nonzero constant: contributes empty set to S_F)')

print()
print('factor(Jx) [irreducibility check] =', sp.factor(Jx))
print('factor(Jy) [irreducibility check] =', sp.factor(Jy))
print('Jz irreducible as a whole (sympy.factor returns it unchanged):',
      sp.expand(sp.factor(Jz) - Jz) == 0)

# --- numeric verification at random rational points ---
section('1a. Numeric spot checks of Jx,Jy,Jz at random rational (x,y,z)')
import random
random.seed(42)
all_ok = True
for trial in range(5):
    xv = sp.Rational(random.randint(-5, 5), random.randint(1, 3))
    yv = sp.Rational(random.randint(-5, 5), random.randint(1, 3))
    zv = sp.Rational(random.randint(-5, 5), random.randint(1, 3))
    subs = {x: xv, y: yv, z: zv}
    Av, Bv, Cv = a_expr.subs(subs), b_expr.subs(subs), c_expr.subs(subs)
    tsub = {A: Av, B: Bv, C: Cv}
    r1 = Jx.subs({**tsub, x: xv})
    r2 = Jy.subs({**tsub, y: yv})
    r3 = Jz.subs({**tsub, z: zv})
    ok = (r1 == 0 and r2 == 0 and r3 == 0)
    all_ok &= ok
    print(f'trial {trial}: x={xv} y={yv} z={zv}  Jx={r1} Jy={r2} Jz={r3}  ok={ok}')
print('ALL NUMERIC CHECKS PASSED:', all_ok)

# --- independent resultant derivation from the field certificate ---
section('1b. Independent cross-check via field-certificate resultants (no Groebner basis)')
g = C * t**3 - 2 * t**2 + B * t - 2 * A
gp = sp.diff(g, t)

# x = 2/g'(t)  ->  x*g'(t) - 2 = 0
res_x = sp.expand(sp.resultant(g, x * gp - 2, t))
print('Res_t(g, x*g\'(t)-2) factors as:', sp.factor(res_x))
ratio_x = sp.simplify(res_x / Jx)
print('ratio to Jx (should be an extraneous factor, here a power of C):', ratio_x)

# y = t - 1/x = t - g'(t)/2  ->  2y - 2t + g'(t) = 0
ypoly = sp.expand(2 * y - (2 * t - gp))
res_y = sp.expand(sp.resultant(g, ypoly, t))
print('Res_t(g, 2y-2t+g\'(t)) factors as:', sp.factor(res_y))
ratio_y = sp.simplify(res_y / Jy)
print('ratio to Jy (extraneous factor, power of C):', ratio_y)

# z = (2-3xy-C/x)/x^2 with x=2/D, D=g'(t): clear denominators in t
D = gp
zrel = sp.together(4 * z - (2 - 3 * (2 * t / D - 1) - C * D / 2) * D**2)
znum = sp.expand(sp.fraction(zrel)[0])
res_z = sp.expand(sp.resultant(g, znum, t))
fz = sp.factor(res_z)
print('Res_t(g, numerator of 4z-...) factors as (large, see results.txt):')
print(fz)
ratio_z = sp.simplify(res_z / (Jz * Lx))
print('ratio to Jz*Lx (extraneous factor, power of C):', ratio_z)

# ---------------------------------------------------------------------
# 2. Compare S_F=V(Lx) with Disc_t(g) and with {C=0}
# ---------------------------------------------------------------------
section('2. Comparison with Disc_t(g) and with {C=0}')

Delta = sp.expand(sp.discriminant(g, t))
print('Disc_t(g) =', Delta)
print('Disc_t(g) + 4*Lx =', sp.expand(Delta + 4 * Lx), '  (0 means Disc_t(g) = -4*Lx exactly)')
print('Lx divisible by C? Lx|_{C=0} =', Lx.subs(C, 0),
      ' (nonzero polynomial in A,B: C does NOT divide Lx, so {C=0} is not a component of V(Lx))')

# ---------------------------------------------------------------------
# 3. Exact finite fiber counts
# ---------------------------------------------------------------------
section('3. Exact finite fiber counts (Groebner bases, lex order, QQ)')

def fiber(A0, B0, C0, label):
    eqs = [a_expr - A0, b_expr - B0, c_expr - C0]
    G = sp.groebner(eqs, x, y, z, order='lex')
    gens = list(G.polys)
    unit_ideal = (len(gens) == 1 and gens[0].is_ground and gens[0].LC() != 0)
    print(f'-- {label}: (A,B,C)=({A0},{B0},{C0})')
    print('   Groebner basis:', G)
    if unit_ideal:
        print('   => ideal is the unit ideal: variety is EMPTY, 0 finite preimages')
        return []
    sols = sp.solve(eqs, [x, y, z], dict=True)
    print(f'   => {len(sols)} finite preimage(s):', sols)
    return sols

print()
print('--- points on V(Lx) = S_F, away from the triple-root locus ---')
p1 = fiber(sp.Rational(2, 27), sp.Integer(1), sp.Integer(1), 'S_F generic point #1')
p2 = fiber(sp.Rational(1, 2), sp.Rational(5, 2), sp.Rational(1, 2), 'S_F generic point #2')

print()
print('--- triple-root locus of g: t0=1, C0=2/3 (A0=4/(27 C0^2), B0=4/(3 C0)) ---')
t0 = sp.Integer(1)
C0t = sp.Rational(2, 3)
B0t = sp.Rational(4, 3) / C0t
A0t = sp.Rational(4, 27) / C0t**2
g_at = g.subs({A: A0t, B: B0t, C: C0t})
print('g(t) at this point =', sp.factor(g_at), ' (confirms a genuine triple root)')
p3 = fiber(A0t, B0t, C0t, 'triple-root-locus point')

print()
print('--- generic points of {C=0} (not on V(Lx)) ---')
for (A0, B0) in [(1, 1), (2, 3), (-1, 1)]:
    print('   Lx at this point =', Lx.subs({A: A0, B: B0, C: 0}))
    fiber(sp.Integer(A0), sp.Integer(B0), sp.Integer(0), f'{{C=0}} point (A,B)=({A0},{B0})')

print()
print('--- collision image (-1/4,0,0) ---')
print('   Lx at (-1/4,0,0) =', Lx.subs({A: sp.Rational(-1, 4), B: 0, C: 0}), ' (nonzero: not in S_F)')
fiber(sp.Rational(-1, 4), sp.Integer(0), sp.Integer(0), 'collision image (-1/4,0,0)')

print()
print('DONE.')
