#!/usr/bin/env python3
"""Falsification phase (1)-(2) of CI-04b: explicit joint resolutions X~ for
  M1  (x + y^2, y)                      automorphism, mu = 1
  M2  (x + y^2, y + (x + y^2)^2)        automorphism, mu = 1 (review's M1)
  M3  (x, y + x^2)                      automorphism, mu = 1
  L2  (-x^{-2}/2, x^3 y) on G_m x A^1   localized Keller, mu = 2 (NOT a plane)
and the identities (a)-(d) of the target.  The non-Keller F_2 is handled in
check_nonkeller_F2.py.  Exit 0 iff every check that is EXPECTED to pass
passes and every named hypothesis violation of L2 is detected.
"""
import sys
import sympy as sp
from blowup_engine import Surface, X, Y
from joint_ledger import ledger

fails = 0


def check(name, cond):
    global fails
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails += 1


def run(label, S, P, Q, mu):
    print('== %s: P = %s, Q = %s, mu = %d' % (label, P, Q, mu))
    steps = S.resolve(P, Q)
    print('  resolved after %d blow-ups' % steps)
    return ledger(S, P, Q, mu, label, check)


# M1
P1 = X + Y ** 2
d1 = run('M1', Surface.P2(), P1, Y, 1)
# M2 (review's refutation of (E.2)): n_{E'} > n_E along the corner neighbour
P2 = X + Y ** 2
Q2 = Y + P2 ** 2
d2 = run('M2', Surface.P2(), P2, Q2, 1)
data2, S2info = d2[0], d2[3]
ps = S2info['Ps']
check('M2: exactly one P-pole section with n = 1', len(ps) == 1 and data2[ps[0]]['n'] == 1)
# M3
d3 = run('M3', Surface.P2(), X, Y + X ** 2, 1)

# L2: localized Keller control, source G_m x A^1, mu = a = 2.
print('== L2: localized Keller (-x^-2/2, x^3 y) on G_m x A^1 (expected violations)')
loc_fails = []


def lcheck(name, cond):
    print(('pass ' if cond else 'fail ') + name + '   [L2 control: recorded, not counted]')
    if not cond:
        loc_fails.append(name)


S = Surface.P1xP1_Gm()
PL, QL = -X ** (-2) / 2, X ** 3 * Y
steps = S.resolve(PL, QL)
print('  resolved after %d blow-ups' % steps)
dl = ledger(S, PL, QL, 2, 'L2', lcheck)
names = [n for n in loc_fails]
check('L2 violates the plane hypothesis: intersection form NOT unimodular / boundary not a Z-basis',
      any('unimodular' in n for n in names))
check('L2 violates K^2 = 10 - r (r counts dependent boundary curves)',
      any('K^2 = 10 - r' in n for n in names))
check('L2 violates Theorem E conclusion (a P-pole component of phi-degree 2) or (D1)',
      any('sections of phi' in n for n in names) or any('horizontal/vertical' in n for n in names))
print('L2 recorded failures:', names)
print('FAILS =', fails)
sys.exit(1 if fails else 0)
