# B0 — The special cancellation forces a nonzero infinity bifurcation

20 September 2026. **AUTHOR APPLICATION OF PRIMARY LITERATURE; fresh Luna applicability review required.** B0 remains OPEN.

## 1. Source inputs

Work in the generic-centred literal RNS frame of packet 25 and put

    T=Q^r-beta^r P^s.

Packets 26--27 give, at author scope,

- T is squarefree;
- T is primitive (generic fibre connected);
- its affine critical locus is exactly P=Q=0;
- this generic target-zero fibre has mu distinct points;
- at each point T=0 has one irreducible local branch analytically equivalent
  to q^r-beta^r p^s=0.

Hence the only affine critical value is 0 and the zero fibre has exactly mu
distinct unibranch (r,s)-cusps and no other affine singularities.

For a hypothetical noninvertible plane Keller map, the established low-sheet
literature gives mu>=6; only mu>=2 is needed below.

## 2. Primary classification imported

Arnaud Bodin, "Classification of polynomials from C^2 to C with one critical
value", Math. Z. 242 (2002), 303--322, DOI 10.1007/s002090100335,
arXiv:math/0009002.

Primary arXiv text was checked for the theorem list distinguishing the affine
and infinity bifurcation sets B_aff and B_infty. For a reduced polynomial with
one total critical/bifurcation value, the cases with B_aff={0} are, up to
algebraic equivalence:

If B_infty is empty:
- y*g_red(x);
- x times a product of factors x^p-alpha_i y;
- x^epsilon y^epsilon' times a product of factors
  x^p-alpha_i y^q, 1<p<q.

If B_infty={0}:
- xy times a product of x^p y^q-alpha_i;
- the g_red(x) k(x)(g(x)y+h(x)) family with the conditions stated in the
  paper.

Only this classification statement is imported. No novelty is claimed.

## 3. Incompatibility with the actual zero fibre

Algebraic equivalence preserves the number of affine singular points and the
number of local analytic branches at each singular point.

Inspect the B_aff={0}, B_infty=empty list:

- y*g_red(x) has transverse multi-component intersections (nodes) at its
  singular points, never isolated unibranch cusps of type r,s>1.
- In both product families containing x^p-alpha_i y^q, all nontrivial factors
  meet at the same affine origin. Thus the zero fibre has at most one affine
  singular point carrying those branches; it cannot have mu>=2 pairwise
  distinct cusp singularities.

Inspect the B_aff={0}, B_infty={0} list:

- xy product(x^p y^q-alpha_i) has its only axis singularity at the origin and
  it is multibranch, while the nonzero-level factors are smooth and disjoint
  from the axes.
- In the g_red*k*(g y+h) family, singularities of the reduced zero fibre arise
  from intersections of distinct smooth components; they are multibranch.
  The graph component is disjoint from a vertical component wherever the
  defining nonvanishing condition of the classification applies.

None can realize two, hence not mu>=6, distinct unibranch (r,s)-cusps and no
other affine singularities.

Therefore the hypothesis that the total bifurcation set of T is just {0} is
impossible.

## 4. Conclusion

The affine critical-value set is already {0}. Consequently

    BOXED:
    B_infty(T) contains a nonzero complex value.           (1)

Thus every noninvertible RNS survivor has a genuinely nonzero topology change
at infinity for the SAME special cancellation polynomial.

This is stronger than saying merely that T is nonproper at infinity. It
produces a finite nonzero irregular value that must be carried by the actual
RNS boundary.

## 5. Exact next consumer

Packets 13--15 describe rational-time-compatible faces of the canonical Euler
potential. Equation (1) gives an independent target for the boundary analysis:
construct a branch at infinity of T over lambda!=0 whose local Milnor number
jumps, and transport its valuation back through

    T=Q^r-beta^r P^s,
    (T_x,T_y)=(P^(s-1),Q^(r-1)).

A contradiction would follow if the complete RNS edge recurrence forced every
infinity singularity of T to be equisingular away from zero. That theorem is
NOT proved here.

## 6. Review obligations

1. Independently review packets 26--27 or consume only their separately passed
   pieces.
2. Verify Bodin's exact definition of the total critical/bifurcation set and
   the two B_aff={0} lists at the primary text/version cited above.
3. Check the local branch types of every listed normal form; do not infer from
   visual similarity.
4. Keep the implication mu>=2 separate from the stronger established mu>=6
   plane-Keller result.
5. Do not turn existence of a nonzero infinity value into a local Newton-face
   contradiction without a source adapter.

No CAS/gate/Lean or independent review is claimed.