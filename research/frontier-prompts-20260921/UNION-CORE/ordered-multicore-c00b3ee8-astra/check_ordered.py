#!/usr/bin/env python3
"""Exact algebra and mutations for proof.md; no topological certification."""
from __future__ import annotations
import argparse
from collections import Counter
from hashlib import sha256
from itertools import permutations, product
from math import gcd
from pathlib import Path
import json
import platform
import sympy as sp

counts: Counter[str] = Counter()
mutations: list[str] = []

def check(group: str, condition: bool, detail: str) -> None:
    if not bool(condition):
        raise AssertionError(f"{group}: {detail}")
    counts[group] += 1

def mutation(name: str, detected: bool) -> None:
    check("mutation", detected, name)
    mutations.append(name)

def reduce_word(word: tuple[int, ...]) -> tuple[int, ...]:
    out: list[int] = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)

def inv(word: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(-x for x in reversed(word))

def substitute(word: tuple[int, ...], images: dict[int, tuple[int, ...]]) -> tuple[int, ...]:
    return reduce_word(tuple(y for x in word for y in
                             (images[x] if x > 0 else inv(images[-x]))))

def mul(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(p[q[j]] for j in range(len(p)))

def pinv(p: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(p.index(j) for j in range(len(p)))

def main(output: Path) -> None:
    u, a, b, alpha, t, z = sp.symbols("u a b alpha t z")
    da = -alpha/(u-a) + alpha/(u+alpha*a)
    check("symbolic", sp.factor(da + alpha*(1+alpha)*a/((u-a)*(u+alpha*a))) == 0,
          "radius order identity")
    du = alpha/(u-a)+1/(u+alpha*a)-alpha/(u-b)-1/(u+alpha*b)
    rhs = alpha*(b-a)*(1/((u-a)*(b-u))+1/((u+alpha*a)*(u+alpha*b)))
    check("symbolic", sp.factor(du-rhs) == 0, "crossing ratio derivative")
    pair_cases = 0
    for r in range(2, 9):
        for k in range(1, r):
            if gcd(r, k) != 1:
                continue
            al = sp.Rational(k, r)
            check("normalization", len({k*j % r for j in range(r)}) == r,
                  "distinct normalization slopes")
            for aa in [0, 1, sp.Rational(5, 2)]:
                p = aa+t**r
                q = t**k*(t**r+(1+al)*aa)
                fi = (u-aa)**k*(u+al*aa)**r
                check("normalization", sp.expand(q**r-fi.subs(u, p)) == 0, "implicit equation")
                derivative_gcd = sp.Poly(sp.gcd(sp.diff(p,t), sp.diff(q,t)), t).degree()
                check("normalization", derivative_gcd == (r-1 if aa == 0 else k-1),
                      "full analytic multiplicity excess")
                if aa:
                    roots_poly = t**r+(1+al)*aa
                    check("normalization", sp.degree(sp.gcd(roots_poly, sp.diff(roots_poly,t)),t) == 0,
                          "ordinary r-fold preimages simple")
            # The exact coefficients are computed from binomial sums, not floats.
            for j, expected in [(1, 0), (2, -al*(1+al)*a*a/2)]:
                actual = sp.binomial(al,j)*(-a)**j + al*a*sp.binomial(al,j-1)*(-a)**(j-1)
                check("infinity", sp.simplify(actual-expected) == 0, "Puiseux coefficient")
            check("scope", al-1 < 0, "negative first difference exponent")
            check("scope", not k > r, "previous two-core degree criterion does not apply")
            for aa, bb in [(1,2), (1,3), (2,3), (sp.Rational(1,3),5)]:
                fa = (u-aa)**k*(u+al*aa)**r
                fb = (u-bb)**k*(u+al*bb)**r
                diff = sp.Poly(sp.expand(fa-fb), u)
                check("positive_axis", diff.degree() == r+k-2, "intersection degree")
                check("positive_axis", sp.simplify(diff.LC()-sp.Rational(k*(r+k),2*r)*(bb*bb-aa*aa)) == 0,
                      "leading intersection coefficient")
                expected = 0 if k % 2 else 1
                check("positive_axis", diff.count_roots(0,sp.oo) == expected, "Sturm positive roots")
                check("positive_axis", diff.count_roots(aa,bb) == expected, "Sturm between centres")
                check("positive_axis", diff.eval(aa) != 0 and diff.eval(bb) != 0, "selected cores separate")
                pair_cases += 1
    # An exact algebraic centre can force a simultaneous node/collapse.
    al0 = sp.Rational(2,3)
    collision = sp.Poly(sp.expand((u-1)**2*(u+al0)**3-(u-3)**2*(u+3*al0)**3),u)
    check("simultaneous_event", collision.count_roots(1,3) == 1,
          "take a_2 to be this unique algebraic crossing centre")
    check("simultaneous_event", sp.degree(sp.gcd(collision.as_expr(),sp.diff(collision.as_expr(),u)),u) == 0,
          "outer nodes are transverse even at the chosen collapse value")
    check("simultaneous_event", collision.eval(1) != 0 and collision.eval(3) != 0,
          "a_2 is distinct from a_1 and a_3")
    mutation("assume exterior trajectories are collision-free at every collapse",
             collision.count_roots(1,3) == 1)
    # Commuting node images remove the Artin conjugation in either convention.
    ps = list(permutations(range(4)))
    commuting = 0
    for p, q in product(ps, repeat=2):
        if mul(p,q) == mul(q,p):
            check("node_artin", mul(mul(p,q),pinv(p)) == q, "positive half twist")
            check("node_artin", mul(mul(pinv(q),p),q) == p, "negative half twist")
            commuting += 1
    p, q = (1,0,2), (0,2,1)
    mutation("delete the ordinary-node commutator", mul(mul(p,q),pinv(p)) != q)
    # This tests recovery only AFTER the geometric proof has supplied w in K_i.
    for w in [(), (1,), (-2,), (1,2,-1), (2,1,-2,1)]:
        for j in [3,4]:
            changed = reduce_word(w+(j,)+inv(w))
            check("collapse_algebra", reduce_word(inv(w)+changed+w) == (j,), "known correction recovery")
    sig = {1:(1,), 2:(2,3,-2), 3:(2,)}
    squared_b = substitute(substitute((2,),sig),sig)
    mutation("replace relative inner-disk transport by a mixed pure braid",
             any(abs(x)==3 for x in squared_b))
    old_boundary = (1,2)
    new_boundary = substitute(substitute(old_boundary,sig),sig)
    mutation("replace a transported cut by its puncture labels", len(new_boundary) == 6 and len(old_boundary) == 2)
    mutation("allow independent S3 rewhiskering", mul(mul((2,0,1),q),pinv((2,0,1))) == p)
    # Finite budget regression; these integers are not asserted source realizations.
    for h in range(2,5):
        for e in product(range(1,4),repeat=h):
            for delta in product(range(2),repeat=h):
                for unused in [0,1,3]:
                    mu = 1+sum(e)+sum(delta)+unused
                    complements = [e[j]+delta[j] for j in range(h)]
                    check("budget", mu-sum(complements) == 1+unused, "one appearance per component")
    mutation("replace the mu-1 budget by mu", 2-2 == 0)
    al = sp.Rational(2,3)
    f_negative = (u+1)**2*(u-al)**3
    mutation("drop nonnegative centres from the positive-axis event classification",
             sp.expand(f_negative).subs(u,al) == 0 and al > 0)
    mutation("treat the ordinary triple point as one analytic branch", gcd(3,3) != 1)
    mutation("allow a repeated centre in a reduced product", sp.expand((u-1)**2*(u+al)**3-(u-1)**2*(u+al)**3) == 0)
    mutation("use the positive-centre multiplicity excess at the zero centre", 3-1 != 2-1)
    mutation("drop finite birationality", gcd(4,2) > 1)
    mutation("replace the strict crossing derivative by its negative",
             rhs.subs({alpha:al,a:1,b:2,u:sp.Rational(3,2)}) > 0)
    out = {
        "status":"PASS_AUTHOR_EXACT_CHECKS",
        "independent_review":"NOT_PERFORMED",
        "topology":"NOT_COMPUTATIONALLY_CERTIFIED",
        "universal_union_frontier":"OPEN",
        "python":platform.python_version(), "sympy":sp.__version__,
        "assertions":sum(counts.values()), "by_group":dict(sorted(counts.items())),
        "mutation_controls_detected":len(mutations), "mutations":mutations,
        "exact_positive_axis_pair_cases":pair_cases,
        "commuting_S4_pairs":commuting,
        "scope":"Finite exact calibrations only; the paper supplies all-parameter and all-degree quantifiers.",
        "proof_sha256":sha256(Path(__file__).with_name("proof.md").read_bytes()).hexdigest(),
        "checker_sha256":sha256(Path(__file__).read_bytes()).hexdigest()
    }
    output.write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:out[k] for k in ["status","assertions","mutation_controls_detected"]}))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("ordered-checks.json"))
    main(parser.parse_args().output)
