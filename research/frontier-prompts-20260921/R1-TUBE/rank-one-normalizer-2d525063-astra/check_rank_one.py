#!/usr/bin/env python3
"""Exact algebraic controls for proof.md, not a geometric proof verifier.

Run: python check_rank_one.py --output checks.json
Only the standard library is required. All coefficients are Fraction values.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from hashlib import sha256
from math import comb, gcd
from pathlib import Path
import json
import platform
import subprocess
import sys
from typing import Iterable

Poly = dict[tuple[int, int], F]
COUNT = 0
MUTATIONS = (
    "local-exponent", "delta-factor", "omit-contact", "boundary-count",
    "cap-sign", "discard-exception", "erase-integrality",
    "rank-zero-as-one", "wrong-normal-index", "central-subset",
)


def require(ok: bool, message: str) -> None:
    global COUNT
    COUNT += 1
    if not ok:
        raise AssertionError(message)


def poly(terms: dict[tuple[int, int], int | F]) -> Poly:
    return {p: F(c) for p, c in terms.items() if c}


def add(*ps: Poly) -> Poly:
    result: Poly = {}
    for p in ps:
        for mon, c in p.items():
            result[mon] = result.get(mon, F(0)) + c
    return {m: c for m, c in result.items() if c}


def scale(p: Poly, c: int | F) -> Poly:
    return {m: F(c) * v for m, v in p.items() if c * v}


def mul(p: Poly, q: Poly) -> Poly:
    out: Poly = {}
    for (a, b), c in p.items():
        for (d, e), f in q.items():
            mon = (a + d, b + e)
            out[mon] = out.get(mon, F(0)) + c * f
    return {m: c for m, c in out.items() if c}


def derivative(p: Poly, coordinate: int) -> Poly:
    out: Poly = {}
    for mon, c in p.items():
        if mon[coordinate]:
            new = list(mon)
            new[coordinate] -= 1
            out[tuple(new)] = c * mon[coordinate]
    return out


def primitive_z(p: Poly) -> Poly:
    return {(a, b + 1): c / (b + 1) for (a, b), c in p.items()}


def restrict(p: Poly, x_order: int, y_order: int) -> dict[int, F]:
    out: dict[int, F] = {}
    for (a, b), c in p.items():
        j = a * x_order + b * y_order
        out[j] = out.get(j, F(0)) + c
    return {j: c for j, c in out.items() if c}


def jacobian(p: Poly, q: Poly) -> Poly:
    return add(mul(derivative(p, 0), derivative(q, 1)),
               scale(mul(derivative(p, 1), derivative(q, 0)), -1))


def delta_by_gaps(m: int, n: int) -> int:
    # Independent finite semigroup enumeration, not a formula for arbitrary germs.
    conductor = (m - 1) * (n - 1)
    reachable = {a * m + b * n
                 for a in range(conductor // m + 1)
                 for b in range(min(m, conductor // n + 1))
                 if a * m + b * n < conductor}
    return len(set(range(conductor)) - reachable)


def rank_one_controls(mutation: str | None) -> dict[str, int]:
    count = 0
    units = [poly({(0, 0): 1}), poly({(0, 0): 2, (1, 0): 3, (0, 1): -5}),
             poly({(0, 0): -3, (1, 0): 1, (0, 2): 2, (1, 1): 7})]
    for m in range(1, 13):
        for e in range(2, 16):
            n = m * (e - 1) + 1
            predicted_n = m * e + 1 if mutation == "local-exponent" else n
            derivative_base = poly({(e - 1 - j, m * j): (-1)**j * comb(e-1, j)
                                    for j in range(e)})
            csum = sum((F((-1)**j * comb(e-1, j), m*j+1) for j in range(e)), F(0))
            cproduct = F(1)
            for j in range(1, e):
                cproduct *= F(m*j, m*j+1)
            require(csum == cproduct > 0, "binomial integral/product nonvanishing")
            require(gcd(m, n) == 1, "primitive branch exponents")
            delta = m * (m-1) * (e if mutation == "delta-factor" else e-1) // 2
            require(delta_by_gaps(m, n) == delta, "delta versus semigroup gaps")
            require(sum(i*n//m for i in range(m)) == delta,
                    "DVR determinant leading valuation")
            for unit in units:
                dz = mul(derivative_base, unit)
                q = primitive_z(dz)
                require(derivative(q, 1) == dz, "full unit-valued Jacobian identity")
                q_on_m = restrict(q, m, 1)
                require(min(q_on_m) == predicted_n, "rank-one branch leading exponent")
                require(q_on_m[n] == unit[(0, 0)] * csum,
                        "unit perturbation preserves leading coefficient")
                at_u_zero = {b: c for (a, b), c in q.items() if a == 0}
                require(min(at_u_zero) == n, "local finite-map degree")
                require(m*(e-1)-n+1 == 0, "zero actual-form cycle surplus")
                count += 1
    # Two smooth branches with contact t have delta t, not intrinsic delta zero.
    for t in range(1, 31):
        intrinsic = 0
        total = intrinsic if mutation == "omit-contact" else intrinsic + t
        quotient_basis = list(range(t))  # C[[u]]/(u^t)
        require(total == len(quotient_basis), "branch-contact delta contribution")
    return {"unit_perturbed_rank_one_germs": count, "contact_controls": 30}


def passport(r: int, s: int, mu: int, e: int, cones: Iterable[int],
             mutation: str | None = None) -> tuple[F, F]:
    cones = tuple(cones)
    L = r + s
    a = F(L-1, e)
    boundary = (e if mutation == "boundary-count" else mu-e) + 1
    efill = F(mu, r*s) + (1/a if mutation == "cap-sign" else -1/a)
    lhs = F(2-boundary-len(cones)) + sum((F(1, c) for c in cones), F(0))
    rhs = mu * (F(1, r) + F(1, s) - 1)
    require(lhs == rhs, "actual boundary count in orbifold Euler")
    rhs2 = 1-len(cones)+sum((F(1,c) for c in cones), F(0))-1/a
    require(L * efill == rhs2, "signed transfer/degree-free identity")
    determinant = a * abs(efill)
    for c in cones:
        determinant *= c
    require(determinant == 1, "integral Seifert determinant condition")
    return a, efill


def filling_controls(mutation: str | None) -> dict[str, int | list[int]]:
    # Numerical positive control: do NOT delete it using cap equations alone.
    a, ef = passport(3, 4, 10, 6, (2, 3), mutation)
    require(a == 1 and ef == F(-1,6), "regular-cap numerical control")
    cross = same = 0
    exceptions = []
    for A in range(2, 61):
        for B in range(A+1, 66):
            if gcd(A, B) != 1:
                continue
            r, s = sorted((A*(B-1), B*(A-1)))
            mu = (A-1)*(B-1)*(A*B-1)
            e = r+s-1
            require(2*e+3 == (2*A-1)*(2*B-1) and e >= 6,
                    "rank-free source end factorization")
            passport(r, s, mu, e, (A, B))
            T = 2*mu-r*s-r-s-1
            direct = (A*B-2)*(A-1)*(B-1)-(2*A*B-A-B)-1
            require(T == direct, "cross-placement subtraction")
            if (A,B) == (2,3):
                require(T > 0 if mutation == "discard-exception" else T == 0,
                        "do not erase the unique genus-bound equality")
                q = F(mu-e-1, e-1)
                integral = True if mutation == "erase-integrality" else q.denominator == 1
                require(not integral, "source intrinsic excess must be an integer")
                exceptions.append([r,s,mu,e])
            else:
                require(T > 0, "cross-placement genus obstruction")
            cross += 1
            R, S = A*B, A*B-A-B
            if S < 2:
                continue
            mu = S*(A*B-1)
            e = R+S-1
            passport(S, R, mu, e, (A,B))
            T = 2*mu-R*S-R-S-1
            require(T == (A*B-3)*S-A*B-1 > 0,
                    "same-placement genus obstruction")
            same += 1
    return {"cross_placement_instances": cross, "same_placement_instances": same,
            "numerical_genus_equalities": exceptions}


def rank_zero_controls(mutation: str | None) -> dict[str, int]:
    x, y = poly({(1,0):1}), poly({(0,1):1})
    for k in range(2, 31):
        x2, x3 = poly({(2,0):1}), poly({(3,0):1})
        yk, y2k = poly({(0,k):1}), poly({(0,2*k):1})
        p = add(x2, yk)
        q = add(x3, poly({(1,k):F(3,2)}))
        jac = jacobian(p,q)
        expected_e = k if mutation == "wrong-normal-index" else 2*k
        require(jac == poly({(0,expected_e-1): F(-3*k,2)}),
                "rank-zero control normal index")
        require(all(derivative(f,j).get((0,0),0)==0 for f in (p,q) for j in (0,1)),
                "actual rank zero at origin")
        require(not add(x3,scale(mul(p,x),-3),scale(q,2)),
                "monic cubic source relation")
        require(not add(yk,scale(p,-1),x2), "monic k-th source relation")
        require(add(q,scale(mul(x,p),-1)) == poly({(1,k):F(1,2)}),
                "local Groebner generator certificate")
        require(add(mul(yk,p),scale(mul(x,q),-2),scale(mul(x2,p),2)) == y2k,
                "local length certificate y^(2k)")
        basis = [(0,j) for j in range(2*k)] + [(1,j) for j in range(k)]
        ell = 4*k-1 if mutation == "rank-zero-as-one" else 3*k
        require(len(basis) == ell, "rank-zero finite fibre length")
        require(2*(2*k-1)-ell+1 == k-1 > 0, "positive surplus control")
        require(gcd(2,3)==1 and delta_by_gaps(2,3)==1, "primitive cusp image")
    return {"rank_zero_polynomial_controls": 29}


def central_controls(mutation: str | None) -> dict[str, int]:
    # A central permutation does NOT preserve every chosen subset.
    perm = (1,2,3,0)
    R = {0}
    invariant = {perm[i] for i in R} == R
    if mutation == "central-subset":
        invariant = True
    require(not invariant, "tube-invariance premise cannot be omitted")
    tested = 0
    # Disjoint unions of genuine cycles have divisible cardinality.
    for o in range(2, 17):
        for cycles in range(1, 8):
            omega = set(range(o*cycles))
            p = tuple((i//o)*o + (i+1)%o for i in range(o*cycles))
            for kept in range(cycles+1):
                S = set(range(o*kept))
                require({p[i] for i in S} == S, "invariant actual-form subset")
                require(len(S)%o==0 and len(omega)%o==0, "semiregular divisibility")
                tested += 1
    return {"semiregular_subset_controls": tested}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path)
    ap.add_argument("--mutate", choices=MUTATIONS)
    ap.add_argument("--no-mutations", action="store_true")
    args = ap.parse_args()
    specifications = {**central_controls(args.mutate), **rank_one_controls(args.mutate),
                      **filling_controls(args.mutate), **rank_zero_controls(args.mutate)}
    child_receipts = []
    if not args.no_mutations:
        for mutation in MUTATIONS:
            cmd = [sys.executable, str(Path(__file__).resolve()),
                   "--mutate", mutation, "--no-mutations"]
            result = subprocess.run(cmd, text=True, capture_output=True, timeout=30, check=False)
            require(result.returncode != 0 and "AssertionError:" in result.stderr,
                    f"mutation not detected at a mathematical check: {mutation}")
            child_receipts.append({"mutation": mutation, "returncode": result.returncode,
                "failure": result.stderr.strip().splitlines()[-1],
                "command": f"python check_rank_one.py --mutate {mutation} --no-mutations"})
    receipt = {"status":"PASS", "checks_in_main_process": COUNT,
               "python":platform.python_version(), "external_packages":[],
               "checker_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
               "specifications": specifications, "mutation_receipts": child_receipts,
               "scope":"Exact finite algebraic controls. No topology, source adapter, independent review, or universal coverage is certified by this program."}
    text = json.dumps(receipt, indent=2, sort_keys=True)+"\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
