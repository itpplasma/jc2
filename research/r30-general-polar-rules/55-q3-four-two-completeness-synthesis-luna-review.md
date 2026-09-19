# R30 candidate 54 — independent Luna Max review

19 September 2026. **PASS WITH SCOPE.** JC2 remains **OPEN**. This review
does not promote `PLAN.md` or `docs/proof-graph.yaml`.

## Frozen inputs, manifest and replay

The candidate is the untracked
`54-q3-four-two-completeness-synthesis.md`, with SHA-256

```text
dfa8657df1dfc2d49dc7c9d9b9735124ad93e2a8d1de2b92e687e7ad7e649636
```

The declared base is
`79b835006a41c0613f0ae6d34963074d51b62ae2`; current `main` is that same
commit. The tracked named-input patch is empty and recomputes to

```text
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The candidate's 24-path ordered manifest recomputes exactly to
`512805bafb2343cfd8d839d5ae5ecd5859c799ff374c6ecf43a763c2e56e28c3`:

```text
research/r29-local-repeated-root-polar/03-four-two-exclusion.md
research/r29-local-repeated-root-polar/04-uniform-fourfold-exclusion.md
research/r29-local-repeated-root-polar/05-uniform-fourfold-independent-review.md
research/r29-local-repeated-root-polar/06-uniform-fourfold-luna-max-review.md
research/r29-local-repeated-root-polar/06-triple-root-perfect-cube-bound.md
research/r29-local-repeated-root-polar/10-four-two-other-double-root.md
research/r29-local-repeated-root-polar/11-four-two-other-double-root-luna-review.md
research/r29-local-repeated-root-polar/check_four_two_exclusion.py
research/r29-local-repeated-root-polar/check_uniform_fourfold_audit.py
research/r29-local-repeated-root-polar/check_uniform_fourfold_exclusion.py
research/r29-local-repeated-root-polar/check_triple_root_perfect_cube_bound.py
research/r29-local-repeated-root-polar/check_four_two_other_double_root.py
research/r29-local-repeated-root-polar/local_polar.py
research/r30-general-polar-rules/50-q3-fourfold-allocation-synthesis.md
research/r30-general-polar-rules/51-q3-fourfold-allocation-synthesis-luna-review.md
research/r30-general-polar-rules/check_four_two_allocation_ledger.py
research/r30-general-polar-rules/check_four_two_open_allocation_compression.py
research/r30-general-polar-rules/check_four_two_c0_hensel_p7.py
research/r30-general-polar-rules/check_four_two_simple_at_double.py
research/r30-general-polar-rules/check_four_two_simple_at_double_r10.py
research/r30-general-polar-rules/check_four_two_split_simple_closure.py
research/r30-general-polar-rules/52-q3-four-two-linear-b-degree-drop.md
research/r30-general-polar-rules/53-q3-four-two-linear-b-degree-drop-luna-review.md
research/r30-general-polar-rules/check_four_two_linear_b_degree_drop.py
```

The 21 tracked paths are byte-identical to the frozen base. The manifest
excludes both this candidate and the independent uppercase projective
candidate `52-q3-four-two-linear-B-projective-degree-drop.md`; no equation or
conclusion from the uppercase candidate is used. The lowercase linear packet
hashes in the freeze are confirmed as

```text
note   4ce6dfe9bcd6a032a2814a055cdc963550c122630c61686b67c95e95874d8ffa
review 99c3b04383ff7d9e2009c794f7cf4bc614d533252a6852ad2cacde04288c3bfe
check  b5c45c42330aabdd090dc1eaca0330bb366ff2fbc1b2d88abb380bf26b675d15
```

The 11 listed commands were rerun from this frozen worktree; all exited zero:

```text
check_four_two_exclusion.py                 PASS R29 [4,2] exclusion
check_uniform_fourfold_audit.py             PASS; exact local intersections 7 and 9
check_uniform_fourfold_exclusion.py         PASS; d=0/d!=0 exceptional controls
check_triple_root_perfect_cube_bound.py     PASS; triple-root provenance only
check_four_two_other_double_root.py         PASS; Ic<=9, coupled total <=12
check_four_two_allocation_ledger.py         PASS; B=0 bound and split-simple system
check_four_two_open_allocation_compression.py PASS; branch-complete C0=0 compression
check_four_two_c0_hensel_p7.py              PASS; P7/F27 fingerprints, Q [-1]
check_four_two_simple_at_double_r10.py      PASS; R10 fingerprint, Q [-1]
check_four_two_split_simple_closure.py      PASS; R9 fingerprint, gcd=T^32
check_four_two_linear_b_degree_drop.py      PASS; direct g5..g9 system, Q [-1]
```

The characteristic-zero `[-1]` outputs are from expanded legal inverse
equations. The finite-field saturation in the R10 checker and the triple-root
provenance checker are not used as `[4,2]` characteristic-zero exclusions.

## Allocation audit

For distinct roots `a,c`, a nonzero degree-at-most-two polynomial has exactly
the order pairs

```text
(ord_a B_0, ord_c B_0)
  in {(0,0),(1,0),(0,1),(1,1),(2,0),(0,2)}.
```

`B_0=0` is separate. This is exhaustive: a simple zero at `c` has either a
finite second zero, a collision with `a`, a collision with `c`, or the
projective second zero at infinity; these are respectively finite `(0,1)`,
`(1,1)`, `(0,2)`, and `b_2=0` linear `B`.

The fixed-cell conclusions are:

```text
B_0=0:       I_a<=9, I_c<=3, total <=12;
(0,0):       I_a=3,  I_c=1,  total 4;
(1,0):       I_a=4,  I_c=1,  total 5;
(2,0):       I_a=6, 14, 7, 9, or <=14 by the reviewed C0 branches,
              with I_c=1, hence total <=15;
(1,1):       I_a=4, required I_c=20 excluded by the reviewed exact system;
(0,1) finite:I_a=3, required I_c>=21 excluded by the reviewed R10 system;
(0,2):       I_a=3, reviewed R29 continuation gives I_c<=9;
(0,1) b2=0: I_a=3, reviewed R30 linear chart gives I_c<=9.
```

The low rows use the reviewed first-band rule and the nonzero value at the
other repeated root. The `B_0=0` coupling uses the position-honest fourfold
bound and the smooth double-root leakage bound, not independent local maxima.

### `(0,2)` admission

The admitted R29 note 10/11 repair is genuinely within its stated scope:
`B_0=b(u-c)^2`, `b!=0`, separated `[4,2]` roots, and `lambda!=0`. Its
position-honest graph continuation gives `I_c<=9`; at the fourfold root
`B_0(a)=b(c-a)^2!=0`, so `I_a=3` and the coupled total is at most `12<24`.
The replayed checker and independent review support this row. No B=0,
finite `(0,1)`, split-simple, or linear-degree-drop conclusion is imported
from that repair.

### Linear degree drop

The reviewed lowercase note 52/53 directly reconstructs the global packet
family with `B_0=p(u-c)`, `p!=0`, and `b_2=0`; its second projective zero is
infinity. The direct, unsaturated `g5=...=g9=0` system with legal divisor
`p(C1+p^2+2)!=0` returns characteristic-zero `[-1]`, so `I_c<=9` and the
total is at most `12`. Its separate `H=0` and `H!=0` replay is a check of the
pivot, while the direct system covers both and all `C2` rank strata.

## Retraction and branch-scope audit

The old implication

```text
C0 != b^2/(4e)  =>  I=6
```

is not used as a blanket closure. The R29 audit replay records legal `C0=0`
witnesses with `I=7` and `I=9`; the candidate uses the repaired branch-
complete R30 C0=0 compression and P7 filter. In the `(2,0)` table, `I=6` is
claimed only for the finite **nonzero-`C0`** branch, while `C0=0` is split
explicitly. The triple-root perfect-cube output is labelled provenance and
does not enter any `[4,2]` bound.

The finite `(0,1)` R10 chart retains `q*u*(u+1)*H*L!=0`; its `u=0` boundary
is not used to close the linear chart. The lowercase note 52/53 supplies that
boundary independently. The uppercase projective candidate is absent from the
manifest, commands, and table derivations.

## Verdict and first unsupported implication

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: conditional exhaustive degree-<=2 B0 allocation coverage
  for the literal normalized q=3, ell=0, r=2 packet-13 `[4,2]` cell, under
  separated roots, lambda!=0, the inherited 24-unit budget, and the reviewed
  local source-coordinate coefficient image.
FIRST UNSUPPORTED IMPLICATION: transport from this fixed normalized cell to
  arbitrary source-to-chart/passport data. Locally, collisions, leakage-zero
  boundaries, other passports/partitions, and unrestricted JC2 remain open.
SCOPED REPAIR: none. The candidate's manifest and all 11 replays verify; no
  substantive repair or fresh repair review is required.
```

No `PLAN.md` or `docs/proof-graph.yaml` file was changed by this review.
