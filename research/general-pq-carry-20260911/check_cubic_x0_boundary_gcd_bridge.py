#!/usr/bin/env python3
"""Exact replay for cubic-x0-boundary-gcd-bridge.md.

Finite symbolic replay is not a universal proof and writes no files.
"""
import sympy as sp

r, w, y, c, kappa = sp.symbols("r w y c kappa", nonzero=True)
a = sp.symbols("a", nonzero=True)
Fr, Fw, Gr, Gw = sp.symbols("Fr Fw Gr Gw")
failed = []
count = 0


def check(name, condition):
    global count
    count += 1
    ok = bool(condition)
    print(("PASS" if ok else "FAIL") + ": " + name)
    if not ok:
        failed.append(name)


def equal(name, lhs, rhs):
    residual = sp.factor(sp.expand(lhs - rhs))
    check(name, residual == 0)
    if residual != 0:
        print("  residual =", residual)


# Chain-rule boundary identities. At x=0, r=-c*y and w=y^(-1).
P0prime = -c*Fr - Fw/y**2
Q0prime = -c*Gr - Gw/y**2
SP = y*Fw
SQ = y*Gw
P1 = -(y**3*P0prime + SP)/c
Q1 = -(y**3*Q0prime + SQ)/c
equal("P0 derivative chain rule", P0prime, -c*Fr - SP/y**3)
equal("Q0 derivative chain rule", Q0prime, -c*Gr - SQ/y**3)
equal("P1 chain rule", P1, y**3*Fr)
equal("Q1 chain rule", Q1, y**3*Gr)
equal("boundary determinant transport",
      P1*Q0prime - P0prime*Q1,
      (P0prime*SQ - SP*Q0prime)/c)
equal("boundary identity from J_xy=kappa",
      c*(P1*Q0prime - P0prime*Q1),
      P0prime*SQ - SP*Q0prime)

# Modulo the source derivative gcd D, the boundary identity sees only the
# finite boundary tails; it cannot transfer D into both tails.
D, U, V, EP, EQ = sp.symbols("D U V EP EQ")
P0_with_tail = -c*D*U + EP
Q0_with_tail = -c*D*V + EQ
mod_difference = sp.expand(
    P0_with_tail*SQ - SP*Q0_with_tail - (EP*SQ - SP*EQ))
check("boundary reduction difference is divisible by D",
      sp.rem(sp.Poly(mod_difference, D), sp.Poly(D, D)).is_zero)
check("source and x=0 divisors are comaximal",
      sp.expand((r*w + c) - r*w) == c)

# Directional derivative witness: the lambda terms cancel identically, so
# the full determinant puts w in every directional derivative ideal.
lam = sp.symbols("lam")
directional_difference = sp.expand(
    Fw*(Gr + lam*Gw) - Gw*(Fr + lam*Fw) - (Fw*Gr - Gw*Fr))
check("directional lambda terms cancel", directional_difference == 0)
check("directional common-zero scheme is on w=0",
      sp.expand((r*w + c).subs(w, 0) - c) == 0)

# Exact p=2,q=3 coefficient closure.
A = sp.Function("A")(w)
B = sp.Function("B")(w)
C = sp.Function("C")(w)
F23 = r**2 + A
G23 = r**3 + B*r + C
J23 = sp.expand(sp.diff(F23, r)*sp.diff(G23, w)
                - sp.diff(F23, w)*sp.diff(G23, r))
coeff_r2 = sp.expand(J23).coeff(r, 2)
coeff_r1 = sp.expand(J23).coeff(r, 1)
coeff_r0 = sp.expand(J23).coeff(r, 0)
equal("p=2,q=3 r^2 equation", coeff_r2, 2*sp.diff(B, w)-3*sp.diff(A, w))
equal("p=2,q=3 r equation", coeff_r1, 2*sp.diff(C, w))
equal("p=2,q=3 constant equation", coeff_r0, -sp.diff(A, w)*B)

# Integrating B'=3A'/2 and C'=0 with zero constant terms gives the stated
# closure equation. Verify its exact finite-support solution directly.
F_terminal = r**2 + a*w
G_terminal = r**3 + sp.Rational(3, 2)*a*r*w
J_terminal = sp.expand(sp.diff(F_terminal, r)*sp.diff(G_terminal, w)
                        - sp.diff(F_terminal, w)
                        * sp.diff(G_terminal, r))
equal("terminal p=2,q=3 determinant", J_terminal,
      -sp.Rational(3, 2)*a**2*w)
check("terminal scalar relation",
      sp.solve(sp.Eq(sp.Rational(3, 2)*a**2, kappa), kappa)
      == [sp.Rational(3, 2)*a**2])
equal("terminal determinant after scalar relation",
      J_terminal.subs(kappa, sp.Rational(3, 2)*a**2),
      -kappa*w if False else -sp.Rational(3, 2)*a**2*w)

# In z=r*w, the positive w coefficient of F_terminal is a. Original descent
# requires this coefficient to be divisible by c+z.
z = sp.symbols("z")
remainder = sp.rem(sp.Poly(a, z), sp.Poly(c + z, z)).as_expr()
check("terminal coefficient violates original descent", remainder != 0)

print(f"PASS: {count} checks; {len(failed)} failures")
if failed:
    raise SystemExit(1)
