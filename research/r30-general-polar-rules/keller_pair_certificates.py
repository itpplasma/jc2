#!/usr/bin/env python3
"""Exact generic-degree and inverse certificates for supplied QQ Keller pairs.

This module does NOT assert that all Keller pairs are invertible. It verifies
one supplied pair, without using any source-pencil cutoff. A resource limit
raises, never returns mathematical exclusion. No floating arithmetic is used.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from typing import Sequence
import sympy as sp

x, y, U, V = sp.symbols("x y U V")
FIELD = sp.QQ.frac_field(U, V)


class ResourceLimit(RuntimeError):
    """The certificate computation did not finish within its declared limits."""


@dataclass
class Budget:
    max_steps: int = 50000
    max_pairs: int = 5000
    max_basis: int = 128
    max_staircase_box: int = 10000
    steps: int = 0
    pairs: int = 0

    def step(self) -> None:
        self.steps += 1
        if self.steps > self.max_steps:
            raise ResourceLimit("Polynomial reduction step cap; no classification")

    def pair(self) -> None:
        self.pairs += 1
        if self.pairs > self.max_pairs:
            raise ResourceLimit("S-pair cap; no classification")


def _poly(f: sp.Expr) -> sp.Poly:
    return sp.Poly(f, x, y, domain=FIELD)


def _source(f: sp.Expr) -> sp.Expr:
    f = sp.sympify(f)
    if f.has(sp.Float):
        raise ValueError("Floating coefficients are not exact source data")
    try:
        return sp.Poly(f, x, y, domain=sp.QQ).as_expr()
    except (sp.PolynomialError, sp.CoercionFailed) as exc:
        raise ValueError("Require polynomials in x,y with rational coefficients") from exc


def _lt(f: sp.Poly) -> tuple[tuple[int, int], sp.Expr]:
    return f.terms(order="lex")[0]


def _term(m: tuple[int, int], c: sp.Expr = sp.Integer(1)) -> sp.Poly:
    return sp.Poly.from_dict({m: c}, (x, y), domain=FIELD)


def _divides(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return all(ai <= bi for ai, bi in zip(a, b))


def reduce_poly(f: sp.Poly, basis: Sequence[sp.Poly], budget: Budget
                ) -> tuple[list[sp.Poly], sp.Poly]:
    """Lex division with explicit quotients: f=sum(q_i*g_i)+remainder."""
    quotients = [_poly(0) for _ in basis]
    remainder = _poly(0)
    while not f.is_zero:
        budget.step()
        m, c = _lt(f)
        for i, g in enumerate(basis):
            gm, gc = _lt(g)
            if _divides(gm, m):
                t = _term((m[0]-gm[0], m[1]-gm[1]), c/gc)
                quotients[i] += t
                f -= t*g
                break
        else:
            t = _term(m, c)
            remainder += t
            f -= t
    return quotients, remainder


def _spair(f: sp.Poly, g: sp.Poly) -> tuple[sp.Poly, sp.Poly, sp.Poly]:
    fm, fc = _lt(f)
    gm, gc = _lt(g)
    lm = tuple(max(a, b) for a, b in zip(fm, gm))
    tf = _term((lm[0]-fm[0], lm[1]-fm[1]), 1/fc)
    tg = _term((lm[0]-gm[0], lm[1]-gm[1]), 1/gc)
    return tf*f-tg*g, tf, tg


@dataclass(frozen=True)
class GenericDegreeCertificate:
    p: sp.Expr
    q: sp.Expr
    basis: tuple[sp.Poly, ...]
    representations: tuple[tuple[sp.Poly, sp.Poly], ...]

    def as_json_data(self) -> dict:
        return {
            "coefficient_field": "QQ(U,V)", "variables": ["x", "y"],
            "order": "lex", "P": str(self.p), "Q": str(self.q),
            "basis": [str(g.as_expr()) for g in self.basis],
            "representations_in_P_minus_U_Q_minus_V": [
                [str(a.as_expr()), str(b.as_expr())]
                for a, b in self.representations],
        }


def construct_generic_certificate(p: sp.Expr, q: sp.Expr,
                                  budget: Budget | None = None
                                  ) -> GenericDegreeCertificate:
    """Tracked Buchberger, also usable on explicitly non-Keller controls."""
    p, q = _source(p), _source(q)
    budget = budget or Budget()
    generators = (_poly(p-U), _poly(q-V))
    basis: list[sp.Poly] = []
    reps: list[tuple[sp.Poly, sp.Poly]] = []

    def append(f: sp.Poly, rep: tuple[sp.Poly, sp.Poly]) -> None:
        quotients, rem = reduce_poly(f, basis, budget)
        if rem.is_zero:
            return
        r = [rep[0], rep[1]]
        for quotient, old in zip(quotients, reps):
            for k in range(2):
                r[k] -= quotient*old[k]
        lc = _lt(rem)[1]
        basis.append(rem.mul_ground(1/lc))
        reps.append((r[0].mul_ground(1/lc), r[1].mul_ground(1/lc)))
        if len(basis) > budget.max_basis:
            raise ResourceLimit("Basis size cap; no classification")

    append(generators[0], (_poly(1), _poly(0)))
    append(generators[1], (_poly(0), _poly(1)))
    pairs = list(combinations(range(len(basis)), 2))
    at = 0
    while at < len(pairs):
        budget.pair()
        i, j = pairs[at]
        at += 1
        s, ti, tj = _spair(basis[i], basis[j])
        rep = tuple(ti*reps[i][k]-tj*reps[j][k] for k in range(2))
        before = len(basis)
        append(s, rep)
        if len(basis) != before:
            pairs.extend((k, before) for k in range(before))
    return GenericDegreeCertificate(p, q, tuple(basis), tuple(reps))


def verify_generic_certificate(cert: GenericDegreeCertificate,
                               budget: Budget | None = None) -> dict:
    """Verify both ideal inclusions, Buchberger pairs, and the entire staircase.

    No reported dimension or producer success label is trusted. This verifier
    is separate from the producer but is NOT an independent mathematical review.
    """
    budget = budget or Budget()
    p, q = _source(cert.p), _source(cert.q)
    basis, reps = cert.basis, cert.representations
    if not basis or len(basis) != len(reps) or any(g.is_zero for g in basis):
        raise ValueError("Malformed basis/representation certificate")
    if any(g.gens != (x, y) or g.domain != FIELD for g in basis):
        raise ValueError("Wrong coefficient field or polynomial variables")
    generators = (_poly(p-U), _poly(q-V))
    for g, (a, b) in zip(basis, reps):
        if g != a*generators[0]+b*generators[1]:
            raise ValueError("Basis membership identity failed")
    for generator in generators:
        if not reduce_poly(generator, basis, budget)[1].is_zero:
            raise ValueError("Original generator not in the certified ideal")
    for i, j in combinations(range(len(basis)), 2):
        budget.pair()
        s, _, _ = _spair(basis[i], basis[j])
        if not reduce_poly(s, basis, budget)[1].is_zero:
            raise ValueError("Buchberger S-pair identity failed")
    leading = [_lt(g)[0] for g in basis]
    if (0, 0) in leading:
        raise ValueError("Empty generic fiber; no dominant pair classification")
    xb = [i for i, j in leading if j == 0]
    yb = [j for i, j in leading if i == 0]
    if not xb or not yb:
        raise ValueError("The generic ideal is not certified zero-dimensional")
    nx, ny = min(xb), min(yb)
    if nx*ny > budget.max_staircase_box:
        raise ResourceLimit("Standard-monomial box cap; no classification")
    staircase = [(i, j) for i in range(nx) for j in range(ny)
                 if not any(_divides(lm, (i, j)) for lm in leading)]
    kappa = sp.expand(sp.diff(p, x)*sp.diff(q, y)-sp.diff(p, y)*sp.diff(q, x))
    is_keller = bool(kappa != 0 and not kappa.free_symbols)
    return {"generic_degree": len(staircase), "standard_monomials": staircase,
            "basis_size": len(basis), "S_pairs_verified": len(basis)*(len(basis)-1)//2,
            "jacobian": str(kappa), "is_keller": is_keller}


def certify_keller_pair(p: sp.Expr, q: sp.Expr, *,
                       budget: Budget | None = None) -> tuple[dict, GenericDegreeCertificate]:
    """Certify an actual inverse or a genuine noninvertible Keller pair.

    Non-Keller maps, rational mates, and exhausted computations are rejected.
    No successful degree>1 Keller example is supplied by this module.
    """
    p, q = _source(p), _source(q)
    kappa = sp.expand(sp.diff(p, x)*sp.diff(q, y)-sp.diff(p, y)*sp.diff(q, x))
    if kappa == 0 or kappa.free_symbols:
        raise ValueError("Not a polynomial Keller pair: constant nonzero Jacobian required")
    budget = budget or Budget()
    cert = construct_generic_certificate(p, q, budget)
    result = verify_generic_certificate(cert, budget)
    if result["generic_degree"] > 1:
        result["status"] = "CERTIFIED_NONINVERTIBLE_KELLER_PAIR"
        return result, cert
    rx = reduce_poly(_poly(x), cert.basis, budget)[1].as_expr()
    ry = reduce_poly(_poly(y), cert.basis, budget)[1].as_expr()
    rx, ry = sp.cancel(rx), sp.cancel(ry)
    if (rx.free_symbols | ry.free_symbols) & {x, y}:
        raise ValueError("Degree-one staircase failed to reconstruct rational inverse")
    try:
        rx = sp.Poly(rx, U, V, domain=sp.QQ).as_expr()
        ry = sp.Poly(ry, U, V, domain=sp.QQ).as_expr()
    except (sp.PolynomialError, sp.CoercionFailed) as exc:
        raise ValueError("Birational-Keller polynomiality consistency check failed") from exc
    identities = [
        rx.subs({U: p, V: q}, simultaneous=True)-x,
        ry.subs({U: p, V: q}, simultaneous=True)-y,
        p.subs({x: rx, y: ry}, simultaneous=True)-U,
        q.subs({x: rx, y: ry}, simultaneous=True)-V,
    ]
    if any(sp.expand(eq) != 0 for eq in identities):
        raise ValueError("At least one of the four inverse identities failed")
    result.update(status="CERTIFIED_POLYNOMIAL_AUTOMORPHISM",
                  inverse_x=str(rx), inverse_y=str(ry), inverse_identities_verified=4)
    return result, cert


def certify_native_positive(p: sp.Expr, outcome: dict, *,
                            budget: Budget | None = None
                            ) -> tuple[dict, GenericDegreeCertificate]:
    """Consume only a native_mate_pencil POLYNOMIAL_MATE outcome.

    The reported status is not evidence: polynomiality, the full Jacobian,
    generic degree and the inverse identities are all checked again here.
    """
    if outcome.get("status") != "POLYNOMIAL_MATE" or "rational_mate" not in outcome:
        raise ValueError("The native output is not an explicit polynomial-positive pair")
    return certify_keller_pair(p, outcome["rational_mate"], budget=budget)
