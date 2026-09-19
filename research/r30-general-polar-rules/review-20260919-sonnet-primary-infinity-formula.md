# Working review — R30_PRIMARY_INFINITY_FORMULA

**Model:** Claude Sonnet (Sonnet 5, `claude-sonnet-5`). Cross-model
independent review by Claude Sonnet; the Luna Max review is recorded
separately in the node's `review:` field (this node currently has none). This
is a working review under the repository owner's 2026-09-19 decision that
reviews target only the live dependency set; recorded in the node's
`cross_model_review:` field. It is not the final independent/publication-gate
review.

## Frozen inputs

- Base commit: `487014800e3b27c5afc04bff05a3b4a8efaeba83` (origin/main,
  "Promote reviewed q3 normalization and completeness").
- Reviewed files and SHA-256:

```text
research/r30-general-polar-rules/00-general-polar-rules-and-falsification-programme.md
  33255d3f1bbe27dfc29535577b6f05db5e61dc2ea621af17bea079817e1f574b
research/r30-general-polar-rules/check_general_polar_rules.py
  2959ac48d78d26ed10ba488da1961db96b1d83eaa7d3d1627d2528db7a7eee59
research/r30-general-polar-rules/09-toric-primary-critical-determinant.md
  b56d3ba4aaafac5aa1b3dfd6e84dcbc036956e51a1c94260d6e02fdbc2492184
research/r30-general-polar-rules/check_toric_primary_critical_determinant.py
  5d8e22e2d86d7a89d7e1a467e689271b8951cee7a62f3de4e3227600007e1336
```

The note-09/checker digests are unchanged since the earlier
`10-toric-primary-critical-determinant-luna-review.md`, which already gives
an `INDEPENDENT-PASS` for the *separate* node `R30_TORIC_PRIMARY_CRITICAL_DETERMINANT`
(the sparse-seed formula `I=M(D-k-1)-b` and the critical-determinant identity,
proved exactly for that family). This review does not repeat that work; it
targets the part of `R30_PRIMARY_INFINITY_FORMULA` that is **not** covered by
that earlier review: the candidate `I_primary(r)=10r^2-6r-1` for the complete
`(2r)x(3r)` normalized deformation family, which remains
EXACT-COMPUTATION-SCOPED (finite samples only, no all-`r` proof).

## 1. Existing-review search

`grep -ril` for the node id and for `general-polar-rules`/`primary-infinity`
under `research/` and `docs/` finds no prior review of
`R30_PRIMARY_INFINITY_FORMULA` itself (unlike `R30_TORIC_PRIMARY_CRITICAL_DETERMINANT`,
which is reviewed in note 10). The proof-graph entry for this node currently
has no `review:` key at all (only `files:`); this is the first working
review.

## 2. Replay

```text
$ timeout 300 python3 research/r30-general-polar-rules/check_general_polar_rules.py
...
full-family primary samples: [(2, 27), (2, 27), (3, 71), (3, 71), (4, 135)]
...
$ timeout 300 python3 research/r30-general-polar-rules/check_toric_primary_critical_determinant.py
PASS R30 sparse toric primary/critical determinant theorem
case results (a,b,k,r,I_primary,N_crit): [(1,1,2,2,9,5), (2,1,2,2,27,9), (2,1,2,3,71,13), (2,1,3,2,31,13), (2,2,2,2,34,10), (3,1,2,2,53,13), (2,9,10,2,115,49)]
```

Both **PASS**, real time well under a second each.

## 3. Independent recomputation (r=2,3)

Script: `review_20260919_sonnet_primary-infinity-formula.py` (same folder),
deterministic, seed 20260919, no network. Method, as suggested by the task
and genuinely different from the note's `sympy.resultant`-valuation checker:
**Singular local standard basis with `ds` ordering and `vdim`** (a
Buchberger/local-Groebner-based local-multiplicity algorithm, not a
Sylvester-resultant order).

Two additional design choices for independence:

- The **deformation-family definition** (`deformation_basis(r)`, a
  nullspace construction) is reused as-is: it is bookkeeping that defines
  which family is being tested, not the disputed claim.
- The **specific family members tested are new**, not the note's own
  witnesses (which use coefficients `((i+2*test)%5)-2` for `test in {0,1}`);
  here random integer combinations of the same basis (seed 20260919) are
  used instead, so Singular is not just re-certifying the exact polynomials
  the note already checked.
- The chart-completeness precondition is checked explicitly for each
  instance: `F(X,0)` must be a pure monomial in `X` (so the entire
  intersection at `s=0` sits at the single point `X=0`, and the leading
  `X`-coefficient of `F` must not vanish at `s=0` (no branch escapes to
  `X=infinity`). Both were verified, not assumed.

Replay:

```text
$ timeout 300 python3 research/r30-general-polar-rules/review_20260919_sonnet_primary-infinity-formula.py
r, trial, coeffs[:4], F(X,0) pure monomial, no X=infinity branch, resultant-order, Singular-local-vdim, expected(10r^2-6r-1)
(2, 0, [2, -3, 3, -1], True, True, 27, 27, 27)
(2, 1, [2, 1, -1, -3], True, True, 27, 27, 27)
(3, 0, [-3, 0, -3, -3], True, True, 71, 71, 71)
(3, 1, [-3, -2, 3, -1], True, True, 71, 71, 71)
ALL PASS: review_20260919_sonnet_primary-infinity-formula
```

`10*2^2-6*2-1=27` and `10*3^2-6*3-1=71` are both exactly reproduced by
Singular's local `vdim` on fresh random family members, agreeing with the
sympy resultant order to the integer. No counterexample found for `r=2,3`;
`r=4` (value 135, per the note) was not independently recomputed here
(Singular local vdim on the `r=4` chart is more expensive and `r=2,3` already
satisfies the task's request).

## 4. Hunt for omitted strata / illegal division / quantifier drift

- **Chart-completeness, checked not assumed**: confirmed for every tested
  instance that `F(X,0)` is a pure `X`-monomial and the leading `X`-degree
  coefficient of `F` does not vanish at `s=0`. Had either failed, the
  resultant-order and the Singular local-vdim numbers would not both equal
  the *full* selected-infinity contribution (some intersection could sit at
  a different `X0`, or escape to `X=infinity`). This is exactly the
  chart-completeness caveat the base note (§1) names generically ("a chart
  that sends one branch to infinity is incomplete unless a companion chart
  supplies it") — here confirmed to hold for these instances, not proved for
  the whole family.
- **Quantifier drift, none introduced, but present in the underlying node**:
  the node's own `result`/`missing` fields are explicit that "27, 71, 135"
  are finite deterministic samples, not an all-`r` theorem, and that "the
  degree-uniform formula for arbitrary native deformation spaces remains
  OPEN." This working review does not close that gap; it only strengthens
  the r=2,3 evidence with a second, independent algorithm and fresh
  instances. No wording repair is needed: the note already states the exact
  scope correctly (EXACT-COMPUTATION-SCOPED, finite tests, "not evidence
  that exceptional coefficient strata are harmless").
- **Illegal division**: none found; Singular's local ring computation over
  `QQ` with `ds` ordering does not require any legal-divisor argument beyond
  what the resultant computation already assumes (isolated common zero at
  the origin), which both methods independently confirm by returning a
  finite `vdim`/resultant order rather than an identically-zero resultant.

## 5. Lean consumer scope comparison

`docs/r27-r30-formalization-provenance.yaml` (in `../jc2-formal`) records,
for `R30_PRIMARY_INFINITY_FORMULA`: `upstream_evidence_status:
EXACT-COMPUTATION-SCOPED`, `formal_module: null`,
`formal_theorem_interface: null`, `formal_verification_status:
NOT_APPLICABLE`. **This node has no Lean consumer at all.** This matches the
node's OPEN/finite-sample status exactly: the repository's fail-closed
formalization policy (jc2-formal `CLAUDE.md` §5, "OPEN results are never
introduced as axioms or hidden inside structures") correctly keeps this
candidate formula out of the kernel-checked development until it is proved
uniformly. No scope drift is possible here because there is no Lean
statement to compare against; this is the intended, conservative outcome.

## Verdict

**PASS** at the exact stated scope (finite samples for `r=2,3,4`, now also
`r=2,3` independently reproduced by a second algorithm on fresh instances).
No wording repair needed. The degree-uniform formula for arbitrary `r` and
arbitrary native deformation spaces remains explicitly OPEN, exactly as the
node already states, and correctly has no Lean formalization.

Exact scope of this PASS: the candidate `I_primary(r)=10r^2-6r-1` on the
displayed normalized `(2r)x(3r)` chart, confirmed for `r=2,3` by both
resultant order and Singular local `vdim` on multiple family members; not a
proof for general `r`, and not evidence about exceptional coefficient strata
outside the tested instances.
