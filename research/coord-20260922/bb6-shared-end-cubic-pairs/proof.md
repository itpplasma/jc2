# Shared-end cubic pairs: (B) holds for every pair; Theorem SE excludes all of them except the equal-kappa locus III* (bb6)

- CLAIM. Let C_1, C_2 be (2,3) curves (A1-normalised plane cubics, one place at infinity) with the same point q at infinity. (i) (B) of Theorem SE
  holds for every such pair: for generic w, the C_1- and C_2-meridian normal closures commute in pi_1(C^2 - C_1 u (C_2+w)). (ii) (A) holds
  unless the pair lies in III* (equal kappa, affinely y^2 = x^3+p_1x+q_1 and (y-e_0)^2 = x^3+p_2x+q_2; contact >= 6 at q, L <= 3). (iii) Hence no
  Keller map has ramified part exactly C_1 u C_2 outside III*. This covers distinct kappa (L=6) and equal kappa with L=5 or 4.
- STATUS: AUTHOR-PROOF (s.2-4, unreviewed) + EXACT-COMPUTATION-SCOPED (12 strata x 2 projections, sirocco puiseux=False; symbolic resultant).
- BASE: beb26c00 (clean; only this directory written).  CELL: FA/08 R7 (multi-active, shared end = R7(i)) and row 8c, two ramified components (13 s.3).
- MECHANISM: the pair's stratum under translation is fixed by three translation invariants (c, e2 and the sign of 2al+3b-2c1). Each of the
  12 strata of generic translates is an equisingular family. So one exact ZvK sample per stratum proves (B), as in Corollary CP.
- DEPENDS-ON: Lemma G, Theorem SE (bb5-shared-end-product, IPWS in review-opus); the quoted inputs of CP (Zariski germ classification, equisingular
  triviality => constant pi_1, Kleiman), same class as the SP/CP IPWS.
- CONTROLS: C*xC pairs and RK maps: source not A^2, Theorem A/(F) fails at Lemma G's line "no sheet is moved by both local meridians" (s.4).
  Danielewski A^2->Y_(l+1): no plane complement, fails at "rho factors through pi_1(C^2 - C_1 u C_2)". Fold cusp W: its discriminant is ONE (2,3)
  curve, so k=1 and "ramified part C_1 u C_2" fails. Briancon: no mate, no rho. 3D control: branch surface, no pair. Vertical translate (V) and
  (L) of bb5-r7-equal-kappa-zvk: inside III*, where (A) fails (s.3) and the actual pi_1 is not a product, so SE and Lemma G are both silent.
- FIRST GAP: III* (e.g. (V) D=C+(0,d), (L)); shared ends with k>=3 components ((B_k)); cubic partners of other types. w11r2's leaf input is not
  transferable to shared ends (s.5).

## 1. Normal form
An affine map sends the common end to q=[0:1:0] and C_1 to (t^2, t^3+al t): A_2 cusp if al=0, node A_1 otherwise. Complements and genericity of
translates are preserved. After s -> s+const and s-scaling, C_2 = (s^2+b, c s^3+e2 s^2+c1 s+e0), c != 0: A_2 if c1=0, A_1 otherwise. Implicitly,
f_1 = y^2 - x(x+al)^2 and f_2 = (y-e2(x-b)-e0)^2 - (x-b)(c(x-b)+c1)^2. The kappas are 1 and c^2 (y^2 ~ kappa x^3), and s -> -s maps c to -c.
Translation by w changes only (b, e0) -> (b+w_1, e0+w_2), so c, e2, c1, al are translation invariants.
Both curves are smooth at q (u=x/y has order 1 in 1/t) with (L_inf.C_i)_q = 3, and q is their only point at infinity.

## 2. The affine count and (A) (symbolic; contact_symbolic.sage -> .log)
Res_y(f_1,f_2) has x-degree <= 6. Its leading coefficients, by exact symbolic computation over Q(al,b,c,e2,c1,e0), are:
- deg 6 coefficient (c-1)^2(c+1)^2: stratum I, c^2 != 1 (distinct kappa): affine count L=6, contact 3 at q.
- c^2=1: deg 5 coefficient -4 e2^2: stratum II, e2 != 0: L=5, contact 4.
- c=1, e2=0: deg 4 coefficient (2al+3b-2c1)^2: stratum III, L=4, contact 5.
- III*: c=1, e2=0, 2al+3b=2c1: deg 3 coefficient -4e0^2 (L=3, contact 6). At e0=0, deg 2 coefficient b^2(4c1-3b)^2/16.
The total is 9 and q is the only common point at infinity, so contact at q = 9 - deg Res.
(A) for the actual pair. A translate C_2+tv keeps c, e2, c1, al, and 2al+3b-2c1 moves by 3tv_1. On I, II and III (the last off 2al+3b=2c1 at t=0),
the leading coefficient that fixes the degree is nonzero at t=0, hence near t=0, and no larger degree term appears. So (C_1.(C_2+tv))_q is constant:
(A) holds. On III* a generic v makes 2al+3b-2c1 nonzero for t != 0, so the contact drops from >=6 to 5: (A) FAILS. This is the parallel-parabola mechanism.
Lemma I's order count is thus refined. Equal leading forms (equal kappa) do not by themselves break (A): II and III-generic keep it, and only III* loses it.
The actual pair meets C_1 in L >= 4 affine points on I, II and III, so SE's affine mutual point exists.

## 3. (B) on every stratum (strata_B.sage -> zvk_direct.log, zvk_oracle.log)
Strata of generic translates: {I, II, III} x {C_1 in A_2, A_1} x {C_2 in A_2, A_1} = 12. The generic translate of every pair (III* included)
lies in one of them: III* goes to III because translation makes 2al+3b-2c1 nonzero. Each stratum is irreducible:
- I: al in {0} or C*, c in C-{0,+-1}, (b,e2,e0) in C^3, c1 in {0} or C*;
- II: c=1 (c=-1 is the same curve set via s -> -s), e2 in C*;
- III: c=1, e2=0, with 2al+3b-2c1 != 0.
Inside each stratum, the pairs whose resultant is squarefree of degree L form a Zariski-open set. That set is nonempty by the sample below, hence
connected. There the affine mutual points are L transverse points at smooth points of both curves, and the own singularity types are fixed.
The germ of C_1 u C_2 u L_inf at q is three smooth branches with pairwise contacts (3,3,9-L), so its topological type is fixed (Zariski).
C_1 u (C_2+w) u L_inf is therefore an equisingular family, and pi_1(C^2 - C_1 u (C_2+w)) is constant on the open set (quoted input, as in CP).
Kleiman puts the generic translate of any actual pair in its stratum's open set.
Samples: al in {0,1}, c1 in {0,-3}. I: c=2, e2=1/3; II: c=1, e2=1/3; III: c=1, e2=0. (b,e0)=(1/5,2/7), except (3/4,-5/3) for II with C_1 cuspidal:
the first choice timed out in the direct projection.
Result, all 12 strata, two projections: the direct y-monic projection, whose centre q lies on both closures but with no vertical asymptote, and
(x,y) -> (x+3y/11, y+2x/13), with centre off both closures. Both curves were asserted y-monic before ZvK. In every run:
- the x-resultant is squarefree of the stratum degree L (6, 5, 4);
- every generator is a single-letter meridian of exactly one component;
- every C_1-letter/C_2-letter commutator is a literal relator up to cyclic permutation and inversion (24/24 "literal-cross True").
Gens: 2 (A1/A1), 3 (mixed) or 4 (A2/A2); C_1-letters and C_2-letters partition them.
Why this is (B). Let H_i be the subgroup generated by the C_i-letters. The letters generate G, and H_1, H_2 commute elementwise, so each H_i is normal.
A C_i-meridian is a letter of H_i, so N_i is contained in H_i, and [N_1,N_2]=1. So G = H_1 H_2 with [H_1,H_2]=1 (a central product).

## 4. The exclusion (Theorem SE applied)
Let F: C^2 -> C^2 be Keller whose ramified part (components with nontrivial monodromy) is exactly C_1 u C_2 with a shared end, outside III*.
Then s.2 gives (A) and an affine mutual point, and s.3 gives (B). Theorem SE (IPWS) moves the pair to a generic translate carrying rho along. By (F)
at the actual mutual points, Lemma G at a translate's mutual point then contradicts Theorem A. So no such F exists, for any mu, any Y and any contact
at the actual affine mutual points. The Keller input is entirely (F)/Theorem A, and (B) is Keller-free plane-curve topology.
Where each control stops: C*xC and RK maps have no Theorem A, so (*) fails in Lemma G. The Danielewski target is not a plane curve complement.
The fold cusp and single-component supports have k=1. III* has (A) false, and the non-product pi_1 of (V),(L) shows that the gap is real.
Reach: row 8c items (a)-(c) in their shared-end sub-case whenever the two ramified components are two (2,3) cubics outside III*, and R7(i)
"two shared-end cubics". Equal kappa enters R7(ii) only through II and III-generic (translation route). Coordinator check: parallel directory
bb6-r7-equal-kappa-strata works on the same equal-kappa pairs by another route, the actual-pair product. The results agree at II and III-generic
(bb5-r7 sampled products there).

## 5. The w11r2 enumeration at L<9 (dlevel_Lsmall.log): why it does not decide the shared-end case
Rerun of w11r2 check_system.py (sha 7ee0bbe8) with L in {6,5,4,3,2}. The D-level system ((I1'), (E1'), n_p >= 0, path-B Euler recomputation)
stays FEASIBLE at every L: 22/14/10/6/4 feasible configurations, 0 path-B mismatches, always (d_1,d_2)=(24,9) with C_2 cuspidal.
So source Bezout and Euler never exclude a shared-end cubic pair; the exclusion above does not use them.
The identities (I1'), (E1') themselves are end-free: L is the affine count, and the local projection formula sums over affine points only.
Caveat: w11r2's structural input (the (N)/(1,9) leaf, whose core images are (-2,-9),(-9,-2)) is built on the SEPARATED JSJ decomposition, with
K_1, K_2 near distinct Hopf fibres and lk=9. With a shared end, the link at infinity is different. At contact 3 it is two parallel (2,3) torus knots
on concentric tori, i.e. the torus link T(4,6) with lk 6 = L (author reasoning, not load-bearing), a Seifert-fibred complement with no P_1/P_2 cable-space pieces. At contact 4 or 5 it is
K_1 with a (1,n) cable of itself, lk 5 or 4. So a literal "rerun at L<9" with that leaf is not well-posed; the rerun above is D-level evidence only.
For I, II and III, s.4 makes the leaf question moot. For III* a new end analysis is needed.

## 6. Non-claims and provenance
- No review. No status, graph or PLAN change. JC2, row 8c and R7 stay OPEN. No degeneration w -> infinity was needed or done: the
  translation-invariant stratification replaces it.
- Both ZvK projections run on Sage/sirocco. An engine-independent braid oracle (as in bb5 review-opus) is owed for review. The symbolic resultant
  is independent of ZvK and fixes L and (A).
- III*: not excluded. Cusp/cusp III* pairs with e0 != 0 are exactly (V) (b is forced to 0), and III* with e0=0 contains (L). Both are non-product
  (bb5-r7). III* with a node and e0 != 0 has product samples in bb5-r7, but there is no stratum theorem here.
- sha256 prefixes: strata_B.sage 2f7d317a, contact_symbolic.sage 66bf55d2. Runs: timeout 110 each, 4-16 parallel single-case jobs
  (args: projection, stratum, C_1 type, b, e0, C_2 type).
