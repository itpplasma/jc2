#!/usr/bin/env python3
"""Independent exact checks for R10-10 note 09.

The all-d proof is in the note.  This script checks the universal quartic
norm in a nontrivial polynomial control and the scalar/differential
normalizations used after the two factor norms are identified.
"""

import sympy as sp


def must_zero(name, expr):
    value = sp.factor(sp.together(expr))
    if value != 0:
        raise AssertionError(f"{name}: {value}")
    print(f"PASS {name}")


z, s, xi, u = sp.symbols("z s xi u", nonzero=True)
m = u*xi
b = xi**2
P = z**4 + u*z**3 - z**2 + u*z
C = z**3 + u*z**2 - z + u

# Nontrivial degree-two control for the universal norm theorem.
q = s**2 + m
R = sp.expand(P**2 + m - 2*xi*C)
D = sp.expand(
    q**4 - 2*m*q**3 + 4*b*s*q**2
    - 8*m*b*s**2*q - 16*b**2*s**3
)
res = sp.resultant(P-s, R, z)
must_zero("Res(P-s,R)=D in d=2 control", res-D)

# Exact scalar bookkeeping after A=lambda*A_H and
# B=(3/(8*lambda))*B_K.
lam, AH, AHp, BK, qq = sp.symbols("lam AH AHp BK qq", nonzero=True)
L = 3*qq**2 - 3*m*qq + 2*b*s
B_from_A = 4*s*lam*AHp - 6*lam*AH + L
BK_formula = (32*lam**2/sp.Integer(3))*s*AHp - 16*lam**2*AH + (8*lam/sp.Integer(3))*L
must_zero(
    "transported differential normalization",
    BK_formula - (8*lam/sp.Integer(3))*B_from_A,
)

# Product normalization: A_H * B_K = D follows exactly from
# D=(8/3)AB, A=lambda*A_H, B=3 B_K/(8 lambda).
D_symbol = sp.Rational(8,3)*(lam*AH)*(sp.Rational(3,8)/lam*BK)
must_zero("product normalization", D_symbol-AH*BK)

# Logarithmic-derivative moments at the marked origin.
# A(0)=-m^2/4, A'(0)=b, A''(0)=-6b.
A0 = -m**2/sp.Integer(4)
A1 = b
A2 = -6*b
tr1 = sp.simplify(-A1/A0)
tr2 = sp.simplify((A1/A0)**2 - A2/A0)
must_zero("H first reciprocal moment", tr1-4/u**2)
must_zero("H second reciprocal moment", tr2-(16/u**4-24/u**2))

print("5 PASS, 0 FAIL")
