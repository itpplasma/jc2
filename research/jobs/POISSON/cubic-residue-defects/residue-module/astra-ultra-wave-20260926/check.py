#!/usr/bin/env python3
"""Exact direct-Jacobian oracle; no finite probe is an all-degree proof."""
import signal
import sympy as s

signal.alarm(120)
y, z, q, w = s.symbols('y z q w')
v = s.Integer(2)
A = w-v
B = w+1
C = w**2+1
E = w**3-w
H = w**3*(w-1)
native = H/q**2+q**3*A**3+q**2*A**2*B+q*A*C+E
F = s.expand(native.subs({q: 1/z, w: v+y*z}))
assert s.denom(s.cancel(F)) == 1
assert C.subs(w, 0)*v != 0
p = F.subs(z, 0)
dp = s.diff(p, y)

def jac(f, g):
    return s.expand(s.diff(f,y)*s.diff(g,z)-s.diff(f,z)*s.diff(g,y))

# Direct positive, negative and deliberately sign-mutated controls.
assert jac(y**3+z**2, -y/2) == z
assert s.rem(s.Integer(1), 3*y**2, y) == 1
assert jac(y**3+z**2, y/2) != z

checks = []
eps = F-p
for N in (1, 2, 3, 4):
    for residue in (1, 2):
        M = 3*N if residue == 1 else 3*N+2
        R = s.integrate(dp**M, y)
        assert s.degree(R, y) % 3 == residue
        term = R
        jet = R
        for k in range(1, N+1):
            term = s.cancel(s.diff(term, y)/dp)
            assert s.denom(term) == 1
            jet += term*eps**k/s.factorial(k)
        # This oracle differentiates the actual polynomial, rather than
        # checking that recurrence output satisfies the generating recurrence.
        actual = s.Poly(jac(F, jet), z)
        assert all(actual.nth(k) == 0 for k in range(N))
        checks.append((N, residue, s.degree(R, y)))
print('PASS: chart identity; positive/negative/mutated controls; direct homogeneous jets', checks)
