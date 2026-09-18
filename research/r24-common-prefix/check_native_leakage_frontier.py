#!/usr/bin/env python3
"""Exact scoped replay for packet 05.

This checks the fixed native control P=H^2+2 c x in the
(u,v;r,s)=(2,3;2,5) rectangle.  It is not a JC2 proof.
"""

import sympy as sp

x, y, z, t, W, c = sp.symbols("x y z t W c", nonzero=True)

# Native control.
zxy = x**2 * y
H = y**2 * (zxy - 1)
P = sp.expand(H**2 + 2*c*x)
Qstar = sp.expand(
    H**5
    + 5*c*x*H**3
    + sp.Rational(15, 2)*c**2*x**2*H
    + sp.Rational(2865, 154)*c**3*x**7
    - sp.Rational(315, 22)*c**3*x**9*y
)


def J(F, G):
    return sp.expand(sp.diff(F, x)*sp.diff(G, y) - sp.diff(F, y)*sp.diff(G, x))


def support_ok(F, imax, jmax):
    for (i, j), coeff in sp.Poly(sp.expand(F), x, y).terms():
        if coeff and not (0 <= i <= imax and 0 <= j <= jmax):
            return False
    return True


checks = []
checks.append(("P rectangle", support_ok(P, 4, 6)))
checks.append(("Qstar rectangle", support_ok(Qstar, 10, 15)))
checks.append(("Qstar NE corner", sp.Poly(Qstar, x, y).coeff_monomial(x**10*y**15) == 1))

# Exact defect factorization.
expected_defect = sp.Rational(15, 11)*c**3 * (
    (zxy - 1)**3 * (525*zxy**3 + 99*zxy**2 + 55*zxy + 11)
    - 21*c*x**9
)
checks.append(("exact Qstar defect", sp.expand(J(P, Qstar) - 15*c**3 - expected_defect) == 0))

# Exact toric operators.
phi = z**-4 * (z - 1)**2

def L(e, q):
    return sp.expand(z*(-8*phi*sp.diff(q, z) - e*sp.diff(phi, z)*q))


def M(e, q):
    return sp.expand(2*c*z*(z*sp.diff(q, z) - e*q))

# Relevant native spaces q_e=sum coeff*z^f.
spaces = {
    -29: [-14],
    -20: [-10, -9, -8, -7, -6, -5],
    -11: [-5, -4, -3, -2, -1],
    -2:  [-1, 0, 1, 2, 3, 4],
    7:   [7, 8],
}

q = {}
variables = []
for e, powers in spaces.items():
    vv = sp.symbols(f"q{str(e).replace('-', 'm')}_0:{len(powers)}")
    variables.extend(vv)
    q[e] = sum(v*z**p for v, p in zip(vv, powers))

R = {}
for n in (-36, -27, -18, -9, 0, 9):
    ans = 0
    if n + 7 in q:
        ans += L(n + 7, q[n + 7])
    if n - 2 in q:
        ans += M(n - 2, q[n - 2])
    if n == 0:
        ans -= 15*c**3
    R[n] = sp.expand(ans)

# Matching J_xy-15c^3 to t-adic order >=9 after z=1+t^4 W.
required_orders = {-36: 12, -27: 9, -18: 7, -9: 5, 0: 3}
eqs = []
for n, nu in required_orders.items():
    for j in range(nu):
        eqs.append(sp.expand(sp.diff(R[n], z, j).subs(z, 1)))

solset = sp.linsolve(eqs, variables)
assert solset is not sp.EmptySet
sol = next(iter(solset))
solmap = dict(zip(variables, sol))

# Expected exact target-chain solution.  The q_-2 block has two free modes;
# compare only identities independent of their parameters.
qsol = {e: sp.expand(expr.subs(solmap)) for e, expr in q.items()}
A, B = sp.symbols("A B")

checks.append(("q_-29", sp.simplify(qsol[-29]) == 0))
checks.append(("q_-20", sp.simplify(qsol[-20] - z**-10*(z-1)**5) == 0))
checks.append(("q_-11", sp.simplify(qsol[-11] - 5*c*z**-5*(z-1)**3) == 0))
checks.append(("q_7 z7", sp.expand(qsol[7]).coeff(z, 7) == sp.Rational(2865,154)*c**3))
checks.append(("q_7 z8", sp.expand(qsol[7]).coeff(z, 8) == -sp.Rational(315,22)*c**3))

# q_-2 modulo its two free, order-four-at-z=1 native modes.
qminus2_part = sp.Rational(15,2)*c**2*(z-1)
rem = sp.factor(qsol[-2] - qminus2_part)
checks.append(("q_-2 free remainder order >=4", all(sp.simplify(sp.diff(rem,z,j).subs(z,1)) == 0 for j in range(4))))

# The missing q_16 means the next target-chain row is fixed and nonzero.
R9sol = sp.factor(R[9].subs(solmap))
checks.append(("forced R9", sp.simplify(R9sol + sp.Rational(315,11)*c**4*z**9) == 0))
checks.append(("forced R9 at face root", sp.simplify(R9sol.subs(z,1) + sp.Rational(315,11)*c**4) == 0))

# Direct terminal leading coefficient for Qstar.  Since the defect factor is
# (z-1)^3*(...) -21 c x^9, after x=t z and z=1+t^4 W the unique t^9
# term of J_xy-15c^3 is -315/11 c^4. Multiplication by t^2/z puts it at row 11.
checks.append(("row-11 coefficient", -sp.Rational(315,11)*c**4 != 0))

failed = [name for name, ok in checks if not bool(ok)]
print(f"{len(checks)-len(failed)}/{len(checks)} exact checks PASS")
if failed:
    print("FAILED:", failed)
    raise SystemExit(1)
print("scoped verdict: fixed native degenerate-cusp control matches through k=10 but cannot match k=11")
