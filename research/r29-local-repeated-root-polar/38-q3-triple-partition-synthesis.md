# R29 bounded synthesis — literal q=3 triple-root partitions

19 September 2026. **AUTHOR-PROOF / OPEN.** JC2 remains **OPEN**. This note
does not change `PLAN.md`, `docs/proof-graph.yaml`, or dashboard status. It
only synthesizes the four selected R29 nodes and their named notes/checkers.

## Frozen input and replay

The frozen repository base is

```text
265d143dbb1de3a1583563eebcdb9d88797cc644
```

The worktree was clean before this note was added. The input set is the local
bundle (notes 05--09 and 14--17), the partition notes/reviews for
`[3,3]`, `[3,2,1]`, and `[3,1,1,1]`, and the companion checkers named by those
notes. Their ordered SHA-256 manifest has digest

```text
a96e1a93abe0d7d1cbb56f375f54a0d1b03a3801725ac23805aed805ff61a950
```

The manifest is the 36 paths listed by the following replay groups (the
individual files are deliberately named so that the digest is reproducible):
Run `sha256sum` on those paths in the displayed order and pipe the output to
`sha256sum` to reproduce the digest.

```text
# local triple-root bundle
research/r29-local-repeated-root-polar/05-triple-root-newton-reduction.md
research/r29-local-repeated-root-polar/06-triple-root-perfect-cube-bound.md
research/r29-local-repeated-root-polar/07-triple-root-simple-tangent-special-strata.md
research/r29-local-repeated-root-polar/08-triple-root-generic-contact-compression.md
research/r29-local-repeated-root-polar/09-triple-root-A2-curve-exclusion.md
research/r29-local-repeated-root-polar/14-triple-root-A2-y2plus1-audit.md
research/r29-local-repeated-root-polar/15-triple-root-z-infinity-chart.md
research/r29-local-repeated-root-polar/16-triple-root-generic-k7-exclusion.md
research/r29-local-repeated-root-polar/17-triple-root-chain-luna-review.md
research/r29-local-repeated-root-polar/check_triple_root_newton_reduction.py
research/r29-local-repeated-root-polar/check_triple_root_perfect_cube_bound.py
research/r29-local-repeated-root-polar/check_triple_root_simple_tangent_special.py
research/r29-local-repeated-root-polar/check_triple_root_generic_contact_compression.py
research/r29-local-repeated-root-polar/check_triple_root_A2_curve_exclusion.py
research/r29-local-repeated-root-polar/check_triple_root_A2_y2plus1.py
research/r29-local-repeated-root-polar/check_triple_root_z_infinity_chart.py
research/r29-local-repeated-root-polar/check_triple_root_generic_k7.py

# partition notes/checkers
research/r29-local-repeated-root-polar/16-triple-root-3-1-1-1-accounting.md
research/r29-local-repeated-root-polar/18-triple-root-3-1-1-1-luna-review.md
research/r29-local-repeated-root-polar/check_triple_root_3_1_1_1_accounting.py
research/r29-local-repeated-root-polar/20-triple-three-three-Bzero-coupling.md
research/r29-local-repeated-root-polar/21-triple-three-three-nonzero-B-accounting.md
research/r29-local-repeated-root-polar/21-triple-three-three-Bzero-luna-review.md
research/r29-local-repeated-root-polar/22-triple-three-three-nonzero-B-luna-review.md
research/r29-local-repeated-root-polar/check_triple_root_3_3_Bzero_coupling.py
research/r29-local-repeated-root-polar/check_triple_root_3_3_nonzero_B_accounting.py
research/r29-local-repeated-root-polar/19-triple-two-one-double-root-partial.md
research/r29-local-repeated-root-polar/20-triple-two-one-double-partial-luna-review.md
research/r29-local-repeated-root-polar/21-triple-two-one-double-exceptional-staircase.md
research/r29-local-repeated-root-polar/22-triple-two-one-double-exceptional-luna-review.md
research/r29-local-repeated-root-polar/36-triple-two-one-genus-delta-candidate.md
research/r29-local-repeated-root-polar/37-triple-two-one-genus-delta-luna-review.md
research/r29-local-repeated-root-polar/check_triple_root_3_2_1_double_root_partial.py
research/r29-local-repeated-root-polar/check_triple_root_3_2_1_double_partial.py
research/r29-local-repeated-root-polar/check_triple_root_3_2_1_double_exceptional.py
research/r29-local-repeated-root-polar/check_triple_root_3_2_1_genus_delta_candidate.py
```

The exact replay commands used at the frozen base were:

```text
python3 research/r29-local-repeated-root-polar/check_triple_root_newton_reduction.py
python3 research/r29-local-repeated-root-polar/check_triple_root_perfect_cube_bound.py
python3 research/r29-local-repeated-root-polar/check_triple_root_simple_tangent_special.py
python3 research/r29-local-repeated-root-polar/check_triple_root_generic_contact_compression.py
python3 research/r29-local-repeated-root-polar/check_triple_root_A2_curve_exclusion.py
python3 research/r29-local-repeated-root-polar/check_triple_root_A2_y2plus1.py
python3 research/r29-local-repeated-root-polar/check_triple_root_z_infinity_chart.py
python3 research/r29-local-repeated-root-polar/check_triple_root_generic_k7.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_1_1_1_accounting.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_3_Bzero_coupling.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_3_nonzero_B_accounting.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_2_1_double_root_partial.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_2_1_double_partial.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_2_1_double_exceptional.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_2_1_genus_delta_candidate.py
```

All fifteen commands exited zero. The local bundle reported the repaired
projective tangent and the characteristic-zero `k7` saturation. The partition
checkers reported the exact `[3,1,1,1]` maximum `14`, the `[3,3]` maximum
`22`, and the `[3,2,1]` local allocation bounds used below; the remaining
`[3,2,1]` simple-zero allocations are excluded by the reviewed genus/delta
certificate rather than by a numerical checker maximum.

## Local control actually available

The independently reviewed local bundle (review 17, **PASS after the
recorded repairs**) covers every triple-root tangent stratum used here:

```text
low-contact B0/B1/C0 strata                         I <= 4;
finite simple shared tangent, legal A2 != 0         I <= 13;
finite simple shared tangent, A2 = 0                I <= 12;
a = -1 or X = 0 special simple-tangent strata       I <= 12;
repeated shared tangent / perfect cube               I <= 14;
C1 = D0 = 0 projective tangent at z = infinity      I = 8.
```

The `A2=0` calculation keeps the omitted `Y^2+1` factor separate and
legally saturates it; the `k7` calculation uses the original contact
numerators and a characteristic-zero legal inverse. Thus the local worst
case is the reviewed `I <= 14`, not an unresolved finite candidate set.
The review is independent evidence at this scope; the graph node and each
checker remain `EXACT-COMPUTATION-SCOPED`, not promoted theorem status.

## Partition exhaustion at the fixed literal scope

Here “fixed scope” means the literal, position-honest packet-13 source in the
normalized `q=3`, `ell=0`, `r=2` cell, at the opposite face, with the R27
fixed missing budget of 24 units and the stated submersion/no-common-component
hypothesis. No source translation is used.

### `[3,1,1,1]`

For `A0=(u-a)^3(u-p)(u-q)(u-r)` with pairwise distinct roots,
`F(0,p)=A0'(p)`, and likewise at `q,r`, is a unit. Therefore

```text
I_p = I_q = I_r = 0,
I_a <= 14,
I_a+I_p+I_q+I_r <= 14 < 24.
```

The note-16 checker supplies the exact simple-root bridge; review 18 is an
independent **PASS** at this fixed scope. This partition has no remaining
root-allocation stratum or shared-band coupling.

### `[3,3]`

For nonzero quadratic band `B`, the six and only six vanishing-order pairs at
the two distinct triple roots are

```text
(0,0),(1,0),(0,1),(1,1),(2,0),(0,2),
```

with exact totals

```text
4, 5, 5, 6, 16, 16 < 24.
```

The note-21 ledger and checker are independently reviewed by review 22
(**PASS**). The separate `B=0` stratum is not inferred from that ledger:
note 20's exact shared-jet/k2 saturation, independently reviewed by review 21
(**PASS**), forces one root to have `I <= 8` and the other `I <= 14`, hence

```text
I_a+I_c <= 22 < 24.
```

Thus `B != 0` and `B=0` exhaust the global quadratic-band split, and the
partition is closed at this exact scope.

### `[3,2,1]`

Write `a,c,d` for the triple, double, and simple roots. The position-honest
unit at the simple root is exact:

```text
F(0,d)=A0'(d)=(h+q)^3 q^2 != 0,
I_d=0.
```

The degree-two band and the named controls exhaust its allocations:

```text
allocation(s)                    control                         bound/status
B=0                               note 19/checker                  <= 17
(ord_a B,ord_c B)=(0,0)           note 19/checker                  <= 3
(1,0)                             note 19/checker                  <= 4
(2,0)                             note 19/checker                  <= 15
(0,2), C1=0                      note 19/checker                  <= 8
(0,2), C1=2 h^3 q                 note 21/checker                  <= 12
(0,1), (1,1)                      note 36/checker + review 37       impossible
```

For `(0,1)` and `(1,1)`, the reviewed genus/delta bridge compactifies the
critical-value fiber to reduced bidegree `(4,6)`, bounds the finite delta away
from the corner by 10, and contradicts the delta required by the 24-unit
budget. Review 37 is an independent **PASS** of that bridge at the candidate's
stated scope; its checker is supporting algebra, not a substitute for the
normalization argument. For `(0,2)`, the two factors of the exact `g5`
equation are `C1=0` and `C1=2h^3q`, so there is no unlisted exceptional
double-zero subbranch. Reviews 20 and 22 independently pass the partial and
exceptional controls. Hence the literal normalized `[3,2,1]` partition is
closed, with every allocation either below 24 or excluded.

## Synthesis verdict and boundary

**Yes:** the existing exact controls, together with their independent
scope-limited Luna reviews, exhaust the literal normalized
`q=3, ell=0, r=2` opposite-face partitions `[3,3]`, `[3,2,1]`, and
`[3,1,1,1]`. Every surviving numerical bound is strictly below 24, and the
two non-numerical exclusions (`[3,2,1]` simple-zero genus/delta and the
`[3,3]` `B=0` coupling) have an explicit reviewed bridge.

This is not a general JC2 closure. The following bridges/strata remain
outside this synthesis:

* the imported R27 budget and its submersion/no-common-component premise are
  dependencies, not reproved here;
* other normalized/source cells and the transport from this literal cell to
  them, as well as `r>2` and `ell=1`;
* other root passports/multiplicity partitions (including the multiplicity-two
  sectors), and the immersed `g=1` endpoint;
* any post-`q=3` general theorem and unrestricted JC2/counterexample search.

No missing stratum remains inside the three named passports at the fixed
normalized cell, but these exterior bridges prevent promoting this bounded
synthesis to `PROVED` or to unrestricted JC2.
