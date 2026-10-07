#!/usr/bin/env python3
"""Exact controls for the first polar-quotient grading adapter."""
import hashlib
import json
import platform
from pathlib import Path

import sympy as sp

X, Y, U, V, t, z = sp.symbols("X Y U V t z")
checks = []


def zero(name, expr):
    assert sp.cancel(sp.expand(expr)) == 0, name
    checks.append(name)


def delta(f, a):
    return sp.expand(sp.diff(f, X)*sp.diff(a, Y)-sp.diff(f, Y)*sp.diff(a, X))


for m, k in [(2, 2), (3, 2), (2, 3), (5, 4)]:
    P = X+Y**m
    Q = Y+P**k
    F = sp.diff(P, Y)
    zero(f"constant Jacobian {m},{k}", delta(P, Q)-1)
    expected_P = m*(m-1)*Y**(m-2)
    expected_Q = k*m*(m-1)*P**(k-1)*Y**(m-2)
    zero(f"first Hamiltonian derivative {m},{k}", delta(P, F)-expected_P)
    zero(f"mate Hamiltonian derivative {m},{k}", delta(Q, F)-expected_Q)
    assert sp.rem(delta(P, F), F, Y) != 0
    assert sp.rem(delta(Q, F), F, Y) != 0
    zero(f"reduced first polar obstruction {m},{k}", delta(P, Y).subs(Y, 0)-1)
    zero(f"reduced mate polar obstruction {m},{k}", delta(Q, Y).subs(Y, 0)-k*X**(k-1))
    r, w = sp.symbols("r w")
    invY = w-r**k
    invX = r-invY**m
    zero(f"inverse left X {m},{k}", invX.subs({r: P, w: Q})-X)
    zero(f"inverse left Y {m},{k}", invY.subs({r: P, w: Q})-Y)
    zero(f"inverse right P {m},{k}", P.subs({X: invX, Y: invY}, simultaneous=True)-r)
    zero(f"inverse right Q {m},{k}", Q.subs({X: invX, Y: invY}, simultaneous=True)-w)
    checks.append(f"neither Hamiltonian preserves the full or reduced polar ideal {m},{k}")

# A positive ideal-preservation control, and an explicit negative one.
Glinear = X+Y
zero("Y-linear output preserves its polar ideal", delta(Glinear, sp.diff(Glinear, Y)))
G = X**2*Y-2*X*Y**3+X+Y**5-Y**2
F = sp.diff(G, Y)
H = Y-X*Y**2+sp.Rational(5, 2)*Y**4
zero("stronger control retains the full polar identity",
     sp.diff(G, X)*sp.diff(H, Y)+4*Y**2*F-1)
assert sp.rem(delta(G, F), F, Y) != 0
checks.append("nonsingular mixed-sign control has no delta_G on the polar quotient")

# Reconstruct the actual mixed-sign symbol relation from the chart.
chartY = t**2*z-t
chartX = 1/t+chartY**2
zero("initial coordinate product is minus one", sp.limit(chartX*chartY, t, 0)+1)
domain = sp.groebner([U*V+1], U, V)
zero("unit relation before ordinary-degree degeneration", domain.reduce(U*V+1)[1])
initial = sp.groebner([U*V], U, V)
assert initial.reduce(U)[1] == U
assert initial.reduce(V)[1] == V
zero("nonzero symbols have zero product after degeneration", initial.reduce(U*V)[1])
checks.append("ordinary initial relation preserves each symbol and destroys their unit product")

# Grading compatibility and divergence do not produce an LND kernel.
D = lambda a: sp.expand(X*sp.diff(a, X)-Y*sp.diff(a, Y))
zero("invariant product without invariant factors", D(X*Y))
assert D(X) == X and D(Y) == -Y
zero("abstract field is divergence free", sp.diff(X, X)+sp.diff(-Y, Y))
zero("abstract field is Hamiltonian up to sign", D(X)+delta(X*Y, X))
for n in range(1, 6):
    value = X
    for _ in range(n):
        value = D(value)
    assert value == X
checks.append("iterates witness the non-LND factor-closure control")

print(json.dumps({
    "status": "PASS", "coefficient_field": "Q", "python": platform.python_version(),
    "sympy": sp.__version__, "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "scope": "exact controls; arbitrary m,k proof and universal criterion are in result.md",
    "checks": checks,
}, indent=2))
