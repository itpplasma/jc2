"""Exact control for packet 04: both-polar leading-layer failure."""

import sympy as sp

x, y, z, w = sp.symbols("x y z w")

H = y**2 - x**3 - 2*x
W = y*H**2

def jac(f, g):
    return sp.expand(sp.diff(f, x)*sp.diff(g, y) - sp.diff(f, y)*sp.diff(g, x))

J = sp.factor(jac(H, W))

Htop = y**2 - x**3
Wtop = y*Htop**2
Jtop = sp.factor(jac(Htop, Wtop))

sub = sp.expand(J.subs({x: z**-2, y: z**-3 + z + z**6*w}))
const = sp.expand(sub).coeff(z, 0)

print("PREDICTION: J(H,W)=-(3*x**2+2)*H**2")
print("PREDICTION: J(Htop,Wtop)=0")
print("PREDICTION: substituted J has z^0 coefficient -3")
print("J =", J)
print("Jtop =", Jtop)
print("constant =", const)

ok = (
    sp.expand(J + (3*x**2 + 2)*H**2) == 0
    and Jtop == 0
    and sp.simplify(const + 3) == 0
)
print("PASS" if ok else "FAIL")
raise SystemExit(0 if ok else 1)
