#!/usr/bin/env python3
"""Exact finite controls, not a verifier of the geometric theorem.

The behavioral oracle constructs whole finite groups and coset translates;
it does not assume a support graph or the predicted group order. Polynomial
contacts are checked both on parametrizations and on implicit equations.
No source realization or independent mathematical review is claimed.
"""

from fractions import Fraction
import platform
import sympy as sp

CHECKS = []


def check(name, condition):
    if not condition:
        raise AssertionError(name)
    CHECKS.append(name)


def perm(n, *cycles):
    out = list(range(n))
    for cycle in cycles:
        for i, j in zip(cycle, cycle[1:] + cycle[:1]):
            out[i] = j
    return tuple(out)


def mul(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a):
    return tuple(a.index(i) for i in range(len(a)))


def conjugate(g, a):
    return mul(mul(g, a), inverse(g))


def group(n, generators):
    identity = tuple(range(n))
    found, todo = {identity}, [identity]
    while todo:
        a = todo.pop()
        for g in generators:
            b = mul(g, a)
            if b not in found:
                found.add(b)
                todo.append(b)
    return found


def image(g, subset):
    return frozenset(g[i] for i in subset)


def support(g):
    return frozenset(i for i, j in enumerate(g) if i != j)


def fixed(n, subgroup):
    return {i for i in range(n) if all(g[i] == i for g in subgroup)}


def translates_coset_oracle(n, whole, subset):
    """Build the literal set stabilizer and all cosets independently."""
    subset = frozenset(subset)
    stabilizer = {g for g in whole if image(g, subset) == subset}
    remaining, translates = set(whole), []
    while remaining:
        g = next(iter(remaining))
        remaining.difference_update(mul(g, h) for h in stabilizer)
        translates.append(image(g, subset))
    coverage = [sum(i in block for block in translates) for i in range(n)]
    return stabilizer, translates, coverage


def normal_closure(n, whole, generators):
    conjugates = [conjugate(g, a) for g in whole for a in generators]
    return group(n, conjugates)


def finite_controls():
    n = 5
    a, b, c = perm(n, (0, 1)), perm(n, (2, 3)), perm(n, (3, 4))
    k1, k2 = group(n, [a, b]), group(n, [a, c])
    envelope = group(n, [a, b, c])
    missing = frozenset({0, 1})
    check("star ledger", 2 + 2 == n - 1)
    check("first source sheet", fixed(n, k1) == {4})
    check("second source sheet", fixed(n, k2) == {2})
    check("no common fixed sheet", fixed(n, envelope) == set())
    check("literal invariant missing set", all(image(g, missing) == missing for g in envelope))
    check("intransitive envelope", {g[0] for g in envelope} == set(missing))
    check("group closure independent order", len(envelope) == 12)
    g = perm(n, (0, 1, 2))
    bad = group(n, [a, b, conjugate(g, a), conjugate(g, c)])
    check("wrong frame destroys invariance", any(image(h, missing) != missing for h in bad))
    check("wrong frame transitive", {h[0] for h in bad} == set(range(n)))
    check("wrong frame S5", len(bad) == 120)

    # A missing singleton is distinct from the support of its meridian.
    missing_one = frozenset({0})
    identity = perm(4)
    node = group(4, [identity, perm(4, (1, 2))])
    check("order-one missing retained in set", missing_one != support(identity))
    check("order-one invariant", all(image(h, missing_one) == missing_one for h in node))
    check("order-one local ledger", 1 + 2 == 4 - 1)

    # Positive branch loss: a cusp orbit of size three plus a retained sheet.
    cusp = group(4, [perm(4, (0, 1)), perm(4, (1, 2))])
    tube = perm(4, (2, 3))
    enlarged = group(4, list(cusp) + [tube])
    check("cusp scalar ledger", 2 + 1 == 4 - 1)
    check("cusp local fixed sheet", fixed(4, cusp) == {3})
    check("cusp missing subset not invariant", any(image(h, {0, 1}) != {0, 1} for h in cusp))
    check("one loss permits abstract envelope growth", len(enlarged) == 24)

    # Index two: the coset-count conclusion holds; the cyclic generator
    # fails the actual-source retained-fixed-sheet premise.
    six_cycle = perm(6, (0, 1, 2, 3, 4, 5))
    cyclic = group(6, [six_cycle])
    _, blocks, coverage = translates_coset_oracle(6, cyclic, {0, 2, 4})
    check("index-two coset construction", len(blocks) == 2)
    check("index-two partitions", coverage == [1] * 6)
    check("index-two mutation fails retained premise", fixed(6, [six_cycle]) == set())

    # Three equal blocks: a block swap needs four sheets, whereas the
    # original ledger after e_C=2 permits every other support at most three.
    flip = perm(6, (0, 1))
    swap01 = perm(6, (0, 2), (1, 3))
    swap12 = perm(6, (2, 4), (3, 5))
    wreath = group(6, [flip, swap01, swap12])
    _, blocks, coverage = translates_coset_oracle(6, wreath, {0, 1})
    check("index-three coset construction", len(blocks) == 3)
    check("index-three partitions", coverage == [1] * 6)
    check("block-swap support lower bound", len(support(swap12)) == 4)
    check("original budget excludes swap", 4 > 6 - 1 - 2)
    check("mu-for-mu-minus-one mutation admits swap", 2 + 4 == 6)
    check("mutated meridians normally generate", normal_closure(6, wreath, [flip, swap12]) == wreath)

    # Index four survives the abstract premises. No global curve or Keller
    # realization is claimed for this finite control.
    sn4 = group(4, [perm(4, (i, i + 1)) for i in range(3)])
    _, blocks, coverage = translates_coset_oracle(4, sn4, {0})
    other = perm(4, (1, 2))
    check("index-four control", len(blocks) == 4 and coverage == [1] * 4)
    check("index-four exact source-shaped ledger", 1 + 2 == 4 - 1)
    check("index-four local separation", not ({0} & set(support(other))))
    check("index-four hub capacity", 2 * 1 <= 4)
    check("index-four meridians have fixed sheets", bool(fixed(4, [identity])) and bool(fixed(4, [other])))
    check("index-four normal generation", normal_closure(4, sn4, [identity, other]) == sn4)


def polynomial_controls():
    t, u, x, y, z = sp.symbols("t u x y z")
    p, q = t**2 - 1, t**3 - t
    pp, qq = (u**2 - 76) / 81, (u**3 - 64) / 243
    c1 = y**2 - x**2 * (x + 1)
    c2 = (243 * y + 64)**2 - (81 * x + 76)**3
    check("first literal equation", sp.expand(c1.subs({x: p, y: q})) == 0)
    check("second literal equation", sp.expand(c2.subs({x: pp, y: qq})) == 0)
    check("first birational inverse", sp.cancel(q / p) == t)
    check("second birational inverse", sp.cancel((243 * qq + 64) / (81 * pp + 76)) == u)
    check("hub immersion", sp.gcd(sp.diff(p, t), sp.diff(q, t)) == 1)
    check("only first intrinsic double pair", sp.factor(q - q.subs(t, -t)) == 2 * t * (t - 1) * (t + 1))
    tangent_det = sp.det(sp.Matrix([[sp.diff(p, t).subs(t, 1), sp.diff(q, t).subs(t, 1)],
                                   [sp.diff(p, t).subs(t, -1), sp.diff(q, t).subs(t, -1)]]))
    check("hub node transverse", tangent_det != 0)
    pullback = sp.expand(c2.subs({x: p, y: q}))
    quartic = 5832*t**4 + 3888*t**3 + 2187*t**2 + 642*t - 469
    check("literal contact factorization", sp.expand(pullback + 9*(3*t-1)**2*quartic) == 0)
    check("four other contacts simple", sp.gcd(quartic, sp.diff(quartic, t)) == 1)
    check("tangency has exact order two", quartic.subs(t, sp.Rational(1, 3)) != 0)
    check("hub node not on second component", c2.subs({x: 0, y: 0}) != 0)
    check("cusp not on hub", c1.subs({x: -sp.Rational(76, 81), y: -sp.Rational(64, 243)}) != 0)
    check("contact point coincides", p.subs(t, sp.Rational(1, 3)) == pp.subs(u, -2)
          and q.subs(t, sp.Rational(1, 3)) == qq.subs(u, -2))
    determinant = sp.det(sp.Matrix([[sp.diff(p,t), sp.diff(q,t)],
                                    [sp.diff(pp,u), sp.diff(qq,u)]]))
    check("independent tangent oracle", determinant.subs({t:sp.Rational(1,3),u:-2}) == 0)
    first_u, first_v = sp.cancel((p/q).subs(t,1/z)), sp.cancel((1/q).subs(t,1/z))
    second_u, second_v = sp.cancel((pp/qq).subs(u,1/z)), sp.cancel((1/qq).subs(u,1/z))
    check("first infinity slope", sp.limit(first_v/first_u**3, z, 0) == 1)
    check("second infinity slope", sp.limit(second_v/second_u**3, z, 0) == 9)
    check("Bezout independent infinity length", 3*3-sp.degree(pullback,t) == 3)
    c, delta = 3*3-3, 1
    check("normal degree", c-2*delta == 4)
    check("actual neighbourhood bound", Fraction(c, c-2*delta) < 2)
    check("separate pure-power centres", -1 != -sp.Rational(76,81))
    root_unity_square, root_unity_delta = 25-10-10, 4
    check("hostile infinity margin not positive", root_unity_square-2*root_unity_delta == -3)
    check("omitted infinity cost changes applicability", 15-2*root_unity_delta > 0)


if __name__ == "__main__":
    finite_controls()
    polynomial_controls()
    print(f"PASS: {len(CHECKS)} exact finite-group, polynomial, and mutation controls")
    print(f"Python {platform.python_version()}; SymPy {sp.__version__}")
    print("Not checked: Nori applicability proof, actual-source realization, universal cycle leakage, JC2.")
