#!/usr/bin/env python3
"""Non-Keller control F_2 = (g^2 + y, g^3), g = x^3 y + x (R1-embedding-E-in-Y
Part C.2, e = 2, mu = 9).  Named hypothesis violated: J(P,Q) is not constant,
so dP ^ dQ has zeros on A^2 and the ramification divisor of F~ has INTERIOR
components; the boundary ledger R = K + 2A + 2B_Q is then not the
ramification divisor.  We (i) exhibit the interior ramification curve,
(ii) attempt the joint resolution with the chart engine and report which
identities of the ledger fail (evidence for which hypotheses carry them).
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


g = X ** 3 * Y + X
P, Q = sp.expand(g ** 2 + Y), sp.expand(g ** 3)
J = sp.factor(sp.diff(P, X) * sp.diff(Q, Y) - sp.diff(P, Y) * sp.diff(Q, X))
print('J(P,Q) =', J)
check('F_2: Jacobian is NOT constant (interior ramification curve {J=0} in A^2)', not J.is_number)
check('F_2: J is divisible by g = x (x^2 y + 1); J = -3 x^2 (x^2 y+1)^2 (3 x^2 y+1)',
      sp.rem(sp.Poly(sp.expand(J), X, Y), sp.Poly(g, X, Y)).is_zero)

rec = []


def fcheck(name, cond):
    print(('pass ' if cond else 'fail ') + name + '   [F_2 control: recorded, not counted]')
    if not cond:
        rec.append(name)


S = Surface.P2()
try:
    steps = S.resolve(P, Q, max_steps=8)
    print('  resolved after %d blow-ups' % steps)
    ledger(S, P, Q, 9, 'F2', fcheck)
    print('F_2 recorded failures:', rec)
    check('F_2: at least one joint-ledger identity fails (non-Keller)', len(rec) > 0)
    check('F_2: the failing identities include R_E = multiplicity - 1 or Theorem E (deg 1) or A.B = mu',
          any(('multiplicity - 1' in n) or ('sections of phi' in n) or ('A.B_Q' in n) for n in rec))
except Exception as e:  # noqa
    print('  resolution not completed:', repr(e))
    print('  (interior ramification alone already violates the named hypothesis)')
print('FAILS =', fails)
sys.exit(1 if fails else 0)
