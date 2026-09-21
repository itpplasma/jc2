#!/usr/bin/env sage
"""Clean-room exact oracle for the nonlinear collar test.

The author implementation works in C[x,y] and asks SymPy for the Jacobian
coefficient equations.  This oracle reconstructs the collar space as a
Laurent-coefficient kernel, transports the bracket to (t,z), and computes an
independent Groebner basis over QQ.  The identity is

    {P,Q}_{x,y}=1  <=>  P_t Q_z - P_z Q_t + t = 0,

because det(d(t,z)/d(x,y))=-t^(-1).
"""

from sage.all import *
import argparse
import hashlib
import json


def ambient_monomials(degree):
    return [(i, j) for j in range(degree + 1)
            for i in range(degree + 1 - j)]


def add_term(dst, key, value):
    if value:
        dst[key] = dst.get(key, 0) + QQ(value)
        if dst[key] == 0:
            del dst[key]


def g_power(g, n):
    out = {0: QQ(1)}
    for _ in range(n):
        new = {}
        for e0, c0 in out.items():
            for e1, c1 in g.items():
                new[e0 + e1] = new.get(e0 + e1, 0) + c0 * c1
        out = {e: c for e, c in new.items() if c}
    return out


def substituted_monomial(i, j, a, m):
    """Dictionary for t^(-i) (t^m+t^(a+1)z)^j."""
    out = {}
    # g=t^m; q factors select the z part.
    for q in range(j + 1):
        et = -i + m * (j - q) + (a + 1) * q
        add_term(out, (et, q), binomial(j, q))
    return out


def collar_kernel(degree, a, m):
    mons = ambient_monomials(degree)
    expansions = [substituted_monomial(i, j, a, m) for i, j in mons]
    keys = sorted({k for e in expansions for k in e if k[0] < 0})
    constraints = matrix(QQ, [[e.get(k, 0) for e in expansions] for k in keys])
    return mons, keys, constraints, constraints.right_kernel()


def transformed_basis(degree, a, m, S):
    mons, keys, constraints, kernel = collar_kernel(degree, a, m)
    # Individual ambient monomials can have negative t powers even though the
    # kernel combination cancels them.  Build in a Laurent ring first, then
    # coerce the cancelled result into the ordinary polynomial ring S.
    L = LaurentPolynomialRing(S.base_ring(), names=("t", "z"))
    t, z = L.gens()
    basis = []
    for vector in kernel.basis():
        expr = L.zero()
        for coeff, (i, j) in zip(vector, mons):
            for (et, ez), value in substituted_monomial(i, j, a, m).items():
                expr += L(coeff * value) * t**et * z**ez
        if any(et < 0 or ez < 0 for (et, ez), value in expr.dict().items()):
            raise ValueError("collar kernel basis retained a negative exponent")
        st, sz = S.gens()
        converted = S.zero()
        for (et, ez), value in expr.dict().items():
            converted += S(value) * st**et * sz**ez
        basis.append(converted)
    return mons, keys, constraints, basis


def coefficient_equations(expr, coefficient_ring, constant_only=False):
    # expr is in coefficient_ring[t,z], with coefficients in QQ[p,q].
    if constant_only:
        return [expr.dict().get((0, 0), coefficient_ring.base_ring().zero())]
    return [value for key, value in expr.dict().items()]


def transported_linear_span(basis, S):
    """Independent linear check: does the wedge image contain -t?"""
    t, z = S.gens()
    determinants = []
    for i in range(len(basis)):
        for j in range(i + 1, len(basis)):
            determinants.append(basis[i].derivative(t) * basis[j].derivative(z)
                                - basis[i].derivative(z) * basis[j].derivative(t))
    keys = sorted({key for determinant in determinants
                   for key in determinant.dict()})
    columns = matrix(QQ, [[determinant.dict().get(key, 0)
                           for determinant in determinants] for key in keys])
    target = vector(QQ, [-1 if tuple(key) == (1, 0) else 0 for key in keys])
    return {
        "bracket_count": len(determinants),
        "output_dim": len(keys),
        "bracket_rank": int(columns.rank()),
        "augmented_rank": int(columns.augment(target).rank()),
        "constant_in_linear_span": columns.rank() == columns.augment(target).rank(),
    }


def run(a, m, degree):
    C = PolynomialRing(QQ, [f"p{i}" for i in range(11)]
                       + [f"q{i}" for i in range(11)], order="degrevlex")
    S = PolynomialRing(C, names=("t", "z"))
    t, z = S.gens()
    mons, keys, constraints, basis = transformed_basis(degree, a, m, S)
    p = C.gens()[:len(basis)]
    q = C.gens()[len(basis):2 * len(basis)]
    F = sum(S(p[i]) * basis[i] for i in range(len(basis)))
    G = sum(S(q[i]) * basis[i] for i in range(len(basis)))
    # {F,G}_{x,y}=1 iff F_t G_z-F_z G_t + t = 0.
    transported = F.derivative(t) * G.derivative(z) \
        - F.derivative(z) * G.derivative(t) + t
    equations = coefficient_equations(transported, C)
    groebner = C.ideal(equations).groebner_basis()
    unit = len(groebner) == 1 and groebner[0] == 1

    # Check every reconstructed basis element really has no negative t term.
    basis_integral = []
    for expr in basis:
        basis_integral.append(all(et >= 0 for (et, ez), value in expr.dict().items()))

    return {
        "a": a,
        "m": m,
        "degree": degree,
        "ambient_dim": len(mons),
        "constraint_rows": len(keys),
        "constraint_rank": int(constraints.rank()),
        "integral_dim": len(basis),
        "integral_basis_tz": [str(expr) for expr in basis],
        "equations": len(equations),
        "variables": int(2 * len(basis)),
        "linear_span": transported_linear_span(basis, S),
        "transported_groebner_basis": [str(g) for g in groebner],
        "transported_groebner_is_unit": bool(unit),
        "all_reconstructed_basis_integral": all(basis_integral),
        "ambient_positive_bracket_xy": int(1),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", type=int, default=2)
    parser.add_argument("--m", type=int, default=2)
    parser.add_argument("--degree", type=int, default=4)
    parser.add_argument("--output")
    args = parser.parse_args()
    result = run(args.a, args.m, args.degree)
    payload = {
        "schema": 1,
        "arithmetic": "QQ exact via Sage/libSingular",
        "sage": str(version()),
        "result": result,
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"),
                           default=str).encode()
    payload["payload_sha256"] = hashlib.sha256(canonical).hexdigest()
    text = json.dumps(payload, indent=2, sort_keys=True, default=str) + "\n"
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(text)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
