# Gen_P independent oracle attempt: infrastructure validated, checkpoint items OPEN

Card (Sonnet exact-computation worker, w4r3, 23 Sep 2026, base c5782fc0; writes only this directory)
- Claim: none proved or refuted. This packet reports an attempted INDEPENDENT oracle for w4r2's tree-connector
  claims (a)/(b)/(c), using sage's sirocco-certified `braid_monodromy` (interval-arithmetic root tracking,
  distinct from w4r2's own path-tracking `oracle4.py`) instead of numerical path tracking.
- Status: OPEN. No checkpoint item (a), (b), (c) is completed. What is verified EXACT-COMPUTATION-SCOPED: for
  the Gen_3 control curve B4 = (t^3-3t, t^4-2t^2), sage's certified discriminant locus of
  f = Res_t(p-x, y-q) is exactly {-2, 0, 2} (matches w4r2/r1-r4's census exactly, no rounding). braid_monodromy
  returns 3 braids on 3 strands, one per discriminant point, EXACT Tietze words (not reproduced from w4r2 code).
- Depends on: sage 10.9 with sirocco (`sage.schemes.curves.zariski_vankampen.braid_monodromy`), independent of
  oracle4.py/oracle_gen.py (read only, not called).
- Novelty: no prior packet in repo-atlas/PLAN uses sage's certified braid_monodromy as an oracle for Gen_P.
- Controls: not reached (see gap below); B4 discriminant match above is the only control datum obtained.
- First gap (blocking, unresolved in budget): sage's `braid_monodromy` returns Artin generators for a
  "geometric basis" of loops around the discriminant points, in an INTERNAL base-point/path ordering that I
  could not pin down exactly within budget. For B4 the three returned words are (Tietze, generator=sigma_1
  swaps strands 1,2, sigma_2 swaps 2,3):
  - disc point -2: (1,2,1,2,1,1,1,-2,-1,-2,-1)  [length 11]
  - disc point  0: (1,2,1,2,-1,-1,2,1,2,-1,-1,-1)  [length 12]
  - disc point  2: (1,1,1)  [length 3]
  The asymmetry (short word for one endpoint, long words for the other two) shows these are NOT bare local
  half-twists at each branch point but full transports along sage's own base-point path, which need not equal
  the tree-connector arms of w4r2 sec. 3 (direct arm from x0, no detour). Composing these with an
  independently-chosen Artin action to build b_w and testing (m,b_w) by Stallings folding, as the task
  specifies, requires first proving these two constructions give conjugate/equal loops up to the automorphism
  that does not change the basis/non-basis verdict. I did not establish this correspondence rigorously, so any
  folding result built directly from these words would be an unverified guess dressed as an independent
  check -- exactly what the task instructions rule out ("never resolved by fiat"). I stopped rather than report
  a false confirmation or false discrepancy.

## What was actually run (all exact, all under `timeout 120`)

1. `f = Res_t(p(T)-x, y-q(T))` computed in `QQ[x,y]` for B4 (`p=T^3-3T`, `q=T^4-2T^2`), exactly:
   `f = -x^4 - 6x^2 y + y^3 + 2x^2 - 6y^2 + 9y`. Degree 3 in y confirms 3 strands (matches n=3).
2. `Dx = Res_y(f, f_y)`, roots over CC (exact rational roots): `{-2, 0, 2}` with no residual imaginary parts,
   matching Lemma 2's model exactly (crit values ±2, one 1-3 node at x=0). This is a genuine independent
   cross-check of the census/model claim in r1-r4 sec. 2, done by resultant+discriminant rather than by the
   `q'` factorization argument there -- and it agrees.
3. `sage.schemes.curves.zariski_vankampen.braid_monodromy(f)` returned 3 braids on 3 strands (sirocco-based,
   certified path tracking) -- confirmed to run and terminate in under 10s. Words recorded above.
4. Did NOT complete: recovering sage's base-point convention (real point vs. point at infinity, sweep
   direction) from source/docs within budget; building the Artin action of a braid on `FreeGroup(n)` and
   composing with the tree-arm structure of curves A/B (degree 4, w4r2 sec. 4); any GAP nonabelian-pi_1 search
   for a new curve.

## Why I stopped here rather than push a guess

The task explicitly requires that a disagreement with w4r2's 10/18, 10/14-out-of-30 counts be reported as a
discrepancy, not resolved by fiat, and that no computation be invented. Building b_w from sage's raw geometric
braid words without confirming they correspond to the SAME loops (direct tree arm + lasso, not sage's own
possibly-different path routing) risks reporting either a spurious "discrepancy" (wrong convention makes a
clean class look dirty or vice versa) or a spurious "confirmation" (the words look plausible but test the
wrong loops). Neither is an acceptable independent check. The honest report at this checkpoint is: the
infrastructure for a certified, sirocco-based oracle is now proven usable in this repo, exact and independent
of w4r2's numerics, but the checkpoint's exact deliverables -- (a) control + dirty-class recovery, (b) the
10/18, 10/14 recount, (c) a certified nonabelian new curve with a tree-connector census -- are not reached.

## Concrete next step for whoever continues this

Before trusting any b_w built from `braid_monodromy` output: (i) read
`sage.schemes.curves.zariski_vankampen` source (`fundamental_group`/`braid_monodromy` internals) to pin down
the base point and path convention exactly (likely documented as "a line below the real axis" or similar in
the source, not just the docstring); (ii) validate that convention on B4 by checking the PERMUTATION
(abelianized action) of each returned braid equals the transposition predicted by Lemma 2's tree
(disc point -2 and 2 should each swap exactly the two tau's merging there; disc point 0 should swap tau_1,
tau_3 as an ordinary node) -- this permutation check is cheap and exact, and is the first concrete gate; only
after it passes should Stallings folding of composed words be trusted as an independent oracle. I did not
reach the permutation check within this session's budget.

## Files

- `step1.sage`, `step2.sage`: exact resultant/discriminant/braid_monodromy computation for B4 (both rerunnable,
  under `timeout 120`, no polling).
- `step3.sage`: incomplete stub (curve A setup), not run to completion; left for the next worker, not claimed
  as a result.
