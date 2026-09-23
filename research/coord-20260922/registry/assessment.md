# Assessment of the covering route after the registry merge (23 Sep 2026)

Base 55087cf6. Evidence status of the target: OPEN. This note is a reading of reviewed scopes, not a proof or review. Paths as in docs/results-registry.md.

## 1. What the route has to prove
- The route must show: no Keller map with mu>1 has a complete nonproper divisor D (FA/06 root). This covering formulation is itself equivalent to JC2 (R/pi1-covering; T/11, T/19). So closing the residual is proving JC2, and closing families one by one cannot finish unless the remaining cells are shown empty.
- The residual of record is the FA/06 leaf table (section 3, 23 rows) and its RED set (section 9: R1-R7, G0), audited in FA/review-coverage-refresh-luna-20260922/review.md.

## 2. Reviewed level versus author level
- Leaf rows: 12 CLOSED [IPS], 3 COND, 2 AUTH (G0, G1 reading), 6 RED. No RED cell has a producer at any level, author level included (FA/06 section 3 lists "none" for 3p, f2, sg).
- Closed at reviewed level, by intrinsic invariants of D (I = sum of mult-1 over finite branches):
  irreducible and unibranch everywhere (NODE_FREE_EXCLUSION); irreducible, immersed, multibranch (HB_RESIDUE_BRANCH_GATE); coprime with I<=1 (R1_I_LE_ONE_COMPOSITION); coprime nonrigid (C/290 + abelian consumer; conductor floor 2*delta_bad>=s-1).
- Also closed at reviewed level, as explicit rigid series: all ordinary coprime curves (C/127-128); all-degree first-E6 and degree-5 E6 (C/113-139); (3,5) A_2+A_4 (C/203-206); (3,7) two A_4 (C/207-213); balanced, adjacent and complex two-cusp trigonal (C/214-233); (3,8) A_2+A_8 (W/R1-k38); one-fibre R2 (C/267).
- Nonprimitive at generic infinity (C/142-146) and infinity-protected nonshear (C/298, C/301) are closed at reviewed level.
- Closed reducible cells: pairwise disjoint unions for every h>=2 (C/275); graph-dual, first-E6 and cubic unions at arbitrary finite contact (C/147-185); nodal, translated and root-of-unity subfamilies.
- COND: rigid coprime cells with one or two smooth residue-one primes. They are closed if the marked-cap contract holds (R1_SMOOTH_ONE/TWO_PRIME_STEIN_TRACE_EXCLUSION). The degree-one suffix is also COND.
- Every reviewed closure consumes G0 (mu>1 gives a complete A1-normalized divisor). G0 is AUTH, but it rests on the QC imports CHAU07-EQ, JEL93-T15 and CHAU04-T1. What it lacks is one fresh review, not new mathematics (FA/06 section 9).
- Closures that exist only at author level are few, and most of them repeat reviewed ones:
  - CLEAN-CHAIN transport for 19 no-fold types (W/R1-clean-chain) and T/41-46 are author level only.
  - The coord-20260922 round results are also author or ECS only. These include curve B, L5, B_4, N1, the all-smooth-branch scans and the (3,8) rerun.
  - Each of those coord objects already lies in a reviewed CLOSED cell (docs/results-registry.md, section "Stale or superseded statements").

## 3. Finitely many classes or a uniform problem
- The residual has finitely many cells (R1-R7 plus G0). Each cell already has a reviewed consumer and lacks one producer.
- Each cell is an infinite class:
  - Cells R1-R5 are cut out by source data: I>=2 with one prime, two primes, hM>=3, residue degree >=2, or singular Y. Each contains the rigid coprime (r,s) curves outside the closed series, for infinitely many (r,s).
  - R6 contains every special-infinity level of every indecomposable p, together with the r=1 wall.
  - R7 contains every intersecting nongraph union.
- So the open part is an infinite uniform problem, not a finite list of curves. The smallest undecided instances are explicit (FA/06 section 9):
  - R1: a rigid (4,s) curve, s in {5,7}, with I=2.
  - R6: the (4,6) I=1 class.
  - R7: the mu=6 union profile ((2,1),(1,1)).
- Five uniform versions are already known to be JC2 itself or JC2-hard. Any producer for the cells must therefore carry information these reformulations lack:
  - the covering formulation (R/pi1-covering);
  - local drop-site exclusion (R/drop-sites-target);
  - the connection lane (R/no-slack-genus-drop);
  - uniform Lemma N (W/CHART-gcd2-uniform, Theorem J);
  - the one-prime monomial-Jacobian target (W/ONE-PRIME-monomial-jacobian).

## 4. The single hardest remaining step
- The hardest step is FA/06 R1: a uniform generation or marked-cap theorem for rigid coprime irreducible divisors with I>=2. Concretely, for each such D some based choice of tube-whiskered local groups must jointly generate (the (BAD) form of C/295), or equivalently the compactification/marked-end contract must hold. The reviewed consumers C/284-285 or the Stein trace then exclude D.
- R2-R5 and R6(a) state the same thing with more primes, higher residue degree, a singular normalization, or special infinity. R7 is its reducible analogue with a weighted budget.
- Limits already proved on this step:
  - No uniform canonical basis exists (STRAIGHT-ARM refuted, W/R1-straight-arm).
  - The (ALL) form is false (C/295-296).
  - Normal closure together with C1-C4 and Euler does not give local generation (C/302).
  - At the G level, generation adds nothing for immersed curves (R/w5r2-g-level-gen-p).
  - Counting cannot supply it: R/coordinate-squeeze, R/global-inequality, and the fold cusp, which passes every local test except budget (B) (R/excess-cost).
- The two-dimensional input therefore has to enter through the plane itself, beyond identity (B): through chi(source)=1, the actual source interface C/201, or Lin-Zaidenberg-type rigidity. No existing packet gives such an input for I>=2.

## 5. Consequence for allocation (no forecast)
- New work should start from FA/06 section 9 and from the smallest undecided instances above.
- It should not revisit objects that docs/results-registry.md places in a CLOSED cell. That rules out further pi_1 scans of curves that are ordinary, unibranch, all-smooth-branch, or have I<=1.
