#!/usr/bin/env python3
"""Independent re-derivation for R30_TWO_SMOOTH_HERMITE_LEAKAGE (note 11).

Built from scratch: derives g1,g2,g3 by its own Hensel expansion (not by
importing the checker's `local_contacts`), then tests the K_C obstruction as
a LINEAR-SYSTEM CONSISTENCY question (rank(A) vs rank(A|b)) rather than by
evaluating the note's own displayed left-null-vector formula, using Sympy's
own `linsolve`/rank routines.
"""
import sympy as sp

u, s, x = sp.symbols("u s x")
h, gamma, delta, lam = sp.symbols("h gamma delta lam", nonzero=True)
c0, c1, c2 = sp.symbols("c0 c1 c2")  # unknown quadratic C = c0+c1*u+c2*u^2

A = sp.expand(u**2 * (u - h) ** 2)
B = sp.expand(u * (u - h) * (gamma * u + delta))
C = c0 + c1 * u + c2 * u**2
Psi = sp.expand(A + s * B + s**2 * C + s**3 * lam)


def own_hensel_contacts(root):
    """Independent order-by-order Hensel solve of Psi_u=0 near `root`,
    written from scratch (own recursion, own variable names), returning
    g1,g2,g3 as functions of c0,c1,c2 and the model parameters."""
    local = sp.expand(Psi.subs(u, root + x))
    Fx = sp.diff(local, x)
    a2 = sp.Rational(1, 2) * sp.diff(Fx, x).subs({x: 0, s: 0})
    a2 = sp.factor(a2)
    branch = [sp.Integer(0)]
    for n in range(1, 4):
        cur = sum(branch[j] * s**j for j in range(len(branch)))
        resid = sp.expand(Fx.subs(x, cur)).coeff(s, n)
        vn = sp.cancel(-resid / (2 * a2))
        branch.append(vn)
    xseries = sum(branch[j] * s**j for j in range(1, 4))
    phi = sp.expand(local.subs(x, xseries))
    g_expr = sp.expand(4 * phi - s * sp.diff(phi, s))
    return {n: sp.factor(g_expr.coeff(s, n)) for n in (1, 2, 3)}


g_at_0 = own_hensel_contacts(sp.Integer(0))
g_at_h = own_hensel_contacts(h)

print("=== (A) own Hensel-derived g1,g2,g3 (root 0 and root h) ===")
for label, gg in (("root=0", g_at_0), ("root=h", g_at_h)):
    print(label, {n: gg[n] for n in (1, 2, 3)})

# g1 vanishes identically at both roots since B(0)=B(h)=0 is built in.
assert sp.factor(g_at_0[1]) == 0 and sp.factor(g_at_h[1]) == 0

# Build the 4x3 linear system A_mat . (c0,c1,c2) = b from g2=g3=0 at both
# roots, by solving each g2=0,g3=0 equation for the *linear-in-c* part
# (c0,c1,c2 appear linearly in g2,g3 since C is added at s^2, i.e. Psi is
# affine in C's coefficients).
unknowns = (c0, c1, c2)
rows = []
rhs = []
for gg in (g_at_0, g_at_h):
    for n in (2, 3):
        expr = sp.expand(gg[n])
        row = [sp.diff(expr, v) for v in unknowns]
        const = sp.simplify(expr - sum(row[i] * unknowns[i] for i in range(3)))
        rows.append(row)
        rhs.append(-const)  # want expr == 0  =>  row.c == -const

A_mat = sp.Matrix(rows)
b_vec = sp.Matrix(rhs)
print()
print("=== (B) 4x3 coefficient matrix (rows: g2@0,g3@0,g2@h,g3@h) ===")
sp.pprint(A_mat)
rankA = A_mat.rank()
print("rank(A) =", rankA)

aug = A_mat.row_join(b_vec)
rank_aug = aug.rank()
print("rank([A|b]) =", rank_aug)
consistent_generic = sp.simplify(rankA - rank_aug)
print("rank(A) - rank([A|b]) (0 means generically consistent) =", consistent_generic)

# Consistency functional: the (unique, since corank 1) left-null vector of A
# applied to b must vanish for a solution to exist.
left_null = A_mat.T.nullspace()
assert len(left_null) == 1
z = left_null[0]
residual = sp.factor(sp.simplify((z.T * b_vec)[0]))
print("left-null vector z =", list(z))
print("z . b (obstruction, should be proportional to K_C) =", residual)

K_C_expected = sp.factor(-2 * gamma * h**3 * lam / (delta * (delta + gamma * h)))
ratio = sp.simplify(residual / K_C_expected)
print("residual / K_C_expected =", ratio, " (should be a nonzero constant)")

print()
print("=== (C) direct linsolve attempt: legal random instance, gamma!=0 ===")
subs_legal = {h: 1, gamma: 1, delta: 1, lam: 1}
A_num = A_mat.subs(subs_legal)
b_num = b_vec.subs(subs_legal)
sol = sp.linsolve((A_num, b_num), list(unknowns))
print("solution set for (h,gamma,delta,lam)=(1,1,1,1):", sol, "(expect EmptySet)")

print()
print("=== (D) direct linsolve attempt: gamma=0 stratum (degree-2 B) ===")
subs_deg2 = {h: 1, gamma: 0, delta: 1, lam: 1}
A_num2 = A_mat.subs(subs_deg2)
b_num2 = b_vec.subs(subs_deg2)
sol2 = sp.linsolve((A_num2, b_num2), list(unknowns))
print("solution set for gamma=0, (h,delta,lam)=(1,1,1):", sol2, "(expect a unique solution)")
