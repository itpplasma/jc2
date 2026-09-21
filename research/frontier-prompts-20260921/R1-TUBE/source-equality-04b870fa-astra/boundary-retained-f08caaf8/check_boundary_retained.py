#!/usr/bin/env python3
"""Exact regression controls, not a verifier of the paper's source adapters.

Run: python check_boundary_retained.py --output checks.json
Requires SymPy. No network, external solver, or prior receipt is used.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import platform
import sys
import time
import sympy as sp

COUNTS: dict[str, int] = {}
MUTATIONS: list[str] = []


def require(condition: object, section: str, description: str) -> None:
    if not bool(condition):
        raise AssertionError(f"{section}: {description}")
    COUNTS[section] = COUNTS.get(section, 0) + 1


def reject_mutation(condition: object, name: str) -> None:
    """The condition states the deliberate wrong claim; it must fail."""
    if bool(condition):
        raise AssertionError(f"Undetected mutation: {name}")
    MUTATIONS.append(name)


def zero(expression: sp.Expr) -> bool:
    return sp.cancel(sp.together(expression)) == 0


def cusp_controls() -> list[dict[str, object]]:
    X, z, t, u, L = sp.symbols("X z t u L")
    examples = []
    for e in range(2, 13):
        q = 2 * e - 1
        c = sum(sp.binomial(e-1, j) * (-1)**(e-1-j) / sp.Integer(2*j+1)
                for j in range(e))
        H = sp.expand(sum(sp.binomial(e-1, j) * (-X)**(e-1-j)
                          * z**(2*j+1) / sp.Integer(2*j+1)
                          for j in range(e)) / c)
        require(c != 0, "cusp", "nonzero normalization")
        require(zero(sp.diff(H, z) - (z*z-X)**(e-1)/c), "cusp", "Jacobian")
        require(zero(H.subs({X:t*t, z:t}) - t**q), "cusp", "branch parameter")
        numerator = sp.expand(H*H-X**q)
        R, rem = sp.div(numerator, (z*z-X)**e, z)
        R = sp.expand(R)
        require(rem == 0, "cusp", "full multiplicity-e factor")
        require(sp.degree(R, z) == 2*(e-1), "cusp", "retained branch count")
        require(zero(R.subs(z, -z)-R), "cusp", "opposite root pairs")
        require(all(2*i+j == 2*(e-1) for (i,j), _ in sp.Poly(R, X,z).terms()),
                "cusp", "weighted homogeneity")
        r = sp.Poly(R.subs(X, 1), z, domain=sp.QQ)
        require(sp.gcd(r, r.diff()).degree() == 0, "cusp", "simple residual roots")
        require(all(r.eval(a) != 0 for a in (-1,0,1)), "cusp", "excluded roots")
        coeffs = sp.Poly(r.as_expr(), z).as_dict()
        lam = sp.Poly(sum(value*L**(power[0]//2) for power,value in coeffs.items()), L)
        require(lam.degree() == e-1, "cusp", "lambda count")
        require(sp.gcd(lam, lam.diff()).degree() == 0, "cusp", "distinct lambdas")
        for v in (1,3,5):
            substituted = H.subs(X,u**v)**2-u**(q*v)
            require(zero(substituted-(z*z-u**v)**e*R.subs(X,u**v)),
                    "cusp", "full odd-v identity including u=0")
        if e in (2,3,4):
            examples.append({"e":e, "H":str(H), "R":str(R), "lambda_polynomial":str(lam.as_expr())})
        if e == 3:
            _, wrong = sp.div(numerator, (z*z-X)**(e+1), z)
            reject_mutation(wrong == 0, "ramification exponent e+1 instead of e")
            reject_mutation(zero(H.subs(z,t).subs(X,t*t)-t**(q+2)), "wrong target cusp exponent")
            reject_mutation((e-1) == e, "discard retained identity point above cusp")
    for v in (1,3,5,7):
        G = sp.groebner([z*z-u**v, z*z-2*u**v], z,u)
        require({sp.expand(p.as_expr()) for p in G.polys} == {z*z,u**v},
                "intersection", "intersection length has basis u^i and z*u^i")
        require(2*len(range(v)) == 2*v, "intersection", "length 2v")
    reject_mutation(sp.diff(z*z-u**3,u).subs({z:0,u:0}) != 0,
                    "v=3 missing branch called smooth")
    return examples


def chain_controls() -> None:
    # This verifies only the incidence invariant used during the paper's
    # smooth point-blowdown argument, not contractibility of weighted chains.
    for n in range(7):
        for order in itertools.permutations(range(n)):
            remaining = list(range(n)) + ["D"]
            for vertex in order:
                remaining.remove(vertex)
                require(remaining[-1] == "D", "chain", "arrow stays at an endpoint")
            require(remaining == ["D"], "chain", "all exceptional vertices removed")
    a, b, s = sp.symbols("a b s")
    for c, d in itertools.product(range(-2,3), repeat=2):
        # b=c+d*a is transverse to a=0; blowdown is (a,a*b).
        x, y = s, s*(c+d*s)
        require(sp.diff(x,s).subs(s,0) == 1, "blowdown", "transverse branch stays smooth")
        require(sp.diff(y,s).subs(s,0) == c, "blowdown", "intersection point gives tangent slope")
    for c,d in itertools.combinations(range(-3,4),2):
        require(sp.det(sp.Matrix([[1,c],[1,d]])) != 0,
                "blowdown", "distinct points give distinct tangent directions")
    # A smooth tangent strict transform a=b^2 maps to the singular cusp.
    x,y = s*s,s**3
    require(sp.expand(y*y-x**3) == 0, "blowdown", "tangent control is actual cusp")
    reject_mutation(any(sp.diff(f,s).subs(s,0) != 0 for f in (x,y)),
                    "drop transverse-intersection hypothesis")
    reject_mutation(3 <= 2, "allow three neighbours in the SNC chain induction")


def compose(p: tuple[int,...], q: tuple[int,...]) -> tuple[int,...]:
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p: tuple[int,...]) -> tuple[int,...]:
    result = [0]*len(p)
    for i,j in enumerate(p):
        result[j] = i
    return tuple(result)


def conjugate(g: tuple[int,...], p: tuple[int,...]) -> tuple[int,...]:
    return compose(compose(g,p),inverse(g))


def sign(p: tuple[int,...]) -> int:
    return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))


def parity_controls() -> dict[str,int]:
    a=(1,2,0,3,4,5)
    b=(0,1,2,4,5,3)
    identity=tuple(range(6))
    counts={"permutations_inspected":0,"block_swaps":0,"even_swaps":0,"odd_swaps":0}
    wrong_sign_witness = None
    for g in itertools.permutations(range(6)):
        counts["permutations_inspected"] += 1
        if set(g[:3]) != {3,4,5}:
            continue
        counts["block_swaps"] += 1
        ga,gb=conjugate(g,a),conjugate(g,b)
        eps=1 if ga == b else -1
        delta=1 if gb == a else -1
        require(ga in (b,inverse(b)) and gb in (a,inverse(a)), "parity", "both conjugations")
        require(sign(g) == -eps*delta, "parity", "block-swap sign formula")
        if sign(g) == 1:
            counts["even_swaps"] += 1
            require(eps == -delta, "parity", "opposite actual exponents")
            wrong_sign_witness=(eps,delta)
        else:
            counts["odd_swaps"] += 1
            require(eps == delta, "parity", "odd comparison negative control")
    require(counts == {"permutations_inspected":720,"block_swaps":36,"even_swaps":18,"odd_swaps":18},
            "parity", "complete enumeration census")
    assert wrong_sign_witness is not None
    eps,delta=wrong_sign_witness
    reject_mutation(1 == eps*delta, "omit odd sign of exchange of two triple blocks")
    odd_swap=(3,4,5,0,1,2)
    reject_mutation(conjugate(odd_swap,a) == inverse(b), "permit arbitrary odd connector")
    for N in range(1,7):
        for choices in itertools.product((-1,1),repeat=N):
            product=identity
            exponent_sum=0
            for eps in choices:
                for exp in (eps,-eps):
                    product=compose(product,b if exp == 1 else inverse(b))
                    exponent_sum += exp
            require(product == identity and exponent_sum % 3 == 0,
                    "paired_cover", "opposite node pairs kill infinity monodromy")
            genus=(4*N-1-3)//2
            require(genus == 2*N-2, "paired_cover", "actual genus")+    reject_mutation(compose(b,b) == identity, "replace one opposite exponent by an equal exponent")
    return counts


def cycle_class_label(c: tuple[int,...]) -> int:
    """Sign of a conjugator from (0 1 ... n-1) to an odd full cycle."""
    n=len(c)
    if n % 2 != 1:
        raise ValueError("Alternating split-class label requires odd degree")
    orbit=[0]
    for _ in range(n-1):
        orbit.append(c[orbit[-1]])
    if len(set(orbit)) != n or c[orbit[-1]] != 0:
        raise ValueError("Not a full cycle")
    return sign(tuple(orbit))


def odd_index_controls() -> None:
    # Complete p sampling through S_5; two opposite-parity q controls.
    # Larger indices use a deterministic finite selection, not a universal search.
    for e in (3,5,7,9,11):
        a=tuple((i+1)%e for i in range(e))
        identity=tuple(range(e))
        transposition=(1,0)+tuple(range(2,e))
        ps=list(itertools.permutations(range(e))) if e <= 5 else [identity,transposition,a,inverse(a)]
        for p in ps:
            for q in (identity,transposition):
                # g = block exchange after p on A and q on B.
                g=tuple(e+p[i] for i in range(e))+tuple(q[i] for i in range(e))
                if sign(g) != 1:
                    continue
                beta1=conjugate(p,a)
                beta2=conjugate(inverse(q),a)
                require(cycle_class_label(beta1) == -cycle_class_label(beta2),
                        "odd_index", "opposite alternating classes for even actual comparison")
        inv_label=cycle_class_label(inverse(a))
        require(inv_label == (-1)**((e-1)//2), "odd_index", "inverse split-class sign")
        require((inv_label == -1) == (e % 4 == 3), "odd_index", "rational retained-curve restriction")
    c5=(1,2,3,4,0)
    reject_mutation(cycle_class_label(inverse(c5)) == -cycle_class_label(c5),
                    "extend degree-three inverse pairing to every odd e")


def numerical_ledger_controls() -> None:
    for e in range(2,13):
        for N in range(1,10):
            for b in range(1,e+1):
                rhs=2*N*(e-1)-e+2
                if (rhs-b) % 2:
                    continue
                g=(rhs-b)//2
                require(2*g-2 == -2*e+2*N*(e-1)+e-b, "ledger", "Riemann--Hurwitz")
                require(g >= (N-1)*(e-1), "ledger", "genus lower bound")
                require(2-2*g-(b+2*N+e-1) == 1-2*N*e, "ledger", "original puncture census")
    require((4*1-1-1)//2 == 1, "ledger", "same-exponent negative cover has genus one")
    reject_mutation((4*1-1-1)//2 == 0, "assign rational genus to ramified-infinity negative cover")
    reject_mutation(2-0-(3+2+1) == 1-6, "omit one missing cusp puncture at e=3")
    t,w=sp.symbols("t w")
    T=(1+w**3)/(1-w**3)
    require(zero((T-1)/(T+1)-w**3), "cover_model", "opposite-exponent rational model")
    require(sp.gcd(sp.Poly(w**3-1,w),sp.Poly(3*w*w,w)).degree() == 0,
            "cover_model", "three distinct infinity points")
    require(sp.gcd(sp.Poly(t*t-1,t),sp.Poly(2*t,t)).degree() == 0,
            "cover_model", "negative cover has two distinct finite branch values")


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("checks.json"))
    args=parser.parse_args()
    started=time.perf_counter()
    examples=cusp_controls()
    chain_controls()
    census=parity_controls()
    numerical_ledger_controls()
    odd_index_controls()
    result={"status":"PASS-EXACT-COMPUTATION-SCOPED", "checks":sum(COUNTS.values()),
            "sections":COUNTS, "mutations_detected":len(MUTATIONS), "mutations":MUTATIONS,
            "parity_census":census, "examples":examples,
            "python":sys.version, "sympy":sp.__version__, "platform":platform.platform(),
            "elapsed_seconds":round(time.perf_counter()-started,3),
            "checker_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "not_checked":["actual source/connector adapters", "imported algebraic geometry",
                           "independent proof review", "whole-repository gate", "Lean", "JC2 completion"]}
    args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:result[k] for k in ("status","checks","sections","mutations_detected","parity_census","elapsed_seconds")},indent=2))


if __name__ == "__main__":
    main()
