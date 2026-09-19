#!/usr/bin/env python3
"""Extra check for R30_TWO_SMOOTH_HERMITE_LEAKAGE: does allowing C to be
CUBIC (c0+c1 u+c2 u^2+c3 u^3, s^2 band) remove the obstruction, as note 11's
own text claims in words ("If C is allowed degree three, its four Hermite
data are freely interpolable")?  Independent Hensel + linsolve, gamma!=0
legal instance."""
import sympy as sp

u, s, x = sp.symbols("u s x")
h, gamma, delta, lam = sp.symbols("h gamma delta lam", nonzero=True)
c0, c1, c2, c3 = sp.symbols("c0 c1 c2 c3")

A = sp.expand(u**2 * (u - h) ** 2)
B = sp.expand(u * (u - h) * (gamma * u + delta))
C = c0 + c1 * u + c2 * u**2 + c3 * u**3
Psi = sp.expand(A + s * B + s**2 * C + s**3 * lam)


def own_hensel_contacts(root):
    local = sp.expand(Psi.subs(u, root + x))
    Fx = sp.diff(local, x)
    a2 = sp.factor(sp.Rational(1, 2) * sp.diff(Fx, x).subs({x: 0, s: 0}))
    branch = [sp.Integer(0)]
    for n in range(1, 4):
        cur = sum(branch[j] * s**j for j in range(len(branch)))
        resid = sp.expand(Fx.subs(x, cur)).coeff(s, n)
        branch.append(sp.cancel(-resid / (2 * a2)))
    xseries = sum(branch[j] * s**j for j in range(1, 4))
    phi = sp.expand(local.subs(x, xseries))
    g_expr = sp.expand(4 * phi - s * sp.diff(phi, s))
    return {n: sp.factor(g_expr.coeff(s, n)) for n in (2, 3)}


g0 = own_hensel_contacts(sp.Integer(0))
gh = own_hensel_contacts(h)
unknowns = (c0, c1, c2, c3)
rows, rhs = [], []
for gg in (g0, gh):
    for n in (2, 3):
        expr = sp.expand(gg[n])
        row = [sp.diff(expr, v) for v in unknowns]
        const = sp.simplify(expr - sum(row[i] * unknowns[i] for i in range(4)))
        rows.append(row)
        rhs.append(-const)
A_mat = sp.Matrix(rows)
b_vec = sp.Matrix(rhs)
print("rank(A) (cubic C, 4x4) =", A_mat.rank())
subs_legal = {h: 1, gamma: 1, delta: 1, lam: 1}
sol = sp.linsolve((A_mat.subs(subs_legal), b_vec.subs(subs_legal)), list(unknowns))
print("solution for (h,gamma,delta,lam)=(1,1,1,1), cubic C:", sol)
