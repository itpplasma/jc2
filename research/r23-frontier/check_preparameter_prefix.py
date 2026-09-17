#!/usr/bin/env python3
import json
import sympy as sp

r, s, delta, beta = sp.symbols('r s delta beta', nonzero=True)
C, Cp = sp.symbols('C Cp', nonzero=True)
p2, p2p, q2, q2p = sp.symbols('p2 p2p q2 q2p')
h, hp = sp.symbols('h hp')
checks = []


def ck(name, expr):
    ok = sp.simplify(expr) == 0
    checks.append({
        'name': name,
        'pass': bool(ok),
        'detail': str(sp.factor(expr)) if not ok else '',
    })
    if not ok:
        raise AssertionError(name + ': ' + str(sp.factor(expr)))


# Row-2 identity after p1=q1=0.
E2 = (
    r * delta * C**r * q2p
    - (s * delta - 2) * (r * C**(r - 1) * Cp) * q2
    + (r * delta - 2) * p2 * (beta * s * C**(s - 1) * Cp)
    - s * delta * p2p * (beta * C**s)
)
D2 = r * q2 - s * beta * C**(s - r) * p2
D2p = r * q2p - s * beta * (
    (s - r) * C**(s - r - 1) * Cp * p2 + C**(s - r) * p2p
)
L2 = C**(r - 1) * (delta * C * D2p - (s * delta - 2) * Cp * D2)
ck('row2_D2_identity', E2 - L2)

# The common-root value q2=(s/r) beta C^(s-r) p2 solves row 2.
q2cr = (s / r) * beta * C**(s - r) * p2
q2crp = (s / r) * beta * (
    (s - r) * C**(s - r - 1) * Cp * p2 + C**(s - r) * p2p
)
ck('row2_common_root_solution', E2.subs({q2: q2cr, q2p: q2crp}))

# Row-4 nonlinear forcing from the (2,2) interaction.
p2cr = C**(r - 1) * h
p2crp = (r - 1) * C**(r - 2) * Cp * h + C**(r - 1) * hp
q2cr = (s / r) * beta * C**(s - r) * p2cr
q2crp = (s / r) * beta * (
    (s - r) * C**(s - r - 1) * Cp * p2cr + C**(s - r) * p2crp
)
F22 = (r * delta - 2) * p2cr * q2crp - (s * delta - 2) * p2crp * q2cr
F22_expected = (
    s * beta * (s - r) / r
    * C**(s - r - 1)
    * p2cr
    * ((r * delta - 2) * Cp * p2cr - delta * C * p2crp)
)
ck('row4_forcing_factorization', F22 - F22_expected)

# Exact common-root particular solution for row 4.
D4 = beta * s * (s - r) / (2 * r) * C**(s - 2) * h**2
D4p = beta * s * (s - r) / (2 * r) * (
    (s - 2) * C**(s - 3) * Cp * h**2 + 2 * C**(s - 2) * h * hp
)
L4 = C**(r - 1) * (delta * C * D4p - (s * delta - 4) * Cp * D4)
ck('row4_common_root_particular', L4 + F22)

# Toric coordinate Jacobian.
t, z, W = sp.symbols('t z W', nonzero=True)
x = t * z
y = t**-2 * z**-1
Jtz = sp.diff(x, t) * sp.diff(y, z) - sp.diff(x, z) * sp.diff(y, t)
ck('toric_coordinate_jacobian', Jtz - t**-2 * z**-1)

# With z=zstar(t)+t^delta W, determinant gains t^delta.
zs = sp.Function('zs')
zW = zs(t) + t**delta * W
xW = t * zW
yW = t**-2 * zW**-1
JtW = sp.simplify(
    sp.diff(xW, t) * sp.diff(yW, W) - sp.diff(xW, W) * sp.diff(yW, t)
)
ck('scaled_coordinate_jacobian', sp.simplify(JtW - t**(delta - 2) / zW))

out = {
    'status': 'PASS',
    'checks': len(checks),
    'passed': sum(c['pass'] for c in checks),
    'failed': [c for c in checks if not c['pass']],
    'sympy_version': sp.__version__,
    'detail': checks,
    'scope': (
        'Exact symbolic checks for the R23 pre-parameter/common-root-prefix '
        'row identities; not a proof of JC2 or of the Newton-factor '
        'field-degree lemma.'
    ),
}
print(json.dumps(out, indent=2))
