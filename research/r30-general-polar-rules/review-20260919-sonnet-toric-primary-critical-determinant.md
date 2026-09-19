Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# Cross-model review — R30_TORIC_PRIMARY_CRITICAL_DETERMINANT (note 09)

19 September 2026. This is the `cross_model_review:` companion to
`10-toric-primary-critical-determinant-luna-review.md`, not a substitute for
it. It does not change `status` or `review`.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: independently confirm `I_primary = M*(D-k-1)-b` and
`N_crit = a*k*r+b` for the note 09 sparse seed by methods unrelated to the
note's own resultant-valuation and exponent-determinant arguments.

ESTABLISHED FACTS USED: the checker replay and the independent Singular
computations below.

FIRST OPEN STEP: identical to the one named by the note and by Luna review
10 — the source-to-normal-form bridge (every intended native
selected-infinity branch is represented by the displayed `Phi`/`Psi` charts,
with no omitted toric/coefficient-zero strata). Not addressed here.

FAILURE CRITERION: a genuinely new `(a,b,k,r)` giving `I_primary` or
`N_crit` different from the closed-form formulas, or a local/global
multiplicity computed by an independent algorithm disagreeing with the
resultant-valuation/exponent-determinant values.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: exact computation (Sage + Singular, distinct algorithms from
the note's sympy resultant route), documented below.

## Frozen inputs

Base: `origin/main` HEAD `51512209` (worktree
`task/review-hermite-toric-sonnet-20260919`).

```text
sha256                                                            file
b56d3ba4aaafac5aa1b3dfd6e84dcbc036956e51a1c94260d6e02fdbc2492184  09-toric-primary-critical-determinant.md
5d8e22e2d86d7a89d7e1a467e689271b8951cee7a62f3de4e3227600007e1336  check_toric_primary_critical_determinant.py
df328eb5eedabb1931982de3c535bf7c001a7d42ad77886a7e5051890590c208  10-toric-primary-critical-determinant-luna-review.md
```

All three digests match those frozen in Luna review 10 — no drift since
that review.

## Replay (step 2)

```text
$ timeout 300 python3 research/r30-general-polar-rules/check_toric_primary_critical_determinant.py
PASS R30 sparse toric primary/critical determinant theorem
case results (a,b,k,r,I_primary,N_crit): [(1,1,2,2,9,5), (2,1,2,2,27,9),
  (2,1,2,3,71,13), (2,1,3,2,31,13), (2,2,2,2,34,10), (3,1,2,2,53,13),
  (2,9,10,2,115,49)]
```
Exit 0, well under the cap. Note the checker already carries the task's
named replay `(2,9,10,2) -> (115,49)` — this is the SAME sympy
resultant-valuation route as the rest of the checker, not yet an
independent confirmation; that is supplied below.

## Independent derivation (step 3)

Scripts: `review_20260919_sonnet_toric.sage` (primary I/N_crit, three
instances, two different lambda values) and
`review_20260919_sonnet_toric_extra.sage` (opposite-chart check and a
lambda=0 sharpness probe). Both use Sage's Singular interface, never sympy
resultants — a genuinely different algorithm family from the note/checker.

**(A) `I_primary` as a LOCAL intersection multiplicity, not a resultant
valuation.** `F(X,0)=a*r*X^{M-1}` and `G(X,0)=r(k+b)X^M` both vanish only at
`X=0`, so `ord_s Res_X(F,G)` at `s=0` equals the local intersection number
`I((F,G);(0,0))` in the `(X,s)`-plane. This was computed directly with
Singular's local standard basis (Mora algorithm, ordering `ds`) and `vdim`,
with no elimination/resultant step at all:

```text
$ timeout 280 sage review_20260919_sonnet_toric.sage
case  I_primary(local-vdim)  N_crit(global-vdim,lambda=1)  N_crit(global-vdim,lambda=7/3)
(2, 1, 2, 2)   27   9   9
(2, 9, 10, 2)  115  49  49
(3, 5, 2, 3)   238  23  23
```
`(2,1,2,2)` reproduces the note's own worked example; `(2,9,10,2)` is the
task's named replay, now confirmed by an unrelated algorithm; `(3,5,2,3)` is
a genuinely new lattice point (not in the checker's case list) — by hand,
`M=9,N=21,D=30`, `I_primary=9*(30-2-1)-5=238`, `N_crit=3*2*3+5=23`, matching
the local/global multiplicities exactly.

**(B) `N_crit` as a GLOBAL vector-space dimension, not the exponent
determinant.** The actual ideal `(P_x,P_y)` in `QQ[x,y]` (the real sparse
seed, not a chart) was built directly from `H=y^k(x^a y^b-1)`,
`P=H^r+lambda*x`, its Groebner basis computed under `dp`, `dim` checked to
be 0 (confirming isolated critical points, no positive-dimensional
component), and `vdim` read off as the total critical count with
multiplicity. Matches `a*k*r+b` on all three instances and both tested
`lambda` values (1 and 7/3, ruling out an artifact of `lambda=1`).

**(C) Opposite-chart local multiplicity**, same local-vdim method applied
to `Psi_y` and `M*Psi-s*Psi_s` at `(y,s)=(0,0)`:
```text
opposite (2,1,2,2)  (15, 15)
opposite (2,9,10,2) (111,111)
opposite (3,5,2,3)  (160,160)
```
(first number = local vdim, second = `(M-1)*(N-1)`) — confirms eq. (11) of
the note by the same independent local method, on the new point too.

**(D) Sharpness probe (`lambda=0`).** With `lambda` forced to `0`, the
ideal `(P_x,P_y)` becomes 1-dimensional (Singular `dim=1`) on both
`(2,1,2,2)` and `(2,9,10,2)`: the critical locus stops being a finite set of
points, confirming `lambda!=0` is load-bearing for the isolated-point count
`N_crit`, not a decorative hypothesis.

## Hunt for specific failure modes (step 4)

- **Omitted strata**: checked the claim "no critical point on a coordinate
  axis" directly — `P_x|_{y=0}` and `P_x|_{x=0}` are honestly nonzero
  constants/expressions in the actual ideal computation (not merely
  asserted), and the global `vdim` equals `N_crit` exactly with no residual
  axis contribution, on both tested `lambda`. No native/toric branch outside
  the displayed charts was tested (out of scope, see "first open step").
- **Illegal division**: none found; the local-vdim and global-vdim routes
  used here have no division-by-a-vanishing-expression step, unlike the
  note's own row-reduction argument in eq. (7)-(8) (there explicitly framed
  as a torus operation, not an affine division) — this independent route
  sidesteps that question entirely and still gets the same numbers.
- **Quantifier drift (sparse seed vs. general native support)**: confirmed
  present and unchanged from the note's own framing — `I_primary`/`N_crit`
  are proved for the *displayed normalized charts* of the *positive sparse
  seed*, not for an arbitrary native deformation. This audit adds no new
  drift and closes none of the existing gap.
- **Lambda positivity/sign**: `a,b,k` positive integers and `r>=2` were kept
  exactly as stated; no relaxation was tested.

## Agreement/disagreement with the Luna review

Luna review 10 reaches **INDEPENDENT-PASS, EXACT-COMPUTATION-SCOPED** and
replays the same sympy checker, including the `(2,9,10,2)` case, without an
independent algorithm. **Agreement, no disagreement**: this review confirms
every numeric claim reachable from notes 09-10 (`I_primary`, `N_crit`, the
opposite-chart term, the conservation identity) by two algorithms
(Singular local standard-basis colength; Singular global Groebner-basis
`vdim`) that share no code path with the note's sympy `resultant()`/
`valuation()` routines, on the note's own example, the task's named new
instance, and one further genuinely new lattice point `(3,5,2,3)`. Both
reviews independently name the identical open dependency (the
source-to-normal-form bridge); neither review closes it.

## Lean scope comparison

`JC2Formal/R30/ToricPrimaryDeterminant.lean` (324 lines) formalizes only the
**integer-arithmetic shell**: `M,N,D`, the signed/natural forms of
`I_primary` and `N_crit` as plain `def`s (not tied by any Lean theorem to an
actual resultant valuation or an actual critical-point count), the exponent
matrix and `exponentMatrixDeterminant_eq_affineLatticeDeterminantInt`, and
the conservation identity `conservation_identity_int` as ring arithmetic.
Its own header states explicitly: "No source-to-normal-form assertion,
deformation statement, chart-completeness claim, resultant theorem, Keller
conclusion, or JC2 conclusion is made here," matching
`docs/r27-r30-formalization-provenance.yaml`'s
`formal_verification_status: "... integer/lattice arithmetic only and
non-load-bearing"`. This is a faithful, non-overclaiming scope match: the
Lean module proves less than note 09 (it never proves `I_primary` equals
the actual resultant order, nor that `N_crit` equals the actual affine
critical count — those remain research-side, exactly as this review
reconfirms above), and it says so. No scope-mismatch finding here.

## Verdict

**PASS, agrees with Luna review 10's INDEPENDENT-PASS**, now with
independent confirmation by two algorithms unrelated to resultant valuation
on the note's own example, the task-named `(2,9,10,2)` replay, and one new
lattice point `(3,5,2,3)`. No wording repair needed.

## Scope

Independently established at review scope: `I_primary=M*(D-k-1)-b` and
`N_crit=a*k*r+b` for the displayed sparse seed and normalized charts, by
local/global multiplicity computation distinct from the note's resultant
route, plus a `lambda=0` sharpness control. Not established here or
anywhere yet: the source-to-normal-form bridge, arbitrary Newton data,
zero-residual/coefficient-zero strata, any Keller or unrestricted-JC2
conclusion.
