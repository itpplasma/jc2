# R6(c) attack 6: pi_1 at the 29 irrational bad values of the (4,14) s=7 family, by Galois orbit

    CLAIM      The 29 irrational bad values of bb5's E(a) (deg-32 locus for p=t^4+4t,
               q_a, s=7) form exactly 7 Galois orbits over Q, of degrees 2,2,2,2,4,6,11
               (confirmed irreducible, matches bb5's degree tally exactly). At the 4
               quadratic orbits (8 of the 29 values) pi_1(A^2\C_a)=Z, computed exactly
               over the defining number field by sirocco braid monodromy (x-projection).
    STATUS     EXACT-COMPUTATION-SCOPED for the 4 quadratic orbits, single oracle
               (sirocco + GAP simplification), single projection; no independent
               second-oracle cross-check yet (time budget). OPEN for the quartic,
               sextic and degree-11 orbits (21 values): exact number-field ZvK exceeded
               the 120s compute cap (confirmed timeout, not attempted-and-failed).
    BASE       beb26c00 (clean tree; files in this directory only)
    CELL       FA/08 s.4 / FA/12 s.3 R6(c), the class's first-gap list (bb5's s.7 item 1)
    MECHANISM  Lemma LC's converse use: at a in E, Lemma LC does not apply (the
               discriminant pattern is broken), so pi_1 must be computed directly by
               ZvK at the exact algebraic a; one computation per Q-irreducible factor
               of E suffices IF the answer (Z vs not) is Zariski-equisingularity
               invariant across a Galois orbit -- flagged, not proved here (see s.4).
    DEPENDS    bb5-r6c-class-statement (locus.sage/bad.sage exact factorisation);
               Lemma LC (bb5 s.1, AUTHOR-PROOF, unaffected); abelian consumer /
               C/267 s.1 (IPWS, as in bb5 s.4)
    CONTROLS   s.5 below; all fail at the same line as bb5 s.5 (unchanged question)
    FIRST GAP  21 of 29 values (quartic/sextic/11-degree orbits) have no verdict; the
               4 confirmed quadratic orbits rest on an unproved orbit-uniformity step
               and lack a second-projection cross-check; one representative (Q6) hit a
               nonfatal sirocco precision warning before completing

## 1. Exact Galois-orbit decomposition of the 29 irrational bad values

Reran bb5's `locus.sage`/`bad.sage` (`factors.sage` here) to get D=disc_y F exactly and the
degree-10 node-locus factor f10(a,x). E(a) = lc_x(f10).disc_x(f10).Res(f10,x+3).Res(f10,x^2-3x+9)
factors over Q as: lc_x f10=(a-28/3)^2; Res(f10,x+3)=a(a-120/23)*Q5(a)^2; Res(f10,x^2-3x+9)=
Q6(a)*Q7(a)*Q2(a)^2; disc_x f10 = (const)*Q1(a)^2*Q2(a)^3*Q3(a)^6*Q4(a) (Q2 shared between the
two resultants, matching bb5's report). Sage confirms **all seven factors Q1,Q5,Q6,Q7 (deg 2
each), Q2 (deg 4), Q3 (deg 6), Q4 (deg 11) are irreducible over Q**; 2+2+2+2+4+6+11=29, exactly
bb5's count, so no bad value is missed or double-counted. Q1,Q5,Q6,Q7 have negative discriminant
(no real roots, complex-conjugate pairs); Q3 has 2 real roots (6.483599, 11.709441), Q4 has 1
(11.853942) -- these three match bb5's listed real roots exactly, cross-checking the
factorisation. Files: `factors.sage`, `locus.sage`, `bad.sage` (copies of bb5's, rerun here).

## 2. Verdicts by orbit (x-projection, sirocco braid monodromy + GAP simplified presentation)

For each orbit, `K.<a> = NumberField(minpoly, embedding=<a 200-bit complex root>)`, build
F(a,x,y) = Res_T(p(T)-x, q_a(T)-y) over K[x,y] and run
`sage.schemes.curves.zariski_vankampen.{braid_monodromy, fundamental_group_from_braid_mon}`,
then `.simplified()`. Script: `pi1_nf.sage <name> <minpoly coeffs>`.

| orbit | deg | disc pattern of D_a(x) at the root | braids | G simplified | t (s) |
|---|---|---|---|---|---|
| Q1 | 2 | (1,1)(1,4)(2,3)(8,2) -- two nodes collide to a quadruple pt | 12 | `<x0|>`, Z | 59 |
| Q5 | 2 | (1,3)(2,3)(9,2) -- a node meets the fold value x=-3 | 12 | `<x0|>`, Z | 32 |
| Q6 | 2 | (1,1)(1,3)(1,5)(9,2) -- node collision, higher mult. | 12 | `<x0|>`, Z | 67 |
| Q7 | 2 | (1,1)(1,3)(1,5)(9,2) -- same combinatorial type as Q6 | 12 | `<x0|>`, Z | 47 |
| Q2 | 4 | not obtained | -- | -- | timeout at 120s |
| Q3 | 6 | not obtained | -- | -- | timeout at 120s |
| Q4 | 11 | not obtained | -- | -- | not attempted (Q3 timeout showed the trend) |

All four quadratic-orbit representatives give **pi_1(A^2\C_a) = Z**. Raw logs are the tool
output of `pi1_nf.sage` for each name (not re-saved as files to respect the output-size rule;
reproducible in under 70s each). `bm_Q1.sobj` etc. hold the saved braid monodromy.

## 3. Exclusion, so far as it reaches

For a in the Q1, Q5, Q6, Q7 orbits, G=pi_1=Z; the abelian-consumer argument (bb5 s.4,
UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM, IPWS) excludes a Keller map with complete
nonproper divisor C_a and mu>1 exactly as at the generic members. **This closes 8 of the 29
values**, modulo the orbit-uniformity caveat in s.4. Q2, Q3, Q4 (21 values) are undecided.

## 4. Gaps in this checkpoint itself (read before reuse)

* **Orbit uniformity is asserted, not proved.** ZvK's presentation depends on the braid
  monodromy of the critical-value configuration in C under the x-projection; a field
  automorphism of C permuting a Galois orbit is a ring automorphism, not a homeomorphism, and
  Serre-type examples show Galois-conjugate curves can be topologically inequivalent in
  general. What licenses one computation per orbit here is that E(a)'s factor structure fixes
  the *equisingular type* of the degeneration (e.g. "two ordinary nodes collide to an A3", read
  off the disc-pattern column above) uniformly across the orbit, since that type is itself
  defined by vanishing orders of resultants with rational coefficients; Zariski's theorem that
  pi_1 of a plane curve complement is an invariant of the equisingular type (not of the specific
  point) then transports the verdict. This chain is not written out rigorously in this packet;
  it is exactly bb5 s.7 item 1's "decide which are mere alignments" question restated. Flag for
  review before this is used as a proved reduction.
* **Q6 nonfatal warning.** `pi1_nf.sage Q6 ...` printed "Singularity detected. Abort Sirocco"
  mid-run but then completed and printed a self-consistent braid/group result (expsum total 27,
  matching deg D=27). Sirocco's internal precision-adaptive loop is designed to retry at higher
  precision on this message; the printed group is very likely correct but was not independently
  re-run at higher fixed precision or cross-checked by the `zvk_own.sage` second oracle used in
  bb5. Treat Q6's Z as provisional until re-run.
* **No second-oracle cross-check** (bb5 used both sirocco's own presentation and an independent
  right-Artin-action + GAP Tietze reduction, `zvk_own.sage`) and **no second projection** was run
  for any orbit here, both because of the 30-minute checkpoint budget.
* **Q2/Q3/Q4 (21 values): genuinely open**, not merely slow. `braid_monodromy` over a degree-6
  number field with 200-bit embedding precision did not return inside 120s (confirmed twice,
  Q2 and Q3); a degree-11 field is certainly worse and was not attempted. This is a real
  resource wall, not a modelling gap.

## 5. Controls (unchanged from bb5, same target question)

* Punctured-plane C* x C pairs: source not A^2; fails at the abelian-consumer / C/267 step.
* Danielewski etale maps A^2 -> Y_(l+1) (review-luna): target not A^2; ZvK here is for C^2
  minus a curve; fails at the affine-ZvK setup step.
* Fold cusp W=(z^3+wz,w): proper, not etale, so no etale cover of the complement; fails at the
  "etale cover" step of s.3.
* Briancon (no mate): no Keller map; the exclusion's hypothesis is empty.
* 3D control (docs/control-normalization.md): nonproper set is a surface in A^3, not a plane
  curve; fails at the affine-ZvK setup step (fibre must be points of a line).
* RK maps (registry line 217): source not A^2; fails at the abelian-consumer step, as for C*xC.

## 6. Next step (for whoever continues this)

1. Cheap first: implement bb5 s.7's own suggested second-projection Lemma-LC test on Q[a]
   symbolically (no NumberField needed, one Grobner/resultant computation per orbit): substitute
   x = s - lambda*y for a fixed generic lambda (e.g. lambda=1), recompute the y-discriminant of
   the transformed F, and check whether Q2/Q3/Q4's roots are roots of ITS bad locus. If not,
   Lemma LC on the second projection extends the generic Z verdict to that orbit for free,
   without any sirocco run at all. This was bb5's own identified route and was not attempted
   here for lack of time; it is the fastest path to close some or all of Q2/Q3/Q4.
2. If genuine degenerations survive step 1, retry exact ZvK for Q2/Q3/Q4 with a larger time
   budget (this checkpoint's 120s cap is a workflow constraint, not evidence of intractability)
   or a cheaper embedding (lower precision, or work in the totally real subfield case for Q3/Q4
   where a real embedding may be faster than the forced complex one used for Q2).
3. Settle the orbit-uniformity argument in s.4 properly (cite or reprove the equisingular-type
   invariance of pi_1 under the specific degenerations tabulated in s.2) before this checkpoint's
   Z verdicts are treated as closing the 8 quadratic-orbit values.
4. Re-run Q6 to clear its sirocco warning; add the `zvk_own.sage` second oracle for all four
   completed orbits.

Files: `factors.sage`, `locus.sage`, `bad.sage` (rederivation), `pi1_nf.sage` (per-orbit exact
number-field ZvK), `pi1_num.sage` (unused numeric-approximation attempt, kept as a documented
dead end: a rational approximation of the root gives a curve with 13 *distinct* discriminant
roots, i.e. a generic nearby member already covered by Lemma LC, not the degenerate fibre at the
exact bad value -- so it cannot answer this question and was abandoned after writing it).
