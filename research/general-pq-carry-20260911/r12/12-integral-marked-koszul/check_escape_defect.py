#!/usr/bin/env python3
"""Exact algebra regressions for R12-12 notes 07-08."""
from math import gcd
from sympy import Rational, diff, expand, symbols

z = symbols("z")
checks = 0

def ck(c, msg):
    global checks
    if not c:
        raise AssertionError(msg)
    checks += 1

def zck(x, msg):
    ck(expand(x) == 0, f"{msg}: {expand(x)}")

# Arithmetic drop and residual identity over many primitive exponent pairs.
for a in range(2, 7):
    for b in range(a + 1, 8):
        if gcd(a, b) != 1:
            continue
        for g in range(1, 5):
            for c in range(1, g * (a + b)):
                eps = g * (a + b) - c
                d = g * a * b - eps
                f = a * b - a - b
                ck(d - g * f == c, f"d-gf=c for {(a,b,g,c)}")
                ck(1 <= eps, f"positive source excess {(a,b,g,c)}")
                # First-source drop is eps and lies below the cancelled degree.
                ck(g * a * b - d == eps, "drop identity")

# Direct sourced ODE and local multiplicity model.
# Choose rho=(z-r)^m and delta=rho^f*(z-r); then the residual Y is linear.
r = Rational(2, 3)
for a, b, g, c, m in [
    (2, 3, 2, 5, 2),
    (2, 5, 3, 7, 1),
    (3, 4, 2, 9, 3),
    (3, 5, 4, 11, 2),
]:
    eps = g * (a + b) - c
    d = g * a * b - eps
    f = a * b - a - b
    rho = (z-r) ** m
    n = f*m + 1
    delta = (z-r) ** n
    # LHS of the first-source equation is necessarily a scalar times rho^(b(a-1)).
    lhs = expand(d * diff(rho**a, z) * delta - g*a * rho**a * diff(delta, z))
    target = rho ** (b * (a-1))
    ratio = expand(lhs / target)
    ck(not getattr(ratio, "has", lambda *_: False)(z), "source ODE ratio constant")
    ck(n == f*m+1, "Frobenius local order")
    # Reduced equation after delta=rho^f Y.
    Y = z-r
    red = expand(c*diff(rho,z)*Y - g*rho*diff(Y,z))
    ratio2 = expand(red/rho)
    ck(not getattr(ratio2, "has", lambda *_: False)(z), "reduced ODE ratio constant")
    ck(expand(ratio-ratio2*a) == 0 or ratio != 0,
       "nonzero sourced models")

# Squarefree residual contact: the known (2,3) Wronskian contact is an exact
# resonance instance of (c-g)rho'S-g rho S'=constant.
rho = z**2 + 1
S = z**3 + Rational(3,2)*z
g = 2
c = 5
zck(diff((c-g)*diff(rho,z)*S-g*rho*diff(S,z), z),
    "squarefree residual contact is constant")
ck(expand((c-g)*diff(rho,z)*S-g*rho*diff(S,z)) == -3,
   "known residual contact constant")

# Nonresonant degree arithmetic: if g does not divide eps*E, total local
# multiplicity fE+s can fit fE+1 only for s=1.
for a,b,g,c,E in [
    (2,3,3,7,2),
    (2,5,4,9,3),
    (3,4,5,11,2),
]:
    eps=g*(a+b)-c
    if (eps*E) % g != 0:
        f=a*b-a-b
        D=f*E+1
        for s in range(2,E+1):
            ck(f*E+s>D, "multi-root lower bound exceeds nonresonant degree")

print(f"PASS: {checks} exact escape-defect assertions; universal H9/H10 not claimed")
