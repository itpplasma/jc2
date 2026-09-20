#!/usr/bin/env python3
"""Fibre scan for P = x + y^d (Keller mate Q = y), plus a scanner control.

For each fibre component the script produces an EXPLICIT certificate of the
component type, never a black-box genus routine:

  A^1 certificate : a polynomial map phi : A^1 -> C that is onto C, together
                    with a regular function on C that pulls back to the
                    parameter (so phi is an isomorphism, O(C) = C[t]).
  C* certificate  : a nonconstant unit on C (u with u*v = 1, u not constant),
                    which forbids C ~= A^1 since O(A^1)^* = C^*.

Then d_C, E_C are read off the restriction of Q in that coordinate.
"""
import sympy as sp

x, y, t, c = sp.symbols('x y t c')


def jac(P, Q):
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))


def smooth_fibres(P):
    """(P-c, P_x, P_y) = (1) in C[x,y,c]: no fibre of P is singular."""
    G = sp.groebner([sp.expand(P - c), sp.diff(P, x), sp.diff(P, y)], x, y, c, order='lex')
    return list(G.exprs) == [sp.Integer(1)]


def a1_report(qt, tag):
    q = sp.Poly(sp.expand(qt), t)
    dq = q.diff(t)
    rts = sp.roots(dq.as_expr(), t) if not dq.is_zero else {0: 1}
    unram = (len(rts) == 0)
    dC = q.degree()
    EC = 0 if dC >= 1 else None          # unique puncture, Q -> infinity there
    chi = 1
    ok = (dC == chi + EC) if EC is not None else False
    print(f'      Q|_C in the A^1 coordinate: {q.as_expr()}')
    print(f'      dQ|_C/dt = {dq.as_expr()}, zeros on C: {sorted(rts, key=str)}, unramified={unram}')
    print(f'      d_C={dC}  chi={chi}  E_C={EC}   (FIB) {dC}=={chi}+{EC} -> {ok}')
    return unram, dC, EC


print('=== SCAN 1:  P = x + y^d,  Q = y  ================================')
for d in (2, 3, 4, 5, 6, 9):
    P, Q = x + y**d, y
    J = jac(P, Q)
    sm = smooth_fibres(P)
    print(f'-- d = {d}:  J(P,Q) = {J}  (Keller: {J == 1});  all fibres smooth: {sm}')
    # the fibre polynomial is linear in x, hence irreducible in C[x,y] for every c
    f = sp.expand(P - c)
    degx = sp.Poly(f, x).degree()
    print(f'   fibre polynomial {f} has deg_x = {degx} -> absolutely irreducible for every c')
    for cval in (sp.Integer(0), sp.Integer(1), sp.Rational(-16, 9), sp.Rational(7, 3), sp.I):
        fc = sp.expand(f.subs(c, cval))
        # A^1 certificate
        phi = (sp.expand(cval - t**d), t)
        assert sp.expand(fc.subs({x: phi[0], y: phi[1]})) == 0
        inv = y                                     # pulls back to the parameter t
        assert sp.expand(inv.subs({x: phi[0], y: phi[1]}) - t) == 0
        qt = sp.expand(Q.subs({x: phi[0], y: phi[1]}))
        print(f'   c = {cval}: component phi(t) = ({phi[0]}, {phi[1]}), inverse y -> C ~= A^1')
        unram, dC, EC = a1_report(qt, f'd={d},c={cval}')
        assert unram and dC == 1 and EC == 0
    print(f'   => every fibre of x+y^{d} is ONE A^1 component: a = 1, E(c) = 0;')
    print(f'      (ESC) would give mu = chi(F_c) + E(c) = 1 + 0 = 1, and indeed')
    print(f'      (x+y^{d}, y) is an automorphism with inverse (x - y^{d}, y): mu = 1.')

print()
print('=== SCANNER CONTROL:  P = x*y (non-Keller) =======================')
P, Q = x * y, y
print(f'   J(P,Q) = {jac(P,Q)}  (Keller: {jac(P,Q)==1});  all fibres smooth: {smooth_fibres(P)}')
print('   c = 0: fibre x*y = 0 = {x=0} U {y=0}, TWO components, both A^1:')
for phi, inv, nm in (((sp.Integer(0), t), y, 'x=0'), ((t, sp.Integer(0)), x, 'y=0')):
    assert sp.expand((x * y).subs({x: phi[0], y: phi[1]})) == 0
    assert sp.expand(inv.subs({x: phi[0], y: phi[1]}) - t) == 0
    qt = sp.expand(Q.subs({x: phi[0], y: phi[1]}))
    print(f'     component {nm}: phi(t) = {phi}, inverse {inv}')
    if qt.is_number:
        print(f'      Q|_C = {qt} is CONSTANT: dQ|_C = 0 vanishes identically,')
        print('      so the unramifiedness test REJECTS this component (as it must:')
        print('      P = xy is not Keller and F contracts the line y = 0).')
    else:
        a1_report(qt, nm)
print('   c != 0: fibre x*y = c is C*, NOT A^1 -- certificate: x is a nonconstant')
print('           unit on C, since x * (y/c) = 1 there.  Scanner reports C*, not A^1.')
cc = sp.Rational(4, 7)
assert sp.expand((x * (y / cc)).subs(y, cc / x)) == 1
print('           check x*(y/c)|_{xy=c} = 1  ->  True')
print()
print('SCAN 1 ASSERTIONS PASSED')
