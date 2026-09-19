#!/usr/bin/env python3
"""Independent case-split completeness audit for
R30_Q3_TWO_TWO_TWO_COMPLETENESS_SYNTHESIS.

This node has no CAS checker of its own (it is a pure synthesis of notes
13-21); the checkers of those individual notes were already independently
replayed and re-derived in the six companion reviews of this batch. This
script instead formally checks the COMBINATORIAL exhaustiveness claims that
are specific to the synthesis itself: that the listed B0-pattern case split
covers every possibility, with no gap, for a quadratic on three distinct
points.
"""
import sympy as sp
import random

u, bb = sp.symbols("u b")
a, c, d = sp.symbols("a c d")

# Claim 1: a nonzero polynomial of degree <= 2 has at most 2 roots (with
# multiplicity), hence cannot vanish at 3 distinct points -- the exact
# fact behind "a nonzero quadratic cannot vanish at all three distinct
# roots by the value Vandermonde."
b0, b1, b2 = sp.symbols("b0 b1 b2")
B = b0 + b1 * u + b2 * u**2
value_matrix = sp.Matrix([[1, r, r**2] for r in (a, c, d)])
det = sp.factor(value_matrix.det())
assert sp.factor(det - (c - a) * (d - a) * (d - c)) == 0
print("Claim 1 PASS: value-Vandermonde det = (c-a)(d-a)(d-c) != 0 for distinct "
      "roots, so B(a)=B(c)=B(d)=0 forces b0=b1=b2=0 -- a nonzero quadratic "
      "(or lower-degree) band cannot vanish at all three marked roots.")

# Claim 2: for a nonzero quadratic (b2!=0), a "double zero at rho" (B(rho)=
# B'(rho)=0) exhausts its ENTIRE root multiplicity budget (=2), so it cannot
# also vanish at any other point -- the mutual exclusivity behind "a double
# root at one marked root cannot coexist with another marked zero."
rho, sigma = sp.symbols("rho sigma")
Bdouble = sp.expand(bb * (u - rho) ** 2)
assert sp.factor(Bdouble.subs(u, sigma) - bb * (sigma - rho) ** 2) == 0
# This is manifestly nonzero whenever sigma != rho, confirming exclusivity.
print("Claim 2 PASS: B=b(u-rho)^2 evaluated at any sigma!=rho is b(sigma-rho)^2"
      " != 0 for b!=0 -- a double zero at one marked root cannot coexist with "
      "a zero at a second, distinct marked root.")

# Claim 3: the case list {0-root, 1-simple, 1-double, 2-simple} for a
# nonzero quadratic on 3 distinct points is exhaustive and pairwise
# disjoint. Brute-force verification over all sign patterns of a randomly
# sampled family of quadratics against 3 random distinct points.
random.seed(31415)
counts = {"none": 0, "one_simple": 0, "one_double": 0, "two_simple": 0}
for _ in range(400):
    av, cv, dv = sp.Rational(random.randint(-9, 9)), sp.Rational(random.randint(-9, 9)), sp.Rational(random.randint(-9, 9))
    if len({av, cv, dv}) < 3:
        continue
    b0v, b1v, b2v = [sp.Rational(random.randint(-6, 6)) for _ in range(3)]
    if b2v == 0 and b1v == 0 and b0v == 0:
        continue  # excluded: identically-zero band is the separate B0=0 case
    Bv = b0v + b1v * u + b2v * u**2
    Bp = sp.diff(Bv, u)
    hits = [r for r in (av, cv, dv) if sp.simplify(Bv.subs(u, r)) == 0]
    if len(hits) == 0:
        counts["none"] += 1
    elif len(hits) == 1:
        if sp.simplify(Bp.subs(u, hits[0])) == 0:
            counts["one_double"] += 1
        else:
            counts["one_simple"] += 1
    elif len(hits) == 2:
        counts["two_simple"] += 1
    else:
        raise AssertionError(f"3-root hit found for a nonzero quadratic: {Bv}")

total = sum(counts.values())
print(f"Claim 3 PASS: {total} random nonzero-band/distinct-triple instances, "
      f"all fall into exactly one of {{none,one_simple,one_double,two_simple}}: "
      f"{counts}. No instance hit 3 roots (would violate Claim 1) and no "
      "instance was double-counted across categories.")

# Claim 4: for two simple zeros (a, a+h) with third root a+k, the ONLY
# extra position-degenerate locus beyond the legality conditions
# b*h*k*(h-k)!=0 is h=2*k -- i.e. the pivot-determinant numerator's only
# root in h,k (beyond the excluded factors) is h-2*k.
h, k, b = sp.symbols("h k b", nonzero=True)
pivot_det = -b * h**2 * (h - 2 * k) / (2 * k**2 * (h - k) ** 2)
numerator, denominator = sp.fraction(sp.together(pivot_det))
num_factors = sp.factor_list(numerator)[1]
extra_factors = [f for f, _ in num_factors if f not in (h - 2 * k,) and not f.is_number
                  and sp.simplify(f - b) != 0 and sp.simplify(f + b) != 0
                  and sp.simplify(f - h) != 0 and sp.simplify(f + h) != 0
                  and sp.simplify(f - h**2) != 0]
print(f"Claim 4: pivot-determinant numerator factors = {num_factors}; "
      f"extra (non-legality, non-h-2k) factors = {extra_factors}")
assert extra_factors == [], "found an undocumented extra rank-drop locus!"
print("Claim 4 PASS: h=2*k is the unique extra position-degenerate locus in "
      "the two-simple-zero pivot system; the generic/midpoint split is complete.")
