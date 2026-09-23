#!/usr/bin/env python3
"""Independent symbolic check: dx^dy = -dt^dB/B for x=B/t^m, y=t^(m+1)/B,
for general integer m (used as Route-2 input for ord_D(dx^dy) at D0/E/M).
This is a separate symbolic derivation from control1_oracle.py's chain-rule
Jacobian identity, done via explicit wedge-product expansion.
"""
import sympy as sp

t, B, m = sp.symbols("t B m", positive=True)

x = B / t**m
y = t**(m + 1) / B

dx_dt = sp.diff(x, t)
dx_dB = sp.diff(x, B)
dy_dt = sp.diff(y, t)
dy_dB = sp.diff(y, B)

# dx^dy = (dx_dt*dy_dB - dx_dB*dy_dt) dt^dB
coeff = sp.simplify(dx_dt * dy_dB - dx_dB * dy_dt)
target = sp.simplify(-1 / B)

print("coefficient of dt^dB in dx^dy :", coeff)
print("claimed value -1/B            :", target)
print("difference (should be 0)      :", sp.simplify(coeff - target))
assert sp.simplify(coeff - target) == 0, "wedge identity FAILED"
print("wedge identity dx^dy=-dt^dB/B VERIFIED for general m")
