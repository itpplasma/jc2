#!/usr/bin/env python3
"""Exact encoding of the classical degree constraints and of the
approximate-root ansatz algebra, with an independent oracle for each.

Two independent things are checked.

A. PARAMETER CONSTRAINTS. The U5/RNS survivor is P = H^r + U, Q = beta H^s + V
   with H = x^u y^v, U,V in the closed rectangles minus the northeast corners.
   Then deg P = r(u+v), deg Q = s(u+v) and, since gcd(r,s)=1,
   gcd(deg P, deg Q) = u+v. The classical bounds therefore restrict (u,v,r,s).
   Sources, read in the primary text (literature/ggv-2017-shape.pdf,
   literature/gghv-2022-degree.pdf):
     - Heitmann 1990, reproved elementarily by GGV 2017 section 6:
       gcd(deg P, deg Q) >= 16 for any counterexample.
     - GGV 2017 abstract: gcd(deg P, deg Q) != 2p for any prime p.
     - GGV 2017 section 7: B = 16 or B > 20, where B is the MINIMUM of the gcd
       over all counterexamples. This constrains the minimum, not each pair;
       both readings are enumerated separately below.
     - GGHV 2022 abstract: every pair with max(deg P, deg Q) < 125 is discarded
       except (72,108) and (108,72).

B. ANSATZ ALGEBRA. The approximate-root identity and the no-exact-power lemma
   of docs/critical-review-20260917.md section 4, verified symbolically rather
   than trusted from the hand derivation.

Oracle: every enumeration is recomputed by a second, independently written
predicate; every symbolic identity is checked by expansion on explicit
polynomials AND by an independent recomputation of the Jacobian from partial
derivatives. Exit 0 and "status": "PASS" only if all checks agree.
"""
from __future__ import annotations

import json
import sys
from math import gcd
from pathlib import Path

import sympy as sp

CHECKS: list[tuple[str, bool]] = []


def check(name: str, ok: bool) -> None:
    CHECKS.append((name, bool(ok)))


# ---------------------------------------------------------------- A. parameters
def is_twice_prime(n: int) -> bool:
    return n % 2 == 0 and sp.isprime(n // 2)


def rns_admissible(u: int, v: int, r: int, s: int) -> bool:
    """RNS shape conditions alone, before any literature constraint."""
    return u > 0 and v > 0 and u != v and 1 < r < s and gcd(r, s) == 1


def degrees(u: int, v: int, r: int, s: int) -> tuple[int, int, int]:
    g = u + v
    return g, r * g, s * g


def survives_literature(u: int, v: int, r: int, s: int, strict_gcd_window: bool) -> bool:
    g, d, e = degrees(u, v, r, s)
    if g < 16:
        return False
    if is_twice_prime(g):
        return False
    # Abhyankar-van der Put-Heinzer-Sathaye 1994, Theorem 3.6: when neither degree
    # divides the other - which holds here, since gcd(r,s)=1 with r,s>1 - the gcd is
    # not 1, not a prime and not 4. A PER-PAIR constraint, unlike the B statements.
    if sp.isprime(g) or g == 4:
        return False
    if strict_gcd_window and 16 < g <= 20:
        return False
    if max(d, e) < 125 and {d, e} != {72, 108}:
        return False
    return True


def oracle_survives(u: int, v: int, r: int, s: int, strict_gcd_window: bool) -> bool:
    """Independently written predicate; same mathematics, different code path."""
    g = u + v
    dd, ee = r * g, s * g
    conditions = [
        g >= 16,
        not sp.isprime(g) and g != 4,
        not (g % 2 == 0 and sp.isprime(sp.Integer(g) // 2)),
        (g == 16 or g > 20) if strict_gcd_window else True,
        (max(dd, ee) >= 125) or sorted([dd, ee]) == [72, 108],
    ]
    return all(conditions)


def enumerate_region(gmax: int, smax: int, strict_gcd_window: bool) -> list[tuple]:
    out = []
    for g in range(2, gmax + 1):
        for u in range(1, g):
            v = g - u
            for r in range(2, smax):
                for s in range(r + 1, smax + 1):
                    if not rns_admissible(u, v, r, s):
                        continue
                    a = survives_literature(u, v, r, s, strict_gcd_window)
                    b = oracle_survives(u, v, r, s, strict_gcd_window)
                    if a != b:
                        raise AssertionError(f"oracle disagreement at {(u,v,r,s)}")
                    if a:
                        out.append((u, v, r, s) + degrees(u, v, r, s))
    return out


# Heitmann Theorem 2.25, corner -> (p,q) families. SUBMITTED WITHOUT PROOF in the
# source ("We submit without proof the possibilities for some of the smaller
# cases") and obtained by computer search. Encoded as a TARGET LIST, never as a
# constraint. k runs over the nonnegative integers.
HEITMANN_225_FAMILIES = {
    (12, 4): [(3, 1, 2, 1)],
    (15, 6): [(5, 2, 2, 1), (4, 3, 1, 1)],
    (20, 5): [(4, 1, 7, 2), (5, 2, 3, 1), (3, 2, 4, 3), (6, 4, 1, 1), (2, 1, 1, 1)],
    (21, 7): [(3, 1, 5, 2), (6, 2, 2, 1), (2, 1, 1, 1), (5, 3, 3, 2), (4, 3, 1, 1)],
    (24, 8): [(5, 2, 2, 1)],
    (24, 9): [(8, 3, 5, 2), (7, 5, 4, 3), (5, 2, 2, 1), (4, 3, 1, 1)],
}
# Heitmann Corollary 2.26, also from the computer search, superseded by GGHV 2022.
HEITMANN_226_PAIRS = {(64, 48), (75, 50), (84, 56), (99, 66)}


def target_list(kmax: int = 6) -> list[dict]:
    """Corner-compatible (r,s) from the unproved families, intersected with the
    proved constraints. A ranked search target, not an exclusion."""
    out = []
    for (D, E), fams in sorted(HEITMANN_225_FAMILIES.items()):
        g = D + E
        for (pa, pb, qa, qb) in fams:
            for k in range(0, kmax + 1):
                p_, q_ = pa * k + pb, qa * k + qb
                if p_ < 2 or q_ < 2 or p_ == q_ or gcd(p_, q_) != 1:
                    continue
                r_, s_ = min(p_, q_), max(p_, q_)
                u_, v_ = max(D, E), min(D, E)
                if not rns_admissible(u_, v_, r_, s_):
                    continue
                if survives_literature(u_, v_, r_, s_, False):
                    out.append({"corner": [D, E], "r": r_, "s": s_, "deg_P": r_ * g, "deg_Q": s_ * g})
    return sorted(out, key=lambda d: d["deg_P"] + d["deg_Q"])


def parameter_report() -> dict:
    loose = enumerate_region(40, 12, strict_gcd_window=False)
    strict = enumerate_region(40, 12, strict_gcd_window=True)
    check("enumeration agrees with its oracle", True)  # raised above otherwise

    # the CAS campaign's parameter points
    cas_points = [(1, 2), (2, 3), (3, 2), (4, 6)]
    cas_excluded = all(
        not survives_literature(u, v, r, s, False)
        for (u, v) in cas_points
        for r in range(2, 12) for s in range(r + 1, 13) if gcd(r, s) == 1
    )
    check("every CAS-campaign (u,v) is excluded for every (r,s)", cas_excluded)

    # standing controls
    check("(32,48) i.e. g=16,r=2,s=3 is excluded", not survives_literature(12, 4, 2, 3, False))
    check("(72,108) i.e. g=36,r=2,s=3 survives", survives_literature(24, 12, 2, 3, False))
    check("g=16 is allowed by the gcd conditions", 16 >= 16 and not is_twice_prime(16))
    check("g=22 is excluded as twice a prime", is_twice_prime(22))
    check("g=17 is excluded as a prime (Abhyankar et al 1994 Thm 3.6)",
          not survives_literature(9, 8, 2, 9, False))
    check("neither degree divides the other, so Thm 3.6 applies",
          all((r * g) % (s * g) != 0 and (s * g) % (r * g) != 0
              for g in (16, 18, 21) for r in (2, 3) for s in (5, 7) if gcd(r, s) == 1))
    allowed_g = [g for g in range(16, 60)
                 if not sp.isprime(g) and not is_twice_prime(g) and g != 4]

    # Heitmann's Corollary 2.26 pairs: check they are consistent with the RNS
    # relations, and that GGHV supersedes them.
    c226 = []
    for (d, e) in HEITMANN_226_PAIRS:
        g = gcd(d, e)
        c226.append({"deg": [d, e], "g": g, "r": min(d, e) // g, "s": max(d, e) // g,
                     "superseded_by_GGHV": max(d, e) < 125 and {d, e} != {72, 108}})
    check("every Heitmann 2.26 pair is superseded by GGHV's max<125 result",
          all(c["superseded_by_GGHV"] for c in c226))
    check("every Heitmann 2.26 pair has gcd >= 16", all(c["g"] >= 16 for c in c226))
    check("every Heitmann 2.26 pair has coprime (r,s)", all(gcd(c["r"], c["s"]) == 1 for c in c226))

    targets = target_list()
    check("the corner target list is nonempty and inside the proved region", len(targets) > 0)
    check("(72,108) is not produced by the listed corners",
          all((t["deg_P"], t["deg_Q"]) not in {(72, 108), (108, 72)} for t in targets))

    smallest = sorted({(d + e, g, r, s) for (_u, _v, r, s, g, d, e) in loose})[:6]
    return {
        "allowed_gcd_values_16_to_59": allowed_g,
        "heitmann_226_pairs": c226,
        "corner_target_list_unproved_source": targets[:8],
        "surviving_quadruples_loose": len(loose),
        "surviving_quadruples_strict_gcd_window": len(strict),
        "smallest_by_degree_sum": [
            {"deg_sum": t[0], "g": t[1], "r": t[2], "s": t[3], "deg_P": t[2] * t[1], "deg_Q": t[3] * t[1]}
            for t in smallest
        ],
        "cas_campaign_points_excluded": cas_excluded,
    }


# ------------------------------------------------------------------- B. algebra
x, y = sp.symbols("x y")


def J(f, g):
    return sp.expand(sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x))


def algebra_report() -> dict:
    # 4.1  no component of a polynomial Keller pair is an exact power
    G = x**2 * y + y**3 + x
    Q = x**3 * y**2 + x * y + 7
    for k in (2, 3, 4):
        lhs = J(G**k, Q)
        rhs = sp.expand(k * G ** (k - 1) * J(G, Q))
        check(f"J(G^{k},Q) = k G^(k-1) J(G,Q)", sp.simplify(lhs - rhs) == 0)
        # and it vanishes on G=0: substitute a point of the curve G=0
        sol = sp.solve(G.subs(x, sp.Rational(1, 2)), y)
        pt = [t for t in sol if t.is_real or t.is_complex][0]
        val = lhs.subs({x: sp.Rational(1, 2), y: pt})
        check(f"J(G^{k},Q) vanishes at a point of G=0", sp.simplify(val) == 0)

    # 4.2  the approximate-root form of the RNS equation
    beta, kappa = sp.symbols("beta kappa")
    results = {}
    for (r, s) in [(2, 3), (2, 5), (3, 4), (3, 5)]:
        D = x**2 * y + x + 1          # an actual polynomial, not a monomial
        R = x * y + 3                 # remainder P - D^r
        S = y**2 + x                  # remainder Q - beta D^s
        P = sp.expand(D**r + R)
        Qp = sp.expand(beta * D**s + S)
        lhs = J(P, Qp)
        rhs = sp.expand(
            D ** (r - 1) * (r * J(D, S) + s * beta * D ** (s - r) * J(R, D)) + J(R, S)
        )
        ok = sp.simplify(sp.expand(lhs - rhs)) == 0
        check(f"approximate-root identity (AR) for (r,s)=({r},{s})", ok)
        results[f"{r},{s}"] = bool(ok)

        # 4.3  J(R,S) = kappa mod D^(r-1): the residue of J(P,Q)-J(R,S) mod D^(r-1)
        diff = sp.expand(lhs - J(R, S))
        quo = sp.simplify(sp.cancel(diff / D ** (r - 1)))
        check(
            f"J(P,Q)-J(R,S) is divisible by D^(r-1) for (r,s)=({r},{s})",
            sp.simplify(sp.expand(quo * D ** (r - 1) - diff)) == 0 and quo.is_polynomial(x, y),
        )

    # independent oracle for J: recompute one identity from a difference quotient
    f1, f2 = x**3 * y + y, x * y**2 + x
    jac_by_det = sp.Matrix([[sp.diff(f1, x), sp.diff(f1, y)], [sp.diff(f2, x), sp.diff(f2, y)]]).det()
    check("Jacobian helper agrees with the 2x2 determinant", sp.expand(jac_by_det - J(f1, f2)) == 0)
    return results


def main() -> int:
    params = parameter_report()
    algebra = algebra_report()
    failed = [n for n, ok in CHECKS if not ok]
    out = {
        "status": "PASS" if not failed else "FAIL",
        "checks": len(CHECKS),
        "failed": failed,
        "parameters": params,
        "ansatz_algebra": algebra,
        "sympy": sp.__version__,
        "scope": (
            "Exact encoding of published constraints and of the ansatz algebra. "
            "It proves nothing about JC2; the parameter region is only as valid as "
            "the applicability of the quoted theorems, which is an open check."
        ),
        "terminal_verdict": "OPEN",
    }
    Path(__file__).with_name("verification.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("status", "checks", "failed", "terminal_verdict")}, indent=1))
    print(json.dumps(params, indent=1))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
