#!/usr/bin/env python3
"""Exact regression oracles for R10-09's universal *auxiliary* theorems.

Predictions were committed before execution in 00-working-packet.md and
notes 01--03. Finite controls do NOT prove universal H10. The mathematical
proofs are the all-parameter identities in those notes. No network access.
Run: python3 check_universal_adjoint.py   (requires SymPy)
"""
from __future__ import annotations

from itertools import combinations, product
from math import comb
import sys
import sympy as sp

u, t, x, y, Y, z, eps, kap, a = sp.symbols("u t x y Y z eps kappa a")
COUNT = 0
GROUPS: dict[str, int] = {}


def check(ok: object, label: str, group: str) -> None:
    global COUNT
    if not bool(ok):
        raise AssertionError(label)
    COUNT += 1
    GROUPS[group] = GROUPS.get(group, 0) + 1


def equal(left: sp.Expr, right: sp.Expr, label: str, group: str) -> None:
    check(sp.cancel(sp.expand(left - right)) == 0, label, group)


def matrix_equal(left: sp.MatrixBase, right: sp.MatrixBase,
                 label: str, group: str) -> None:
    check(left.shape == right.shape and all(
        sp.cancel(sp.expand(v)) == 0 for v in left - right), label, group)


def laurent(expr: sp.Expr, variables: tuple[sp.Symbol, ...]) -> dict[tuple[int, ...], sp.Expr]:
    """Exact finite Laurent dictionary; coefficient symbols are permitted."""
    ans: dict[tuple[int, ...], sp.Expr] = {}
    expr = sp.expand(expr)
    if expr == 0:
        return ans
    for term in sp.Add.make_args(expr):
        powers = term.as_powers_dict()
        exponents = tuple(int(powers.get(v, 0)) for v in variables)
        coeff = term
        for v, e in zip(variables, exponents):
            coeff /= v ** e
        coeff = sp.cancel(coeff)
        if any(coeff.has(v) for v in variables):
            raise ValueError("Expression is not a finite Laurent polynomial")
        ans[exponents] = sp.expand(ans.get(exponents, 0) + coeff)
    return {k: c for k, c in ans.items() if c != 0}


def coefficient(expr: sp.Expr, variable: sp.Symbol, power: int) -> sp.Expr:
    return laurent(expr, (variable,)).get((power,), sp.S.Zero)


def raw_lattice(r: int, U: int, V: int, rho: int, h: int) -> list[tuple[int, int]]:
    return [(i, rho * i - h * b) for i in range(r * U + 1)
            for b in range(r * V + 1)]


def target_lattice(m: int, n: int, U: int, V: int, rho: int, h: int) -> list[tuple[int, int]]:
    return [(i, rho * (i + 1) - h * (b + 1) - 1)
            for i in range((m + n) * U) for b in range((m + n) * V)]


def jacobian(F: sp.Expr, G: sp.Expr, first: sp.Symbol, second: sp.Symbol) -> sp.Expr:
    return sp.expand(sp.diff(F, first) * sp.diff(G, second)
                     - sp.diff(F, second) * sp.diff(G, first))


def raw_matrix(F: sp.Expr, columns: list[tuple[int, int]],
               rows: list[tuple[int, int]]) -> sp.Matrix:
    row_index = {row: k for k, row in enumerate(rows)}
    L = sp.zeros(len(rows), len(columns))
    for c, (q, j) in enumerate(columns):
        for (p, i), f in laurent(F, (u, t)).items():
            value = (p * j - i * q) * f
            if value != 0:
                slot = (p + q - 1, i + j - 1)
                if slot not in row_index:
                    raise AssertionError(f"Missing target row {slot}")
                L[row_index[slot], c] += value
    return L


def cofactor_row(T: sp.MatrixBase, I: tuple[int, ...], J: tuple[int, ...], k: int) -> tuple[sp.Expr, sp.Matrix]:
    r = len(I)
    row = sp.zeros(1, T.rows)
    if r == 0:
        row[0, k] = 1
        return sp.S.One, row
    P = T.extract(I, J)
    det = P.det()
    row[0, k] = det
    correction = T.extract([k], J) * P.adjugate()
    for j, i in enumerate(I):
        row[0, i] -= correction[0, j]
    return det, row


def truncated_power(U0: sp.Expr, exponent: sp.Rational, length: int) -> sp.Expr:
    """Binomial polynomial modulo Y**length, from the definition."""
    if coefficient(U0, Y, 0) != 1:
        raise ValueError("Normalized series needs constant coefficient one")
    result = sp.S.Zero
    term = sp.S.One
    for k in range(length):
        result += sp.binomial(exponent, k) * term
        term = sp.Poly(sp.expand(term * (U0 - 1)), Y).rem(sp.Poly(Y ** length, Y)).as_expr()
    return sp.Poly(sp.expand(result), Y).rem(sp.Poly(Y ** length, Y)).as_expr()


def raw_and_residue_controls() -> None:
    group = "raw/source/transpose/residue"
    m, n, U, V = 2, 3, 1, 1
    # Complete source rectangle; the upper y row is the genuine pure mark.
    P = 2 * x ** 2 * y ** 2 + x ** 2 * y - 3 * x * y + 2 * y + x ** 2 - x + 3
    for h in (1, 2, 3):
        rho = h + 1
        columns = raw_lattice(n, U, V, rho, h)
        rows = target_lattice(m, n, U, V, rho, h)
        F = sp.expand(P.subs({x: 1 + u * t ** rho, y: t ** (-h)}))
        L = raw_matrix(F, columns, rows)
        check(len(columns) == (n * U + 1) * (n * V + 1), "raw count", group)
        check(len(rows) == (m + n) ** 2 * U * V, "target count", group)
        check((0, rho - h - 1) in rows, "source slot retained", group)
        check(all((j - rho * i) % h == 0 for i, j in columns), "raw character", group)
        check(all((s - rho * r - rho + 1) % h == 0 for r, s in rows), "target character", group)
        check(all((rho * (r + 1) - (s + 1)) % h == 0 for r, s in rows), "density character", group)
        # Independent oracle: differentiate in the ORIGINAL source plane.
        for c, (q, j) in enumerate(columns):
            b = (rho * q - j) // h
            Q = (x - 1) ** q * y ** b
            source_J = jacobian(P, Q, x, y)
            oracle = sp.expand(-h * t ** (rho - h - 1)
                               * source_J.subs({x: 1 + u * t ** rho, y: t ** (-h)}))
            actual = laurent(oracle, (u, t))
            check(set(actual).issubset(rows), "source oracle target envelope", group)
            matrix_equal(L[:, c], sp.Matrix([actual.get(r, 0) for r in rows]),
                         "raw column vs original-plane oracle", group)
        # Exact forward and inverse source-binomial dictionaries.
        B = sp.zeros(len(columns))
        C = sp.zeros(len(columns))
        source_slots = [(i, b) for i in range(n * U + 1) for b in range(n * V + 1)]
        for row, (aa, bb) in enumerate(source_slots):
            for c, (kk, jj) in enumerate(columns):
                if jj == rho * kk - h * bb and kk >= aa:
                    B[row, c] = (-1) ** (kk - aa) * comb(kk, aa)
        for row, (kk, jj) in enumerate(columns):
            for c, (aa, bb) in enumerate(source_slots):
                if jj == rho * kk - h * bb and kk <= aa:
                    C[row, c] = comb(aa, kk)
        matrix_equal(B * C, sp.eye(len(columns)), "inverse binomial dictionary", group)
        matrix_equal(C * B, sp.eye(len(columns)), "forward binomial dictionary", group)
        check(B.det() == 1 and C.det() == 1, "unimodular dictionaries", group)
        # A full mark block, not an independently assigned endpoint gauge.
        T = B.col_join(L)
        mu = sp.Matrix(1, B.rows, [((i * 3 + 1) % 7) - 3 for i in range(B.rows)])
        ell = sp.Matrix(1, L.rows, [((i * 5 + 2) % 11) - 5 for i in range(L.rows)])
        fd = laurent(F, (u, t))
        weights = {r: ell[0, k] for k, r in enumerate(rows)}
        recurrence = sp.Matrix(1, len(columns), [
            (mu * B)[0, c] + sum((p * j - i * q) * f
              * weights.get((p + q - 1, i + j - 1), 0)
              for (p, i), f in fd.items()) for c, (q, j) in enumerate(columns)])
        matrix_equal(mu.row_join(ell) * T, recurrence, "complete transpose recurrence", group)
        # Sparse differential test keeps symbolic expansion small but all exponents honest.
        chosen = [0, 3, 7, len(rows) - 1]
        sparse = {rows[i]: sp.Integer(i + 1) for i in chosen}
        Omega = sum(c * u ** (-r - 1) * t ** (-s - 1) for (r, s), c in sparse.items())
        G = 1 + u * t ** rho + 2 * t ** (-h) + u ** 2 * t ** (2 * rho - h)
        J = jacobian(F, G, u, t)
        lhs = laurent(Omega * J, (u, t)).get((-1, -1), 0)
        rhs = -laurent(G * jacobian(F, Omega, u, t), (u, t)).get((-1, -1), 0)
        equal(lhs, rhs, "formal integration-by-parts adjoint sign", group)
        equal(lhs, sum(c * laurent(J, (u, t)).get(r, 0) for r, c in sparse.items()),
              "finite residue equals coefficient covector", group)
        check(max(r + 1 for r, _ in rows) == (m + n) * U, "u0 pole bound", group)
        check(max(s + 1 for _, s in rows) == rho * (m + n) * U - h, "t0 pole bound", group)
        check(max(1 - s for _, s in rows) == h * (m + n) * V - rho + 2,
              "t infinity pole bound including dt", group)
        zero = raw_matrix(sp.Integer(1), columns, rows)
        check(zero == sp.zeros(*zero.shape) and zero.rows == len(rows), "zero source row not discarded", group)


def cofactor_controls() -> None:
    group = "cofactors/rank-strata"
    symbols = sp.symbols("a0:6")
    T = sp.Matrix(3, 2, symbols)
    b = sp.Matrix(sp.symbols("b0:3"))
    for r in range(3):
        for I in combinations(range(3), r):
            for J in combinations(range(2), r):
                for k in set(range(3)) - set(I):
                    Delta, ell = cofactor_row(T, I, J, k)
                    for j in range(2):
                        value = 0 if j in J else T.extract((*I, k), (*J, j)).det()
                        equal((ell * T)[0, j], value, "bordered column minor", group)
                    augment = T[:, list(J)].row_join(b)
                    equal((ell * b)[0], augment.extract((*I, k), range(r + 1)).det(),
                          "bordered source minor with affine b", group)
    # Exhaustive tiny field-valued controls: rank oracle independent of cofactor construction.
    controls = [(sp.Matrix(2, 1, tv), sp.Matrix(bv))
                for tv in product((-1, 0, 1), repeat=2)
                for bv in product((-1, 0, 1), repeat=2)]
    controls += [(sp.Matrix([[1, 2], [2, 4], [0, 0]]), sp.Matrix([1, 2, 1])),
                 (sp.Matrix([[0, 1], [1, 0], [1, 1]]), sp.Matrix([2, 3, 5])),
                 (sp.Matrix([[0, 1], [1, 0], [1, 1]]), sp.Matrix([2, 3, 6]))]
    for A, source in controls:
        rank = A.rank()
        inconsistent = A.row_join(source).rank() > rank
        found = False
        if rank < A.rows:
            for I in combinations(range(A.rows), rank):
                for J in combinations(range(A.cols), rank):
                    P = A.extract(I, J)
                    det = P.det() if rank else 1
                    if det == 0:
                        continue
                    for k in set(range(A.rows)) - set(I):
                        _, ell = cofactor_row(A, I, J, k)
                        matrix_equal(ell * A, sp.zeros(1, A.cols), "exact field annihilation", group)
                        source_value = (ell * source)[0]
                        if source_value:
                            lam = ell / source_value
                            equal((lam * source)[0], 1, "normalized source pairing", group)
                            found = True
        check(found == inconsistent, "all inconsistent field fibres covered", group)
    # Affine-mark cancellation defeats checking the Jacobian source slot alone.
    A = sp.Matrix([1, 1]); source = sp.Matrix([1, kap]); lam = sp.Matrix([[1, -1]])
    matrix_equal(lam * A, sp.zeros(1, 1), "affine trap adjoint", group)
    equal((lam * source)[0], 1 - kap, "affine mark source correction", group)
    check(A.row_join(source.subs(kap, 1)).rank() == A.rank(), "affine trap soluble at nonzero source", group)


def ring_and_endpoint_controls() -> None:
    group = "reduced/nonreduced/endpoint"
    A = sp.Matrix([a, 0]); source = kap * sp.Matrix([1, a])
    equal((sp.Matrix([[0, 1 / a]]) * source)[0], kap, "reduced nonzero stratum pairing", group)
    matrix_equal(sp.Matrix([[0, 1 / a]]) * A, sp.zeros(1, 1), "reduced nonzero stratum kernel", group)
    equal((sp.Matrix([[1, 0]]) * source.subs(a, 0))[0], kap, "new rank-zero source pairing", group)
    check(A.T.nullspace() == [sp.Matrix([0, 1])], "generic kernel misses rank-zero covector", group)
    g = sp.symbols("g")
    f1, f2 = a * g - kap, -kap * a
    equal(-kap * f1 - g * f2, kap ** 2, "reduced polynomial inconsistency certificate", group)
    equal(-(kap + eps * g) * (eps * g - kap) + g ** 2 * eps ** 2,
          kap ** 2, "nilpotent polynomial certificate", group)
    T = sp.Matrix([[1, eps], [eps, 0]])
    lam = sp.Matrix([[-eps, 1]])
    check(all(sp.rem(sp.expand(v), eps ** 2, eps) == 0 for v in lam * T),
          "rank-one chart over dual numbers", group)
    equal((lam * sp.Matrix([0, kap]))[0], kap, "dual-number unit source evaluation", group)
    check(sp.rem(eps, eps ** 2, eps) != 0, "geometric rank zero is not exact rank zero", group)
    # Legal block elimination and full affine source transport.
    P = sp.Matrix([[2, 1], [1, 1]]); Q = sp.Matrix([1, 3]); R = sp.Matrix([[1, 2], [3, 1]])
    H = sp.Matrix([1, 2]); S = R * P.inv() * Q + H
    T = P.row_join(Q).col_join(R.row_join(S))
    nu = sp.Matrix([[-2, 1]])
    lam = (-nu * R * P.inv()).row_join(nu)
    b = sp.Matrix(sp.symbols("c0:4"))
    shifted = b[2:, :] - R * P.inv() * b[:2, :]
    matrix_equal(lam * T, sp.zeros(1, 3), "Schur adjoint lifts all columns", group)
    equal((lam * b)[0], (nu * shifted)[0], "Schur affine source preserved", group)
    # Unitriangular orbit basis; no free ordinary Taylor enlargement.
    lam0 = sp.symbols("lambda")
    for D in range(1, 5):
        C = sp.Matrix(D + 1, D + 1, lambda i, j: comb(j, i) * (-lam0) ** (j - i) if i <= j else 0)
        Ci = sp.Matrix(D + 1, D + 1, lambda i, j: comb(j, i) * lam0 ** (j - i) if i <= j else 0)
        matrix_equal(C * Ci, sp.eye(D + 1), "orbit binomial inverse", group)
    delta, aa, bb = sp.symbols("delta aa bb")
    sparse_row = sp.expand(aa + bb * (1 + delta) ** 2)
    equal(sparse_row.coeff(delta, 1), 2 * sparse_row.coeff(delta, 2), "sparse Taylor relation", group)
    # H5 normalization oracle directly from each original-plane row monomial.
    X, e = sp.symbols("X e")
    for q, v, D in [(0, 1, 3), (2, 3, 4), (1, 5, 2)]:
        for r in range(D + 1):
            Prow = u ** q * (u - 1) ** (v + r)
            B = sp.cancel(e ** (q + v + D) * Prow.subs(u, 1 / e))
            transported = (1 + X) ** (v + D) * B.subs(e, X / (1 + X))
            equal(transported, X ** (D - r), "full H5 reversal factor", group)


def bottom_controls() -> None:
    group = "normalized-bottom/finite-precision"
    m, n, U, V, tau = 2, 3, 1, 1, sp.Integer(2)
    P = tau * x ** 2 * y ** 2 + x ** 2 * y - 3 * x * y + 2 * y + x ** 2 - x + 3
    for h in (1, 2, 3):
        rho = h + 1
        qq = sp.Rational(rho - h, h * m * V)
        length = (m + n) * V
        F0 = sp.expand(P.subs({x: 1, y: Y ** (-1)}))
        A1 = sp.expand(sp.diff(P, x).subs({x: 1, y: Y ** (-1)}))
        U0 = sp.expand(Y ** (m * V) * F0 / tau)
        V1 = sp.expand(Y ** (m * V) * A1 / tau)
        S0 = truncated_power(U0, qq, length)
        Sm = truncated_power(U0, qq - 1, length)
        equal(S0, sp.series(U0 ** qq, Y, 0, length).removeO(), "independent series coefficient oracle", group)
        columns = raw_lattice(n, U, V, rho, h)
        rows = target_lattice(m, n, U, V, rho, h)
        F = sp.expand(P.subs({x: 1 + u * t ** rho, y: t ** (-h)}))
        L = raw_matrix(F, columns, rows)
        beta = sp.Matrix(1, len(rows), [coefficient(S0, Y, (rho - h - 1 - s) // h)
                         if i == 0 else 0 for i, s in rows])
        source = sp.zeros(len(rows), 1)
        source[rows.index((0, rho - h - 1))] = -h * kap
        equal((beta * source)[0], -h * kap, "bottom source normalized without scalar root", group)
        check(beta[0, rows.index((0, rho - h - 1))] == 1, "bottom source coefficient one", group)
        check(all(beta[0, k] == 0 for k, (i, s) in enumerate(rows) if i > 0 or s > rho - h - 1),
              "bottom cochain support", group)
        for c, (ij, tj) in enumerate(columns):
            by = (rho * ij - tj) // h
            Q = (x - 1) ** ij * y ** by
            G0 = sp.expand(Q.subs({x: 1, y: Y ** (-1)}))
            B1 = sp.expand(sp.diff(Q, x).subs({x: 1, y: Y ** (-1)}))
            # Independent oracle: expand the THREE u-linear factors of G F_t W.
            moment_integrand = (B1 * h * Y * sp.diff(F0, Y) * S0
                + G0 * (rho * A1 + h * Y * sp.diff(A1, Y)) * S0
                + G0 * h * Y * sp.diff(F0, Y) * qq * Sm * V1)
            moment1 = coefficient(moment_integrand, Y, -1)
            equal((beta * L)[0, c], -moment1, "bottom transgression vs direct moment product", group)
        # Nilpotent coefficient specialization remains meaningful and root-free.
        Unil = 1 + eps * Y + Y ** 2
        nilseries = truncated_power(Unil, qq, length)
        check(coefficient(nilseries, Y, 0) == 1 and not nilseries.has(tau ** qq),
              "formal coefficients over nilpotent base need no scalar root", group)
        # Hostile exact-source pair: not the H9 marked face.
        d = h * m * V; aa = rho - h
        hostile_F = t ** (-d) + u * t ** rho; hostile_G = kap * t ** (-h)
        equal(jacobian(hostile_F, hostile_G, u, t), -h * kap * t ** (aa - 1),
              "hostile actual source survives bottom cochain", group)
        Wfirst = t ** (-aa) * (1 + qq * u * t ** (rho + d))
        actual_M = laurent(hostile_G * sp.diff(hostile_F, t) * Wfirst, (u, t))
        residue_M = sum(c0 * u ** ui for (ui, ti), c0 in actual_M.items() if ti == -1)
        equal(residue_M, h * kap * u, "hostile moment nonzero slope is consistent", group)


def character_budget_controls() -> None:
    group = "whole-orbit-character-budget"
    for r in range(2, 6):
        for d in range(1, r):
            for M in range(1, 5):
                E = sp.expand(z ** d * sum(sp.binomial(-sp.Rational(d, r), k)
                                     * (z ** r - 1) ** k for k in range(M)))
                check(sp.degree(E, z) == r * (M - 1) + d, "sharp character degree", group)
                check(all(k[0] % r == d for k, c in sp.Poly(E, z).terms()), "exact global character", group)
                check(sp.rem(E - 1, (z - 1) ** M, z) == 0, "flattened jet at orbit representative", group)
                check(sp.rem(sp.diff(E, z), (z ** r - 1) ** (M - 1), z) == 0,
                      "derivative jets on ENTIRE orbit", group)
                if r == 2:
                    check(sp.degree(E, z) == 2 * M - 1, "two-sheet character matches selector cost", group)
    for M in range(1, 6):
        check(sp.degree(sp.Integer(1), z) == 0, "trivial character has zero cost", group)
    # Exact two-sheet residue-pairing example: alpha=dz/(z^2-1), residues +/-1/2.
    E = z
    equal(sp.residue(E / (z ** 2 - 1), z, 1) + sp.residue(E / (z ** 2 - 1), z, -1),
          2 * sp.residue(1 / (z ** 2 - 1), z, 1), "whole-orbit character pairing retains source", group)


def main() -> int:
    raw_and_residue_controls()
    cofactor_controls()
    ring_and_endpoint_controls()
    bottom_controls()
    character_budget_controls()
    for group, nchecks in GROUPS.items():
        print(f"{group}: {nchecks} PASS")
    print(f"TOTAL: {COUNT} PASS, 0 FAIL")
    print("Scope: exact regression controls for auxiliary proofs; universal H10 NOT proved.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, ValueError) as exc:
        print(f"FAIL after {COUNT} checks: {exc}", file=sys.stderr)
        raise
