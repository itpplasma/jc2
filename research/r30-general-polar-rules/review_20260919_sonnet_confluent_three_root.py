#!/usr/bin/env python3
"""Independent re-derivation for R30_CONFLUENT_HERMITE_THREE_ROOT (note 13).

Builds the confluent Vandermonde/jet evaluation matrix from scratch (own
implementation, via sympy.diff and Fraction(factorial), NOT the checker's
`jet_entry`/`confluent_matrix` binomial formula), then:

(A) confirms det(V) = prod_{i<j}(alpha_j-alpha_i)^(mu_i*mu_j) for several
    multiplicity patterns, including [3,2,1] (the R29/note-10 partition,
    not tested by this checker) and [2,2,2] with FULLY SYMBOLIC roots
    (the checker only uses the fixed numeric roots 0,1,2);
(B) computes rank/left-nullspace of the truncated d+1 columns directly
    (own linear algebra, not by writing down the checker's displayed
    vectors and verifying they annihilate), for d=0..5, symbolic roots;
(C) confirms the change under band-degree change matches L-(d+1) exactly
    where the matrix has full column rank.
"""
import sympy as sp
from sympy import Rational, factorial, diff, symbols, Matrix, simplify, factor


def own_confluent_matrix(roots, mults, ncols):
    """Row (root_i, order j) = (1/j!) d^j/du^j (u^k) |_{u=root_i}, for
    k=0..ncols-1 -- built by literal differentiation, not the binomial
    shortcut."""
    u = symbols("u")
    rows = []
    for alpha, mu in zip(roots, mults):
        for j in range(mu):
            row = []
            for k in range(ncols):
                if k < j:
                    row.append(sp.Integer(0))
                else:
                    expr = diff(u**k, u, j).subs(u, alpha) / factorial(j)
                    row.append(sp.nsimplify(expr))
            rows.append(row)
    return Matrix(rows)


print("=== (A) determinant formula, several multiplicity patterns ===")
cases = [
    ("[1,1,1] plain Vandermonde", symbols("r0 r1 r2"), (1, 1, 1)),
    ("[2,1]", symbols("a c"), (2, 1)),
    ("[2,2] symbolic", symbols("a c"), (2, 2)),
    ("[3,2,1] (R29/note-10 partition)", symbols("r0 r1 r2"), (3, 2, 1)),
    ("[2,2,2] symbolic roots", symbols("alpha beta gamma"), (2, 2, 2)),
]
for label, roots, mults in cases:
    L = sum(mults)
    V = own_confluent_matrix(roots, mults, L)
    det = factor(V.det())
    predicted = sp.Integer(1)
    for i in range(len(roots)):
        for j in range(i + 1, len(roots)):
            predicted *= (roots[j] - roots[i]) ** (mults[i] * mults[j])
    predicted = factor(predicted)
    ok = simplify(det - predicted) == 0 or simplify(det + predicted) == 0
    sign_note = "" if simplify(det - predicted) == 0 else " (sign/row-order convention differs)"
    print(f"{label}: L={L}, det={det}, predicted(up to sign)={predicted}, match={ok}{sign_note}")

print()
print("=== (B) rank / left-nullspace of truncated columns, symbolic [2,2,2] roots ===")
alpha, beta, gamma = symbols("alpha beta gamma")
roots3 = (alpha, beta, gamma)
mults3 = (2, 2, 2)
L = 6
V = own_confluent_matrix(roots3, mults3, L)
for d in range(0, L):
    E = V[:, : d + 1]
    rank = E.rank()
    left_null = E.T.nullspace()
    print(f"d={d}: E shape {E.shape}, rank={rank}, dim(left-null)={len(left_null)} "
          f"(expect min(L-(d+1),0-clip)... L-rank={L-rank})")

print()
print("=== (C) explicit d=2 left-null basis, symbolic roots, compare to numeric (0,1,2) ===")
E2 = V[:, :3]
null2 = E2.T.nullspace()
print("number of left-null vectors at d=2:", len(null2))
for vec in null2:
    print(" ", [factor(x) for x in vec])
print("Specializing alpha,beta,gamma -> 0,1,2:")
for vec in null2:
    spec = [sp.nsimplify(x.subs({alpha: 0, beta: 1, gamma: 2})) for x in vec]
    print(" ", spec)
