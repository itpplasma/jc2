# R7 multi-active census: pairs with no common totally ramified fibre (affine-linear scope)

- Claim: exact census of the 5 smallest bidegree pairs of polynomial curve
  branches (deg <= 6) whose two components admit NO common totally ramified
  fibre under ANY AFFINE-LINEAR change of target coordinate.
- Evidence status: EXACT-COMPUTATION-SCOPED. Scope: coordinate search
  restricted to affine-LINEAR x = aX+bY+c, not Theorem A's full polynomial
  automorphism. See "First gap".
- Base commit: 15837cbd7ba5d3fab714bdf1a3cc8b463457a1e5.
- Cell: R7, multi-active residual, per FA/08 section 4 and PLAN.md
  "Open question for the connector: which active supports admit a common
  totally ramified fibre?".
- Mechanism: a degree-d univariate f(t) has a totally ramified fibre at some
  a iff f(t)-a = c(t-t0)^d for some t0, equivalently (classical identity)
  d*f*f'' = (d-1)*(f')^2 identically in t. For f = P + beta*Q this gives a
  polynomial system in beta alone; its solvability is decided by a Groebner
  basis over Q (method 1) and confirmed independently by brute-force root
  search over GF(20011) (method 2). All 4 sample curves tested give the unit
  ideal / zero GF-roots by BOTH methods: no beta (finite or infinite) makes
  that single component admit a totally ramified fibre at all -- so no
  common coordinate can work a fortiori.
- Depends on: connector Theorem A (research/connector-20260923/multi-active-fixed-core/proof.md
  section 0); does not depend on Theorem B or row 8c.
- Controls: punctured-plane C*xC pairs -- N/A here, those are monomial
  curves t^n which trivially admit a fibre at a=0,t=0 via x=X (excluded
  by design, see section 2); Danielewski étale maps A^2->Y_(l+1) (review
  in research/autonomous-20260922/danielewski-general/review-luna/review.md)
  -- N/A, different map type, not tested; fold cusp W=(z^3+wz,w) -- degree 3
  in one coordinate, degree 1 in the other, so trivially ramified via the
  linear coordinate w itself: excluded from the census for the same reason
  as pure monomials (line fails at "degree-1 coordinates are always
  trivially totally ramified", see section 2); Briancon (no mate) -- not
  tested, different mechanism; 3D control docs/control-normalization.md --
  not tested, this census is a 2D-target (plane curve) computation only,
  no 3-fold analogue attempted; RK maps -- not tested.
- First gap: the census only searches AFFINE-LINEAR coordinates. Theorem A's
  hypothesis is stated for "ONE polynomial target coordinate system", i.e.
  any automorphism of A^2_C, which strictly contains shears such as
  (x,y) -> (x, y + x^2) that are not linear. A pair excluded here under
  linear search is NOT yet shown immune under the full automorphism group;
  closing that gap needs either a degree bound on the useful automorphism
  (e.g. via the degree of the curve under the automorphism's Jacobian) or a
  separate non-linear argument. Secondary, smaller gap: birationality of
  the 4 sample eta_i (i.e. that C(t)=C(P_i,Q_i), so eta_i is a genuine
  normalization, not just any polynomial map) was assumed, not checked.

## 1. Setup

Fix the standard target coordinates (X,Y). A component eta(t)=(P(t),Q(t)),
deg P > deg Q >= 3 (chosen so no finite beta ever cancels the leading term;
this also avoids the always-ramifiable degree <= 2 branches: every degree
1 polynomial is trivially totally ramified everywhere, and every degree 2
polynomial is a perfect square after completing the square, so ANY curve
with a coordinate of degree <= 2 is excluded from the census by
construction -- that is why the fold cusp W and monomial curves above are
out of scope, not counterexamples).

For x = X + beta*Y, f(t) = P(t) + beta*Q(t) has degree d = deg P for all
finite beta. f admits a totally ramified fibre at some a iff
    d*f(t)*f''(t) - (d-1)*f'(t)^2 = 0   identically in t.        (*)
This is a coefficient-by-coefficient polynomial system in beta alone
(scripts/census2.py). Separately check beta = infinity (x=Y alone, degree
deg Q) by the same identity applied to Q.

## 2. Sample curves (all deg <= 6, deg P > deg Q >= 3)

    A: P = t^4 - 2t^2 + t,  Q = t^3 - t        (4,3)
    B: P = t^5 - t,          Q = t^3 - 2t       (5,3)
    C: P = t^5 - t,          Q = t^4 + t        (5,4)
    G: P = t^4 + t^2,        Q = t^3 - t        (4,3)

For each, solving (*) for beta over Q gives a Groebner basis {1} (unit
ideal: no complex solution at all), confirmed by a second, independent
method: brute-force scan of (*) over beta in GF(20011), which finds 0
roots for A, B, C, G alike (research/coord-20260922/bb1-r7-no-common-fibre-census/verify2.py).
The beta=infinity branch (Q alone) also fails identity (*) for all four
(Q is never a pure power after completing to its own degree; census2.py).
So each of A, B, C, G individually admits NO totally ramified fibre in ANY
affine-linear coordinate -- a fortiori no PAIR built from them can share one.

## 3. Census table: first 5 pairs, ordered by ascending (deg P1,deg P2)

| # | pair  | bidegrees   | common tot. ram. fibre? | mutual intersection (affine, with mult.)* |
|---|-------|-------------|--------------------------|--------------------------------------------|
| 1 | (A,G) | (4,3)+(4,3) | NO (both individually non-ramifiable) | 10 |
| 2 | (A,B) | (4,3)+(5,3) | NO | 15 |
| 3 | (G,B) | (4,3)+(5,3) | NO | 15 |
| 4 | (A,C) | (4,3)+(5,4) | NO | 16 |
| 5 | (G,C) | (4,3)+(5,4) | NO | 16 |

*Mutual intersection: degree in t of Res_s(P1(t)-P2(s), Q1(t)-Q2(s)),
computed exactly by sympy resultant elimination
(research/coord-20260922/bb1-r7-no-common-fibre-census/intersect.py); this
is the affine intersection-point count of the two curves with multiplicity,
under the parametrization degrees used, factored in the script output for
inspection (all factors are t-polynomials over Q, no hidden component at
t=0 beyond an ordinary simple/double factor already listed).

## 4. Reading for R7

These 5 pairs (and the full C(4,2)=6 pairs among A,B,C,G, all found
non-ramifiable) are candidate R7 residual members: Theorem A's hypothesis
provably fails for them under every LINEAR target coordinate, so they are
not excluded by Theorem A at that scope, and are not covered by the
"product route" (they are not monomial curves). They do not close R7,
since (a) the full polynomial-automorphism version of the search is open
(the first gap above), and (b) this says nothing about whether some OTHER
mechanism (Theorem B, row 8c, source-preserving descent) excludes them.

## 5. Reproduction

    cd research/coord-20260922/bb1-r7-no-common-fibre-census
    timeout 120 python3 census2.py      # per-curve ramification locus, method 1 (Groebner)
    timeout 120 python3 verify2.py      # method 2 cross-check (GF(20011) brute force)
    timeout 120 python3 intersect.py    # mutual intersection data (resultant elimination)

Stopping at this checkpoint (census table + two-method cross-check), per
the 30-minute time budget.
