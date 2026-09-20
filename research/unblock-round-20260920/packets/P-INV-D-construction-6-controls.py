#!/usr/bin/env python3
"""INV-D-construction-6 controls.

Positive / negative / mutation controls for the statement

    C a component of a Keller fibre, C ~= A^1  ==>  d_C = 1 and E_C = 0.

Everything here is exact (sympy, rational / algebraic arithmetic).
Two component models are supported, each with an explicit certificate:

  A1 model     : C = Spec C[t],        Q|_C = q(t) in C[t]
  Cstar model  : C = Spec C[z,1/z],    Q|_C = q(z) in C[z,1/z]

For each we compute
  - the unramifiedness test  (dP ^ dQ nowhere zero  =>  d(Q|_C) nowhere zero),
  - d_C = deg of Q|_C as a map from the smooth completion to P^1,
  - E_C  = sum of e_p over the punctures p at which Q stays finite,
  - chi(C),
and we report whether (FIB)  d_C = chi(C) + E_C  holds.
"""
import sympy as sp

t, z = sp.symbols('t z')


def a1_component(qexpr, name):
    q = sp.Poly(sp.expand(qexpr), t)
    dq = q.diff(t)
    # unramifiedness: zeros of d(Q|_C) on C = A^1
    if dq.is_zero:
        zeros = 'ALL of A^1 (Q constant)'
        unram = False
    else:
        roots = sp.roots(dq.as_expr(), t)
        zeros = sorted(roots.keys(), key=str) if roots else []
        unram = (len(zeros) == 0)
    d_C = q.degree()
    # unique puncture t = infinity; Q(inf) = infinity iff deg q >= 1
    if d_C >= 1:
        E_C = 0
        fin = []
    else:
        E_C = None
        fin = ['t=inf (Q finite: degenerate)']
    chi = 1
    print(f'  [{name}] model A^1, Q|_C = {sp.expand(qexpr)}')
    print(f'    d(Q|_C)/dt = {dq.as_expr()}   zeros on C: {zeros}   unramified: {unram}')
    print(f'    d_C = {d_C}   chi(C) = {chi}   finite-Q punctures: {fin}   E_C = {E_C}')
    if E_C is not None:
        print(f'    (FIB) d_C == chi + E_C ?  {d_C} == {chi} + {E_C}  ->  {d_C == chi + E_C}')
    return dict(unram=unram, d_C=d_C, chi=chi, E_C=E_C)


def laurent_data(qexpr):
    q = sp.expand(qexpr)
    poly = sp.Poly(sp.expand(q * z**50), z)          # shift to a genuine polynomial
    coeffs = {}
    for (e,), c in poly.terms():
        if c != 0:
            coeffs[e - 50] = sp.nsimplify(c)
    return coeffs


def cstar_component(qexpr, name):
    co = laurent_data(qexpr)
    lo, hi = min(co), max(co)
    m = max(0, -lo)
    N = sp.Poly(sp.expand(sp.expand(qexpr) * z**m), z)
    d_C = max(N.degree(), m)
    dq = sp.simplify(sp.diff(sp.expand(qexpr), z))
    num = sp.Poly(sp.numer(sp.together(dq)), z)
    rts = sp.roots(num.as_expr(), z)
    zeros = sorted([r for r in rts if sp.simplify(r) != 0], key=str)
    unram = (len(zeros) == 0)
    # punctures z=0 and z=infinity
    E_C, fin = 0, []
    if lo >= 0:                                      # Q finite at z = 0
        pos = [e for e in co if e > 0]
        e0 = min(pos) if pos else None
        fin.append(f'z=0 (Q={co.get(0,0)}, e={e0})')
        E_C += e0 if e0 else 0
    if hi <= 0:                                      # Q finite at z = infinity
        neg = [e for e in co if e < 0]
        ei = -max(neg) if neg else None
        fin.append(f'z=inf (Q={co.get(0,0)}, e={ei})')
        E_C += ei if ei else 0
    chi = 0
    print(f'  [{name}] model C*, Q|_C = {sp.expand(qexpr)}   exponents {lo}..{hi}')
    print(f'    d(Q|_C)/dz = {dq}   zeros on C*: {zeros}   unramified: {unram}')
    print(f'    d_C = {d_C}   chi(C) = {chi}   finite-Q punctures: {fin}   E_C = {E_C}')
    print(f'    (FIB) d_C == chi + E_C ?  {d_C} == {chi} + {E_C}  ->  {d_C == chi + E_C}')
    return dict(unram=unram, d_C=d_C, chi=chi, E_C=E_C)


x, y = sp.symbols('x y')


def jac(P, Q):
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))


print('=== 1. POSITIVE CONTROL  F = (x, y)  =============================')
P, Q = x, y
J = jac(P, Q)
print(f'  J(P,Q) = {J}   Keller: {J == 1}')
print('  fibre P = c is the line x = c, parametrised t -> (c,t), inverse y;')
print('  so C ~= A^1 with coordinate t and Q|_C = t.')
r = a1_component(t, 'x=c')
assert r['unram'] and r['d_C'] == 1 and r['E_C'] == 0
print('  every fibre is one A^1 component: a = 1, and mu = 1 (identity map).')
print('  fibre corollary mu = a : 1 == 1  -> True')

print()
print('=== 2. POSITIVE CONTROL  shear F = (x, y + x^N) ==================')
for N in (1, 3, 7):
    P, Q = x, y + x**N
    J = jac(P, Q)
    c = sp.Rational(5, 3)
    qres = sp.expand((y + x**N).subs({x: c, y: t}))
    print(f'  N={N}: J = {J}; fibre x={c}, Q|_C = {qres}')
    r = a1_component(qres, f'shear N={N}')
    assert J == 1 and r['unram'] and r['d_C'] == 1 and r['E_C'] == 0

print()
print('=== 3. NEGATIVE CONTROL  F = (x, y^2)  (non-Keller, ramified) ====')
P, Q = x, y**2
J = jac(P, Q)
print(f'  J(P,Q) = {J}   Keller: {J == 1}  (vanishes on y = 0)')
r = a1_component(t**2, 'x=c, Q=y^2')
assert not r['unram']
print('  VERDICT: unramifiedness test REJECTS it, d_C = 2 != 1, and (FIB) FAILS')
print('           (2 != chi + E_C = 1 + 0): the ramification sits at the')
print('           interior point t = 0, which no puncture sum can see.')

print()
print('=== 4. MUTATION CONTROL  C = C*, Q = z + 1/z  (ramified) =========')
r = cstar_component(z + 1/z, 'C*, Q=z+1/z')
assert not r['unram']
print('  VERDICT: REJECTED by the unramifiedness test (dQ/dz = 0 at z = +-1),')
print('           and (FIB) FAILS (2 != 0 + 0). Required behaviour.')

print()
print('=== 5. S12 LANE (stated, not developed): C = C*, Q = a z^k + b ===')
a, b = sp.Rational(3, 2), sp.Rational(-7, 5)
for k in (1, 2, 5, -3):
    r = cstar_component(a * z**k + b, f'C*, k={k}')
    assert r['unram'] and r['d_C'] == abs(k) and r['E_C'] == abs(k)
print('  every unramified Q on C* is a*z^k + b (units of C[z,1/z]); E_C = |k| > 0.')

print()
print('ALL CONTROL ASSERTIONS PASSED')
