# Cross-model independent review — R30_Q3_TWO_TWO_TWO_TWO_ZERO_GENERIC_G56

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r30-general-polar-rules/19-q3-two-two-two-two-zero-generic-g56.md
  sha256: 424e85ec6ed368478e6026663c64aa4e6bff96772a70fca6b0ec3ce3ab1e1072
research/r30-general-polar-rules/check_q3_two-two-two_two_zero_g56_generic.py
  sha256: b3e81b5f7199919cd3af8081414bc5fb83dc0b3c614056a2393b9c3a61457d92
```

Both match the Luna review's recorded digests exactly.

## Replay

`timeout 300 python3 research/r30-general-polar-rules/check_q3_two-two-two_two_zero_g56_generic.py`
→ **BLOCKED (environment), exit 2.** The checker invokes
`subprocess.run(['sage', '-python', '-'], ...)`. The installed sage (10.9)
in this sandbox does not accept a `-python` flag at all
(`sage: error: unrecognized arguments: -python`); it only accepts `sage
<file>` (positional) or `sage -c CMD`. This is a CLI-interface version
mismatch, not a mathematical defect — see `review_20260919_sonnet_generic_g56.py`
Part A, which extracts the byte-identical embedded `SAGE_WORKER` string from
this exact hash-verified checker and runs it via `sage <tmpfile>` instead:
it reproduces the *exact* recorded transcript verbatim, including a genuine
`msolve` run returning `[-1]`. I therefore treat the underlying mathematics
as replayed-PASS while recording the literal command as BLOCKED in this
environment. **Flag for the coordinator:** the checker's sage invocation
should be updated to a form compatible with current sage releases (e.g.
write the worker to a temp file and call `sage <file>`) so future replays
do not depend on this workaround.

## Independent derivation (`review_20260919_sonnet_generic_g56.py`)

- **Part A**: see above — full transcript reproduction via the equivalent
  invocation.
- **Part B**: dumped the four primitive residual numerators
  `(g5_a,g6_a,g5_c,g6_c)` and the legal-divisor factor `L` from the (hash-
  verified) worker, confirmed their fingerprints
  `(20,63,2),(30,180,3),(20,66,2),(30,179,3)` match exactly, then for 8
  random legal rational `(a,k)` samples computed
  `gcd(g5_a,g6_a,g5_c,g6_c)` as univariate polynomials in `T` over `Q`:
  **no sample has a common nonzero-`T` root**, consistent with msolve's
  global `[-1]` (empty-variety) result. This is a pointwise numerical
  cross-check independent of both msolve's F4 implementation and Sage's own
  polynomial arithmetic.

## Section 4 (genus/intercomponent contradiction for `(6,17)`) — hand audit

This section has **no CAS checker at all** (the frozen checker stops after
the msolve saturation; Section 4 is pure prose reasoning citing note 17's
already-checked bidegree/corner facts). Since the note's own header says
"independent review pending" for exactly this reasoning, I audited it by
hand in full:

- `delta = floor(m/2)` for a `y^2+eta*s^m` singularity (verified generally
  in my one-zero-genus-delta review): order-17 root gives `delta=8`
  (unibranch cusp), order-6 root gives `delta=3` if its own `s^4`
  coefficient coincides with `K_high`, else `delta=2` (reducible, 2
  branches) — I re-derived this from the `G_n=(4-n)*phi_n` mechanism (same
  as in the two-zero-g6-controls review) and it matches the note exactly.
- **Sharper form of the equality argument**: with `p_a=15`, corner
  `delta=6`, and `R<=2`, the additivity formula
  `sum_p delta_p = p_a+(R-1)-sum g_i <= p_a+(R-1)` gives: if `R=1`,
  `sum_p delta_p<=15`, but `6+8+2=16>15` (using the coincident-`K` figure
  `delta=3` gives `6+8+3=17`, even worse) — contradiction, so `R=2`. Then
  `sum_p delta_p<=16`, and since `6+8+2=16` is already achieved, this
  *forces* equality everywhere: both components are rational (`g_i=0`),
  the order-6 point has `delta` **exactly** 2 (not 3, independently
  confirming the note's separate "would exceed capacity 10" argument for
  the same fact), and **no other point of either component carries any
  delta at all**.
- **The intersection-number step**: `2e1+2e2=12` (bidegree `(2,e1)·(2,e2)`
  on `P1xP1`, `e1+e2=6`) is correct arithmetic. The corner contributes
  exactly `6` (the two branches there are genuinely two different global
  components, since the corner singularity type `Y^2+X^12` is itself a
  union of two smooth branches meeting with multiplicity 6). The order-17
  point is unibranch, contributing `0` (it lies on only one component, so
  it cannot be a meeting point). **I flag one arithmetic imprecision**: the
  note states "there is therefore no place for the remaining six
  intersections," but `12-6=6` is the count *before* crediting the order-6
  point's own contribution; crediting its stated maximum of `2` there
  leaves `12-6-2=4` unaccounted, not `6`. This does not weaken the
  argument — the equality forcing above shows *no point anywhere* can
  supply intercomponent intersection beyond the two named points, so even
  the smaller true shortfall (`>=4`, in fact `4` or `6` depending on
  whether the order-6 point's branches actually belong to different
  components) is still a genuine, unavoidable contradiction against the
  needed total `12`. I recommend the phrase be corrected to "at least
  four" in a future scoped repair; the PASS verdict is not affected.

## Verdict: PASS with scoped wording repair

Two items for the record, neither invalidating the mathematics:

1. **Prose staleness**: the note's own header still says "independent
   review pending" although Luna's review (note 20, `INDEPENDENT-PASS`) has
   already been recorded and hash-checked; likely this phrase was written
   before that review and never updated, and/or intended to mean the
   `cross_model_review` specifically (which this document now supplies).
2. **Arithmetic imprecision in Section 4** ("remaining six intersections"
   should read "at least four"), identified and repaired-in-effect above;
   the contradiction (hence the `(6,17)` exclusion) holds regardless.

I found no invalid step. Full agreement with the Luna review on the msolve
saturation, the bridge arithmetic, and the overall generic-chart exclusion.
Exact scope confirmed unchanged: `h*k*(h-k)*(h-2*k)!=0` two-simple-zero
stratum only, conditional on packet-13/submersion/24-unit-budget; midpoint
`h=2*k`, collisions, `b=0`, `lambda=0`, other strata/partitions, and JC2
remain explicitly open.

## Lean scope comparison

`grep -n GENERIC_G56 docs/r27-r30-formalization-provenance.yaml` in
`../jc2-formal` returns no entries: this node has **no dedicated Lean
formalization module**. (Note: `Q3TwoTwoTwoGenericG6Certificate.lean`
formalizes the `(h,k)=(1,2)` special-slice certificate that traces to the
earlier `R30_Q3_TWO_TWO_TWO_TWO_ZERO_G6_CONTROLS` node per the provenance
file, not to this node's free-position `h*k*(h-k)*(h-2*k)!=0` generic
result — see that node's review for the Lean comparison.) The Section 4
genus/intercomponent argument and the msolve saturation over free `(a,k)`
are not yet formalized. No scope mismatch, since there is no Lean claim
against this node specifically.

## Coordinator note, 19 September 2026

The reviewed checker was repaired after this review for SageMath 10.9, which
removed the `-python` stdin passthrough. Only the subprocess invocation
changed; the worker source and every mathematical assertion are byte-identical.
Reviewed digest `b3e81b5f7199919cd3af8081414bc5fb83dc0b3c614056a2393b9c3a61457d92`;
repaired digest `a5d09de9967e2efb0c19a6fc9c2fdb7492e5860318b22584602114a641a475b5`. The BLOCKED replay recorded above now runs directly.

