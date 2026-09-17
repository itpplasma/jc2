#!/usr/bin/env python3
"""Exact finite regressions for note 10.

This checks only the displayed quadratic-cubic identities. It is not a JC2
certificate and does not prove the universal conductor theorem.
"""
import sympy as S

W, omega, beta, b, a, eps, R0 = S.symbols(
    "W omega beta b a eps R0", nonzero=True
)

checks = []

def check(name, expr):
    ok = S.simplify(expr) == 0
    checks.append((name, ok))
    if not ok:
        raise AssertionError(f"{name}: {S.factor(expr)}")

A = W**2
g = beta*W**2 + b
B = W*g
P = A + a*eps
Q = B + S.Rational(3, 2)*beta*a*W*eps

di = S.expand(Q**2 - P*(beta*P+b)**2)
check("terminal component", B**2 - A*(beta*A+b)**2)
check("first transverse coefficient", S.expand(di).coeff(eps, 1) + a*b*g)

subs_node = {b: -beta*omega**2}
u = -S.Rational(3, 4)*a/omega*eps
v = +S.Rational(3, 4)*a/omega*eps
W1 = omega + u
W2 = -omega + v

G1 = S.expand(beta*(W1**2+a*eps)+b).subs(subs_node)
g1 = S.expand(beta*W1**2+b).subs(subs_node)
g2 = S.expand(beta*W2**2+b).subs(subs_node)

check("target-node factor coefficient", S.expand(G1).coeff(eps, 1) + S.Rational(1,2)*beta*a)
check("intrinsic conductor branch +", S.expand(g1).coeff(eps, 1) + S.Rational(3,2)*beta*a)
check("intrinsic conductor branch -", S.expand(g2).coeff(eps, 1) + S.Rational(3,2)*beta*a)

h1 = S.expand(-a*b*g1*R0).subs(subs_node)
h2 = S.expand(-a*b*g2*R0).subs(subs_node)
expected = S.Rational(3,2)*beta*a**2*b*R0
check("raw companion branch +", S.expand(h1).coeff(eps,1) - expected.subs(subs_node))
check("raw companion branch -", S.expand(h2).coeff(eps,1) - expected.subs(subs_node))

print(f"{sum(ok for _, ok in checks)}/{len(checks)} PASS")
for name, ok in checks:
    print(f"PASS {name}" if ok else f"FAIL {name}")
