# R7 two-active-component common-fibre search (quadratic-shear coordinates), checkpoint

- Claim: for 4 explicit small two-active supports (deg <= 5 in a parameter
  t, replacing the failed census research/coord-20260922/bb2-r7-no-common-fibre-census/),
  under the coordinate group x = X + b(Y + g2 X^2) with (b,g2) generic
  (nonzero leading coefficient of both derivatives f_i'), NO common totally
  ramified fibre p_i = a + c_i(t-t_i)^{r_i} exists. Cubic shear (g3 X^3) and
  the degree-drop boundary loci (b=0 or g2=0) are NOT decided here.
- Evidence status: EXACT-COMPUTATION-SCOPED. Scope: 4 hand-picked support
  pairs, quadratic-shear-plus-affine coordinates only (b,g2 with nonzero
  leading coeff), no actual-source (Keller map) link asserted.
- Base commit: dceb9de8.
- Cell: R7, multi-active residual, attack 4 of FA/09 section 5 (Claude's
  counterexample-search part), replacing bb2-r7-no-common-fibre-census
  (bad bridge: tested only fibre value a=0, see its review-opus).
- Mechanism: f_i has a totally ramified fibre at a iff f_i'(t) is a pure
  power c(t-t0)^{m}; eliminate t0 linearly from the top two coefficients of
  f_i' (kept symbolic in b,g2, not substituted post hoc), clear denominators,
  then SATURATE the resulting ideal away from {lc1=0} u {lc2=0} via a
  Rabinowitsch variable z with z*lc1*lc2=1 (this is the fix for the
  denominator-clearing artifact found below); unit ideal over Q => no
  generic-degree solution over C-bar.
- Depends on: connector Theorem A (research/connector-20260923/multi-active-fixed-core/proof.md
  s.0), same as the retracted census; still IPWS, not extended by this work.
- Controls: punctured-plane C*xC pairs -- the pure-monomial members of the
  search (S1) are exactly this control; the saturation correctly discards
  their b=0 trivial "solution" as a degree-drop artifact, see s.2. Danielewski
  étale maps A^2->Y_(l+1) (research/autonomous-20260922/danielewski-general/review-luna/review.md)
  -- N/A, different map type, not tested. Fold cusp W=(z^3+wz,w) -- degree
  3/1, still trivially ramified via the linear coordinate w alone; excluded
  from the search by the same convention as the census (monomial coordinate
  case), untested by this code. Briancon (no mate) -- not tested, different
  mechanism. 3D control docs/control-normalization.md (Theorem C) -- not
  tested; this is a 2D-target plane-curve computation, no 3-fold analogue
  attempted; noted only as a control the argument does not touch. RK maps --
  not tested.
- First gap: boundary loci b=0 or g2=0 (where a derivative's assumed
  generic degree drops) are excluded by the saturation but NOT separately
  decided; cubic shear g3 is spot-checked on one pair only (S1, non-unit
  Groebner basis, meaning existence is NOT yet excluded there); the sirocco
  pi_1 / GAP step of the task (mu<=8 Keller-type search) was not reached --
  this file stops at the census-table checkpoint as instructed.

## 1. What the retracted census got wrong, and the fix

`bb1-r7-no-common-fibre-census` tested `d f f'' = (d-1) f'^2`, which
characterizes `f = c(t-t0)^d` (fibre value **a = 0** only), not the general
totally-ramified condition `f - a = c(t-t0)^d` for free `a` (review-opus,
first bad bridge). The correct condition is on `f'` alone: `f'` must be a
pure power `c(t-t0)^{d-1}`, independent of `a`; `a` is then read off as
`f(t0)` and the two components' `a`-values are equated separately (see
Method below). This search fixes that bridge and, on top of it, extends
the coordinate group from affine-linear `x = aX+bY+c` to `x = X + b(Y+g2
X^2[+g3 X^3])`, i.e. an affine combination of `X` with a degree-<=3
triangular shear of `Y`, per the task's mandate (not only affine-linear
maps).

A second, independent bug was found and fixed during this run: building
`f_i` with a shear parameter (`g3`) present, deriving the elimination
equations symbolically in that parameter, and only THEN substituting the
parameter to 0 to "turn it off" is UNSOUND -- the elimination divides by the
derivative's leading coefficient, which itself carries a factor of that
parameter when it is the top-degree term; substituting 0 afterwards
silently deletes a real equation (a `0/0`-type artifact) and returns a false
"solution exists for all (b,g2,g3)" verdict for 3 of the 4 pairs on the
first pass. Fix: build `f_i` with only the ACTIVE shear parameters present
from the start (never introduce an unused higher-shear term). A third
artifact of the same kind (spurious solutions where `b=0` or `g2=0` make
the assumed leading coefficient vanish) was caught by explicit
verification (S4's apparent solution `(b,g2)=(1,0)` collapses `f_2` to the
monomial `t^4` and `f_1'` factors as `(t+1)(3t-1)`, NOT a pure power --
confirming the "solution" was spurious) and is now excluded systematically
by the Rabinowitsch saturation `z*lc1*lc2=1` added to the ideal.

## 2. Method (independent double check)

- Method A (proof-grade): symbolic Groebner basis over Q of the saturated
  ideal in `(b,g2[,g3],z)`; unit ideal (`{1}`) means no solution with both
  `lc_i != 0`, hence no common fibre at the assumed generic degrees.
- Method B (corroboration only, per the earlier review's own caveat that a
  GF(p) scan cannot certify nonexistence over C): brute-force scan over
  `GF(1009)`, `b in [1,300]`, `g2 in [0,15)`, testing `f_i'` pure-power via
  `deg gcd(f_i', f_i'') = deg f_i' - 1` (a gcd-based test, not the
  coefficient-ratio elimination of Method A -- a genuinely different code
  path). 0 hits, consistent with the Method A unit-ideal verdicts; this is
  a bounded corroboration, not an independent proof.

## 3. Table of supports (checkpoint deliverable)

All four supports: `deg X_i, Y_i <= 3`; quadratic-shear coordinate group
`x = X + b(Y + g2 X^2)`.

| support | C1 = (X1,Y1) | C2 = (X2,Y2) | deg f1', f2' | generic-degree common fibre? | note |
|---|---|---|---|---|---|
| S1_cusp_swap | (t^2, t^3) | (t^3, t^2) | 3, 5 | **NO** (unit ideal) | pure-monomial control; b=0 gives the trivial a=0 fibre via x=X alone (correctly discarded by saturation as a degree-drop case, not a genuine (b,g2)-solution) |
| S2_cusp_quartic | (t^2, t^3) | (t^3, t^4-t) | 3, 5 | **NO** (unit ideal) | |
| S3_shift_cusps | (t^2, t^3+t) | (t^2+t, t^3) | 3, 3 | **NO** (unit ideal) | symmetric bidegree pair |
| S4_deg3_deg4 | (t^3-t, t^2) | (t^2, t^4-t^2) | 5, 3 | **NO** (unit ideal) | naive (pre-saturation) run had spurious hits (b,g2)=(0,*),(1,0); both verified NOT pure-power directly (s.1) |

Cubic-shear spot check (S1 only, `g2,g3` both free, `b` fixed generic
structure as above): Groebner basis size 2, **NOT** a unit ideal -- the
extended cubic-shear group is not excluded for S1 by this run; genuine
solutions were not extracted (time budget). This is the task's residual: R7
supports are not yet shown fibre-free under the full bounded-degree
automorphism group, only under its quadratic sub-family.

## 4. Applicability and status

No actual-source (Keller map) link is claimed for S1-S4: as in the
retracted census, these are hand-picked geometric curve pairs used to
calibrate the search method against Theorem A's hypothesis, not verified
components of any non-properness locus. The result is a non-applicability
observation under the quadratic-shear group for these 4 pairs, not an
exclusion of any RED cell, and not a counterexample candidate (no Keller
map is exhibited or tested against pi_1). Flag: **claimed-exclusion** is
not appropriate (mirrors the prior review's mislabel warning); this is
reported as **counterexample-candidate**-adjacent groundwork only, with
verdict "no progress toward closing R7" beyond a corrected, extended
search tool and a caught new soundness bug (Rabinowitsch saturation),
which is itself worth recording for future census attempts on this cell.

## 5. Stopped here (checkpoint)

Per the task's time budget, this run stops at the table above. Not reached:
(i) cubic-shear closure for S2-S4 and the boundary loci `b=0`/`g2=0` for all
four pairs (need a separate lower-degree pure-power system, not just
exclusion); (ii) any support found fibre-free needing the mu<=8 Keller-type
pi_1 search (sirocco + GAP) that the task specifies as the next stage --
not started; (iii) an independent fresh review of this file (author-only
so far, self-caught bugs noted above, not externally checked).

## Files

- `census3.py` (Method A: `pure_power_ideal`, `analyze_pair` (pre-saturation,
  kept to show the spurious-solution bug), `analyze_pair_saturated` (the
  decisive test)) and `gfcheck.py` (Method B, GF(1009) corroboration), both
  in this directory, both run under `timeout 120`. Reproduce with
  `python3 -c "from census3 import *; ..."` as in s.3, or `python3 gfcheck.py`.
