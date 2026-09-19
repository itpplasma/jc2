# R30 note 50 — independent Luna Max review

19 September 2026. **PASS WITH SCOPE.** JC2 remains **OPEN**. This review
does not promote `PLAN.md` or `docs/proof-graph.yaml`.

## Frozen inputs and manifest

The candidate is the untracked
`50-q3-fourfold-allocation-synthesis.md`, with SHA-256

```text
a802df7f03a90d1420e9dfb890283f7e6f04be703c39c91370b48bfa98589d9a
```

Its declared base is
`265d143dbb1de3a1583563eebcdb9d88797cc644`; current `main` is
`ae06d54f0a093b8e3c9247256785312eaf83f39b`, a descendant. The complete
base-to-main binary patch has digest

```text
91a2a93fadce8cd4bb1f776ab44a8c9cd76262cee6c838630596dbbc9904c359
```

The candidate's named-input patch is empty and independently recomputes to

```text
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

I reconstructed the 26-path ordered manifest (the candidate gives its digest
but not the path list). Running `sha256sum` on the paths below in this order
and piping the result to `sha256sum` gives exactly
`8cceb99f0b3214b881c652590432ef5d1129240a6a6ae6261af225763258311c`:

```text
research/r29-local-repeated-root-polar/03-four-two-exclusion.md
research/r29-local-repeated-root-polar/04-uniform-fourfold-exclusion.md
research/r29-local-repeated-root-polar/05-uniform-fourfold-independent-review.md
research/r29-local-repeated-root-polar/06-uniform-fourfold-luna-max-review.md
research/r29-local-repeated-root-polar/12-four-one-one-c0-hensel.md
research/r29-local-repeated-root-polar/13-four-one-one-c0-hensel-luna-review.md
research/r29-local-repeated-root-polar/check_four_one_one_c0_hensel.py
research/r29-local-repeated-root-polar/check_four_two_exclusion.py
research/r29-local-repeated-root-polar/check_uniform_fourfold_audit.py
research/r29-local-repeated-root-polar/check_uniform_fourfold_exclusion.py
research/r29-local-repeated-root-polar/local_polar.py
research/r30-general-polar-rules/01-four-two-allocation-ledger.md
research/r30-general-polar-rules/03-four-two-open-allocation-compression.md
research/r30-general-polar-rules/04-four-two-simple-at-double-reduction.md
research/r30-general-polar-rules/05-four-two-simple-at-double-r10.md
research/r30-general-polar-rules/05-four-two-split-simple-closure.md
research/r30-general-polar-rules/06-four-two-simple-at-double-r10-luna-review.md
research/r30-general-polar-rules/06-four-two-split-simple-closure-luna-review.md
research/r30-general-polar-rules/07-four-two-c0-next-hensel-p7.md
research/r30-general-polar-rules/08-four-two-c0-next-hensel-p7-luna-review.md
research/r30-general-polar-rules/check_four_two_allocation_ledger.py
research/r30-general-polar-rules/check_four_two_c0_hensel_p7.py
research/r30-general-polar-rules/check_four_two_open_allocation_compression.py
research/r30-general-polar-rules/check_four_two_simple_at_double.py
research/r30-general-polar-rules/check_four_two_simple_at_double_r10.py
research/r30-general-polar-rules/check_four_two_split_simple_closure.py
```

All 26 paths are byte-identical at the two commits. The graph name
`R30_UNIFORM_FOURFOLD_AUDIT` is absent at both commits; the actual named node
is `R29_Q3_UNIFORM_FOURFOLD_AUDIT`. The separately reviewed R29
`FOUR_TWO_OTHER_ROOT_REPAIR` is intentionally not in this manifest.

## Replay

All seven commands printed by the candidate were rerun at current `main`; the
unchanged-input check makes this the declared-base replay as well. Every
command exited zero:

```text
check_four_two_exclusion.py                 PASS R29 [4,2] exclusion
check_uniform_fourfold_audit.py             PASS omitted C0=0 chart; intersections 7 and 9
check_uniform_fourfold_exclusion.py         PASS uniform multiplicity-four exclusion
check_four_one_one_c0_hensel.py             PASS; fingerprints 2..7 = (8,9),(12,18),(16,45),(20,84),(24,153),(28,254); Q [-1]
check_four_two_c0_hensel_p7.py              PASS; P7=(21,200), F27=(40,793); Q [-1]
check_four_two_simple_at_double_r10.py      PASS; R10=(21,1366); F_32003 unit ideal; Q [-1]
check_four_two_split_simple_closure.py      PASS; R9=(14,155); gcd_Q[T](U,V,W)=T^32
```

The P7 command replays the branch-complete R30 note-03 checker; the R10
command replays its smooth-branch predecessor; and the split-simple command
replays the allocation ledger. The finite-field saturation in the R10 output
was not treated as characteristic-zero evidence; the Q `msolve [-1]` result
is the relevant fixed-system replay. No timeout or projection-only result was
used as an exclusion.

## Allocation audit

For a nonzero degree-at-most-two global band, the complete order ledger at the
fourfold root `a` and distinct double root `c` is

```text
(ord_a B_0, ord_c B_0) in
{(0,0),(1,0),(0,1),(1,1),(2,0),(0,2)}.
```

`B_0=0` is a separate coupled stratum. The low `(0,0)` and `(1,0)` rows have
fourfold contacts `3` and `4`, while the other root contributes `1`; the
identically-zero band has the position-honest bounds `I_a<=9`, `I_c<=3`.
This ledger is exhaustive, but the displayed seven-node packet does not
close every row.

For `[4,2]`, the replayed evidence has the following exact scope:

* `(2,0)` is closed at the displayed finite quadratic-band scope. The generic
  nonzero-`C0` two-chart branch has `I_a=6`; the exceptional
  `C0=b^2/(4e)` Hensel branch has `I_a<=14`; and the branch-complete `C0=0`
  chart gives `I_a=7`, `9`, or `<=14` according as its generic, `rho=0`, or
  legal `rho!=0` subcase occurs. Since `B(c)!=0`, `I_c=1`, so every listed
  subcase is below the budget `24`.
* `(1,1)` is closed for the literal split-simple chart by the exact
  characteristic-zero projection certificate
  `gcd_Q[T](U,V,W)=T^32` on legal `T!=0`.
* `(0,1)` is closed only for the finite chart
  `B_0(t)=b t(t-j)` with `b!=0`, finite `j`, `j!=0,-1`; the R10 necessary
  system is empty on its retained legal divisor.
* `(0,2)` is **not replayed or closed by this named packet**. It is the
  quadratic band with a double zero at the separate double root. If the
  separately reviewed R29 note-10/11 repair is admitted, it gives a scoped
  coupled bound `I_a+I_c<=12`; that repair is outside this freeze and is not
  silently imported here.

The second exact missing `[4,2]` stratum is the degree-drop boundary of
`(0,1)`:

```text
b_2=0,       B_0(t)=p t,       p!=0.
```

In the finite quadratic chart this is the projective limit `j=infinity`, or
`u=1/j=0`. The R10 system explicitly saturates by `u` and reviews only
`u!=0`; it supplies no linear-`B` calculation. The boundaries `j=0` and
`j=-1` are respectively `(0,2)` and `(1,1)`, but neither identification
closes the `j=infinity` boundary. Therefore the candidate is correct not to
claim complete `[4,2]` exhaustion.

## `[4,1,1]` audit and stale-claim check

At the fixed literal normalized packet-13 cell, `e!=0` and
`d^2-4e!=0` keep the two remaining roots simple. They contribute no
opposite-infinity strict-transform units, so the fourfold root would have to
provide all `24`. The local split is exhaustive:

```text
B_0=0:                         I_a<=9
B_0(a)!=0:                     I_a=3
B_0(a)=0, B_0'(a)!=0:         I_a=4
B_0=bv^2, C0!=0, C0!=b^2/(4e): I_a=6
B_0=bv^2, C0=b^2/(4e):        I_a<=14
B_0=bv^2, C0=0, generic:      I_a=7
B_0=bv^2, C0=0, rho=0:        I_a=9
B_0=bv^2, C0=0, rho!=0:       I_a<=14.
```

The `C0=0` chart retains the `v=s w` branch, separates `rho=0`, and uses
the exact legal `P2=...=P7=0` characteristic-zero replay for `rho!=0`.
The generic nonzero-`C0` row is the two-chart nonzero branch; it does not
apply the retracted implication at `C0=0`. The R29 audit's legal local
witnesses `I=7,9` are therefore treated as falsifiers of the old one-chart
equality, not as counterexamples to the retained `I<=14` bound. No stale or
retracted `C0!=b^2/(4e) => I=6` implication is used to close either the
`[4,1,1]` `C0=0` chart or the `[4,2]` `(2,0)` chart.

Thus `[4,1,1]` is exhausted only in this fixed literal normalized cell and
only under the retained packet-13 budget, leakage, separation, and
submersion/no-common-component hypotheses. This is not an unrestricted
degree-four or JC2 conclusion.

## Verdict and first unsupported implication

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: conditional, position-honest coverage of the fixed
  q=3, ell=0, r=2 packet-13 opposite-face `[4,1,1]` cell, plus the named
  finite quadratic `[4,2]` charts.
FIRST LOCAL GAPS: `[4,2]` `(0,2)` under this manifest, and `(0,1)` with
  linear B (`b_2=0`, projective `j=infinity`/`u=0`).
FIRST BROADER UNSUPPORTED BRIDGE: transporting this fixed normalized cell to
  arbitrary source-to-chart/passport data (and hence any unrestricted JC2
  statement).
REPAIR: none required; this review records the exact manifest path list as a
  bounded reproducibility clarification. No graph/PLAN file was changed.
```

The candidate's next action—an independent linear-`B` calculation and either
an explicit `(0,2)` replay or an admitted, separately frozen repair—is the
correct reopening condition. The unrelated untracked R29 files were
preserved.
