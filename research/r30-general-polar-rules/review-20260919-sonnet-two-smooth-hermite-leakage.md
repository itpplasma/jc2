Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# Cross-model review — R30_TWO_SMOOTH_HERMITE_LEAKAGE (note 11)

19 September 2026. `cross_model_review:` companion to
`12-two-smooth-hermite-leakage-obstruction-luna-review.md`. Does not change
`status` or `review`.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: independently confirm the `K_C` obstruction as a LINEAR
SYSTEM CONSISTENCY fact (rank vs. augmented rank), by an own-written Hensel
derivation, rather than by checking the note's own displayed left-null
dot-product.

ESTABLISHED FACTS USED: checker replay; independent computation below.

FIRST OPEN STEP: identical to the note's own — no source-to-normal-form
bridge, native rectangle, or later-contact construction is supplied; this
remains a finite two-branch model, not a literal packet-13 result.
`R30_HERMITE_ABSORPTION_GAP` (a listed dependency) is graph status `OPEN`
and is not addressed by this review.

FAILURE CRITERION: a legal instance (`h*gamma*delta*(delta+gamma*h)*lam!=0`)
for which the 4-equation/3-unknown system in `(c0,c1,c2)` is nevertheless
consistent, or a `gamma=0`/cubic-`C` instance that stays inconsistent.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: exact computation (own Sympy Hensel solver + `linsolve`/rank),
documented below.

## Frozen inputs

Base: `origin/main` HEAD `51512209`.

```text
sha256                                                            file
382dc6e9be4c95998a447fcf36ba14505d1021a2c6a7b20d27b057cbde8687d4  11-two-smooth-hermite-leakage-obstruction.md
ed025bd8f1fd1f4047fe77e0c4e033ce1acec9c9db200c2d5914b5af7aa75cc9  check_two_smooth_hermite_leakage_obstruction.py
```
Both match the digests frozen in Luna review 12 exactly.

## Replay (step 2)

```text
$ timeout 300 python3 research/r30-general-polar-rules/check_two_smooth_hermite_leakage_obstruction.py
PASS R30 two-smooth-root Hermite leakage obstruction
K_C -2*gamma*h**3*lam/(delta*(delta + gamma*h))
legal witness (h,gamma,delta,lambda)=(1,1,1,1): K_C=-1
degree-2 B specialization gamma=0: K_C=0 identically
```
Exit 0.

## Independent derivation (step 3)

Scripts: `review_20260919_sonnet_two_smooth_leakage.py` (main check) and
`review_20260919_sonnet_two_smooth_leakage_cubicC.py` (cubic-`C` extension).
Neither imports the checker's `local_contacts`; both re-derive `g1,g2,g3`
by an independently written order-by-order Hensel solve.

**(A) Own Hensel solve** reproduces `g1=0` at both roots (from `B(0)=B(h)=0`)
and gives explicit rational-function `g2,g3` in `(c0,c1,c2,h,gamma,delta,
lam)` — a different symbolic route from the note's closed-form (2)-(3).

**(B) Consistency test instead of a dot product.** The four equations
`g2=g3=0` at both roots are linear in `(c0,c1,c2)`; this review builds the
`4x3` coefficient matrix `A` and RHS `b` directly from the own-derived
`g2,g3`, then asks Sympy for `rank(A)` and `rank([A|b])`, and separately for
the (unique, since corank 1) left-null vector of `A`, applied to `b`:

```text
rank(A) = 3,  rank([A|b]) = 4   (generic instance: system OVERdetermined
                                  and inconsistent)
z.b (obstruction) = gamma*h*lam/delta
residual / K_C_expected = -(delta+gamma*h)/(2*h^2)   (nonzero on the legal
                                                       locus -> same zero set)
```
The nonzero ratio confirms `z.b=0 <=> K_C=0` exactly, i.e. this review's
independently-derived consistency functional and the note's `K_C` cut out
the same hypersurface, without assuming the note's own combination `2(C(0)
-C(h))+h(C'(0)+C'(h))` a priori.

**(C) Direct `linsolve` attempts** (no rank machinery, just asking Sympy to
solve the system) on two numeric instances:
```text
(h,gamma,delta,lam)=(1,1,1,1)      -> EmptySet            (matches K_C=-1!=0)
gamma=0, (h,delta,lam)=(1,1,1)     -> {(1/4, -2, 2)}       (matches K_C=0)
```
The unique solution `c0=1/4` at `gamma=0` matches the note's closed form
`C(root)=B1(root)^2/(4*A2)` exactly (`B1(0)=-delta*h=-1`, `A2=h^2=1`, so
`C(0)=1/4`).

**(D) Band-degree extension (own addition, not in the note's checker).**
Repeating (C) with `C` CUBIC (`c0+c1 u+c2 u^2+c3 u^3`, still on the
previously-obstructed instance `(h,gamma,delta,lam)=(1,1,1,1)`):
```text
rank(A) (cubic C, 4x4) = 4
solution: {(1/4, -3/2, 13/4, -1)}
```
The system becomes square/full-rank and solvable on the SAME instance that
was inconsistent for quadratic `C` — an independent, computational
confirmation of the note's own prose remark ("If `C` is allowed degree
three, its four Hermite data are freely interpolable and this particular
... obstruction disappears"), not just a restatement of it. This matches
the general degree-boundary table computed for the sibling node
`R30_CONTACT_STAIRCASE_HERMITE` in the companion review
`review-20260919-sonnet-contact-staircase-hermite.md` (`review_20260919_
sonnet_contact_staircase.py`, part B): the underlying `4x(d+1)` confluent
Hermite matrix has left-nullspace dimension `1` at `d=2` and `0` at `d=3`,
for two nodes with prescribed value+derivative — the same generic
phenomenon reappearing in both the abstract two-point evaluation matrix and
this concrete two-smooth-root model.

## Hunt for specific failure modes (step 4)

- **Illegal division**: none introduced; the rank/consistency route avoids
  ever dividing by `delta`, `delta+gamma*h`, or `gamma` explicitly (unlike
  the note's own coordinate formulas), so this independently sidesteps the
  question of whether those divisions are legal and still gets the same
  answer.
- **Sharpness of every named hypothesis**: `h=0` collides the roots (not
  tested, out of scope by construction); `gamma=0` and `lam=0` were tested
  directly and both make the obstruction vanish, matching the note.
  `delta=0` or `delta+gamma h=0` were not separately re-tested here (the
  note already documents these as illegal-chart strata, not sharpness
  claims about `K_C`).
- **Quantifier drift**: none found beyond what the note already states —
  this is a fixed finite characteristic-zero model (`A=u^2(u-h)^2`, cubic
  `B`, quadratic `C`, fixed `s^3` leakage), not the literal packet-13
  source; this review changes nothing about that scope.

## Agreement/disagreement with the Luna review

Luna review 12 reaches **INDEPENDENT-PASS, EXACT-FINITE-MODEL-SCOPED** and
verifies the same formulas by re-deriving them in the same style as the
checker. **Agreement, no disagreement**: this review reconfirms the same
numerical conclusions (nonzero on the legal locus, zero at `gamma=0`) by an
own Hensel derivation and a rank/consistency test rather than a dot
product, and additionally confirms computationally (not just by citing the
note's prose) that cubic `C` removes the obstruction on the same
previously-obstructed instance. Neither review closes the dependency on
`R30_HERMITE_ABSORPTION_GAP` (OPEN) or supplies a source bridge.

## Lean scope comparison

`grep -rl "TWO_SMOOTH_HERMITE\|two-smooth-hermite\|leakage" JC2Formal/`
returns no Lean file. As with `R30_CONTACT_STAIRCASE_HERMITE`, the only
related Lean modules are the generic reusable
`HermiteJets.lean`/`HermiteLinear.lean`/`HermiteInterpolation.lean`/
`AffineHermite.lean` infrastructure, none of which cites this note or
formalizes its specific `K_C` obstruction; no
`docs/r27-r30-formalization-provenance.yaml` entry exists for this node.
**No scope mismatch**: this is anticipatory scaffolding under
`../jc2-formal/CLAUDE.md` section 6, not a claimed formalization of this
node, so there is nothing to overclaim.

## Verdict

**PASS, agrees with Luna review 12's INDEPENDENT-PASS.** Independently
reconfirmed via an own-written Hensel derivation, a rank/consistency test
(rather than the note's own dot-product), direct `linsolve` on legal and
`gamma=0` instances, and a new cubic-`C` extension confirming the
degree-boundary claim computationally. No wording repair needed.

## Scope

Independently established: the `K_C` obstruction is nonzero exactly on the
stated legal locus and vanishes at `gamma=0` or when `C` is allowed cubic,
confirmed via linear-system consistency rather than a pre-given null
vector. Not established here or anywhere yet: `R30_HERMITE_ABSORPTION_GAP`,
any source-to-normal-form bridge, any native rectangle or later-contact
construction, any uniform Hermite-incompatibility theorem, any Lean
formalization of this statement, or any Keller/unrestricted-JC2 conclusion.
