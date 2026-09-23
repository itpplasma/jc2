# R6(a)/(b) special infinity, (4,6) level-1 stratum: joint-family codimension check

**Claim.** On the special-infinity level-1 stratum of Chau type (4,6) (`a_5 = 0`, i.e.
Puiseux exponent 9/2, `delta_inf = 4`, matching T/30 sec.3), the JOINT non-birational
locus `NB_2` (only `k=2` exists, since `k | gcd(4,6)=2`) has codimension 4 in the
u-quotient, computed two independent ways (Jacobian rank at random rational points;
explicit parametric dimension count), so Lemma L's codim>=2 hypothesis holds with
margin. `NB_3` is vacuous (3 does not divide gcd(4,6)). This is exactly the ell=1
level already certified by note 35 sec.2-3 (crude bound codim>=3 there); the present
computation sharpens it to codim=4 and independently verifies it by a second method.
**Evidence status: EXACT-COMPUTATION-SCOPED** (own sympy computation, exact rationals,
random points, cross-checked by two methods; not independently reviewed).
**Base commit:** `337af69e` (HEAD at task start). **Depends on:** T/30 sec.2 (NB_k
codim formula, C/121-reviewed), T/35 sec.1-3 (level construction, unreviewed AUTHOR),
foundation-a review (Lemma S/L scope, coprime only, m'>1 extension flagged as needing
exactly this check). **Controls:** C3 (docs/control-normalization.md, no curve at all
- vacuous), C*xC punctured-plane pairs (no plane-curve stratum - vacuous), RK
(`tau_2∘(x+y^2,y)∘tau_2`, research/coord-20260922/unconventional/ideas.md sec.3 -
vacuous, no Chau type since RK maps are rational/etale on a proper open `Omega ⊊ C^2`,
not everywhere-defined polynomial self-maps, so no complete `S_F` exists to assign
`(n1,n2)` to), Briancon/Henon (vacuous, no mate / no such curve). **First gap:** the
negative control (fixed-p, single p literally frozen, q alone varying) gives codim 2-3
in my direct computation, not the literal "codim 1" of T/30's wording; what IS
literally codim 1, and reproduced below, is that *decomposability of p itself* is a
codim-1 (divisor) condition in the gauge-fixed p-space `{a1=0} ⊂ Poly_4`. I read this
as the actual mechanism behind T/30's "meets the non-birational locus in a divisor"
remark, but have not reconciled the exact phrase with a literal codim-1 q-side
locus, so I flag this as OPEN rather than claim an exact match.

## 1. Setup (exact sympy, `k=2` parametrization)

`p = xi^4 + a1 xi^3 + a2 xi^2 + a3 xi + a4`, `q = xi^6 + b1 xi^5 + ... + b6`
(coefficients `a1..a4, b1..b6`: ambient dim 10). Level-1 stratum: `b1 = 0` (`= a_5`
in T/30's naming), dim 9. NB_2: `g = xi^2 + g1 xi` (`g(0)=0`), `P = xi^2+p1 xi+p0`,
`Q = xi^3+q2 xi^2+q1 xi+q0`; `p = P(g)`, `q = Q(g)`; 6 free parameters
`(g1,p1,p0,q2,q1,q0)`.

Expansion gives `a1 = 2 g1`, `b1 = 3 g1` (both proportional to `g1`; script:
`/tmp/codim_check3.py`, output saved below). So on `NB_2`, `b1=0 ⟺ g1=0`, and this
automatically forces `a1=0` too — the level-1 condition on `NB_2` coincides exactly
with the p-gauge condition, which is itself the symmetric-member locus
(`g=xi^2`, matching T/30's `mp2_46_special` example `xi -> omega xi`).

## 2. Checkpoint (1): dimensions and codimensions

Two independent computations, both exact rational arithmetic, random rational test
points, each run under 2s:

* **Jacobian-rank method.** `J = d(a1,a2,a3,a4,b1,...,b6)/d(g1,p1,p0,q2,q1,q0)`
  (10x6). At a random rational point, `rank(J) = 6` -> `dim NB_2 = 6` in the 10-dim
  ambient, **codim 4** (matches T/30's closed-form `codim = (n1+n2)(1-1/k)-k+1 =
  10*0.5-2+1 = 4`). Restricting the domain to the submanifold `{g1=0}` (5 free
  params `p1,p0,q2,q1,q0`; this is exactly `NB_2 ∩ {b1=0}` since `b1≡3g1` vanishes
  identically there) and recomputing rank at a random rational point with `g1=0`:
  `rank = 5` -> `dim(NB_2 ∩ stratum) = 5`. Stratum dim `= 9`, so
  **codim(NB_2 ∩ stratum, in stratum) = 4**, i.e. the level-1 hyperplane meets
  `NB_2` transversally and the codimension is *preserved*, not degraded.
* **Explicit parametric count** (no Jacobian, pure dimension arithmetic): NB_2
  before the level cut is `dim = (k-1)+(n1+n2)/k = 1+5=6` (T/30's closed form,
  matches). The level-1 condition, expressed on the 6-parameter NB_2 chart, is the
  single linear equation `g1=0` (degree-1 in the parameters, confirmed above) and
  is not identically satisfied on NB_2, so it cuts dimension by exactly 1:
  `dim = 5`. Agrees with the Jacobian-rank number.

Both methods agree: **codim_joint(NB_2) = 4 >= 2** inside the level-1 stratum, and
(unchanged under u,v-translation, per T/30 sec.2) the same codimension holds in the
u-quotient. `NB_3` does not exist (`3 ∤ gcd(4,6)=2`): no degree-3 common factor `g`
can divide both a degree-4 and a degree-6 polynomial's composition structure, so
`codim_joint(NB_3) = +∞` (empty locus) trivially `>= 2`.

## 3. Checkpoint (2): negative control (fixed-p slice)

Fixing `p` to any *decomposable* value (`g1=0`, `p1,p0` fixed numeric, e.g.
`p = xi^4 - 3xi^2 + 5/3` from the random run) and letting `q` vary only over the
level-1 q-slice (`b2..b6` free, dim 5, since `b1=0` already): `Q` has 3 free
parameters and the map `Q -> (b2,...,b6)` (`g` now fixed) has Jacobian rank 3 at a
random rational point, so `dim = 3`, **codim = 2** in that 5-dim q-slice (not the
literal codim-1 wording of T/30's remark — see First gap above).

What I *do* reproduce exactly as codim 1: decomposability of `p` alone. Restricting
to `{a1=0} ⊂ Poly_4` (dim 3, coords `a2,a3,a4`), the decomposable sublocus (image of
`(p1,p0) -> (a2,a3,a4)` at `g1=0`, 2 free params) has Jacobian rank 2, so **dim 2,
codim 1** — a genuine divisor in the p-gauge-fixed space. This is the fragile
object: a fixed-p T/30-style slice necessarily either avoids this divisor (then
`NB_2` meets the slice in the empty set, no problem for Lemma L) or sits ON it (as
T/30's symmetric witness `p=xi^4-1`-type choices do), in which case the q-side
locus is codim 2-3, not obviously enough on its own without the joint argument;
jointly (p and q both free) the codimension is the clean 4 computed in Sec.2, which
is what actually restores Lemma L.

## 4. Checkpoint (3): what Lemma L still needs, and certificate coverage

With `codim_(u-quotient)(NB_2 ∩ stratum) = 4 >= 2` established (Sec.2), Lemma L
(note 26 sec.3, T/30's generic-direction repair) needs, beyond this codimension
bound, exactly the three items the foundation-a review (25/26/28, IPWS-scope)
flagged as unchecked for this class: (i) `rho` locally trivial off the residual
`Sigma` of the level-1 stratum itself (an independent genericity/Tjurina check,
analogous to `sigma_check.sage`, not run here — time budget); (ii) each vertical
divisor `(Bif_i x C) ∩ Y` connected, so its meridian maps to a meridian of `Bif_i`
(irreducibility of the relevant `Bif` components on the level-1 stratum, not
checked here); (iii) `pi_1(B'' = B' \ Bad) = 1`, which follows automatically from
`codim(Bad) >= 2` in a simply-connected `B'` (standard, and now established by
Sec.2). Items (i)-(ii) are the genuine remaining gap for this specific stratum.

**Certificate coverage.** The generic member of exactly this stratum (level 1 of
(4,6), `a_5=0`) is *already* certified group `Z` (abelian) by pre-existing,
unreviewed evidence: T/30 sec.4 `mprime_certificates.sage`
("`(4,6) special infinity a_5=0 (with p'''(0)=0): CERTIFIED Z`") and independently
by T/35 sec.2's roots-of-unity witness theorem (level `ell=1` of type `(4,6)` is
one of the certified, non-deepest levels). I did not re-run these certificates in
this session (out of time budget); I report them as pre-existing AUTHOR-level
evidence, not as something verified here.

## 5. Dedupe and relation to recent commits

Read `workers-20260921/SI-bridge-B/README` head: Bridge B's H_1=0-cover enumeration
at `mu<=8` for `(4,6)`/`(4,10)` is a *different* question (excluding nonabelian
covers by an enumeration bound) from this task (a codimension/Lemma-L transport
argument for the joint family); no overlap, nothing here redoes that enumeration.
`git log --since='4 days ago' | grep -i special`: the recent trail (`a8b37e0b`
note 30, `bfc3080b` note 35, then the SI-stein-trace/framed-adapter/Bridge-B
lineage down to `7eaa23fb` "remove zero-edge special-infinity branch") is a
**separate, later route** (Stein-trace chart identity vs. end arithmetic) that was
explicitly **retired** ("route retired, Bridge B recorded", per the
`7cbe7697` message); it does not touch the Lemma-L/codimension mechanism at all.
This task's result sharpens and independently checks `a8b37e0b`/`bfc3080b`
(notes 30/35) directly, on the still-open Lemma-L-transport question those notes
raise, and is orthogonal to the retired Stein-trace lane.

## 6. Status

Level-1 (4,6) special-infinity joint stratum: `codim(NB_2 ∩ u-quotient) = 4 >= 2`,
confirmed by two independent exact methods. Falsifier of the task's uniform
conjecture (codim=1 in every joint family) is **not observed** here: the joint
family beats codim 1 comfortably. `NB_3` vacuous. Lemma L transport for this
stratum therefore has its main numeric hypothesis satisfied; the residual gap is
the un-run local-triviality/connectivity checks of Sec.4 (i)-(ii), not the
codimension. Stopping here per checkpoint instruction (~25 min budget).

Scripts (scratch, not committed by me): `/tmp/codim_check3.py`,
`/tmp/codim_check2.py` — exact sympy, `timeout 120`, random-seeded rational points,
each run in well under the compute cap.
