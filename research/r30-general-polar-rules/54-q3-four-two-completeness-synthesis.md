# R30 candidate — bounded q=3 `[4,2]` degree-`<=2` allocation completeness

19 September 2026. **CANDIDATE SYNTHESIS — NO STATUS PROMOTION.** JC2 remains
**OPEN**. This note records a fixed-cell reconciliation only; it does not
modify `PLAN.md` or `docs/proof-graph.yaml`.

## Claim, source and first unsupported implication

**CLAIM.** In the literal normalized packet-13 cell

```text
q=3, ell=0, r=2,   A0=(u-a)^4(u-c)^2,   h=c-a != 0,
lambda != 0,       opposite-face strict-transform budget = 24,
```

the degree-at-most-two first band `B0` has an exhaustive zero-allocation
split. The reviewed local calculations below put every allocation below the
24-unit budget, or exclude the necessary high-contact system, including the
previously missing `(0,2)` and projective linear-`B` boundary of `(0,1)`.

**SOURCE.** Only the named R29 notes/checkers/reviews (03, 04, 06, 10, 11),
the reviewed finite-allocation synthesis R30 notes 50/51, and the reviewed
R30 note 52/53 linear-`B` degree-drop packet are used. The R29 note 06
perfect-cube calculation concerns a triple root, not `[4,2]`; it is replayed
for provenance and contributes no `[4,2]` closure.

**FIRST UNSUPPORTED IMPLICATION.** Transporting this literal, normalized
fixed-cell calculation to arbitrary source-to-chart/passport data. In
particular, this note does not establish the q=3 packet reduction, the
source normalization, or unrestricted JC2.

## Frozen base, manifest and toolchain

The frozen main commit is

```text
79b835006a41c0613f0ae6d34963074d51b62ae2
```

The tracked named-input patch relative to that commit is the empty-patch
SHA-256

```text
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The lowercase note 52/53/checker are untracked worktree inputs; their bytes
are frozen by the per-input hashes and manifest digest below.

The replay inputs are the ordered paths listed below. The manifest is the
newline-delimited `sha256sum` output for exactly this list, in this order;
its SHA-256 is

```text
512805bafb2343cfd8d839d5ae5ecd5859c799ff374c6ecf43a763c2e56e28c3
```

The manifest deliberately excludes this candidate note and excludes the
independent uppercase `52-q3-four-two-linear-B-projective-degree-drop.md`
candidate. The latter is mentioned only as a supporting-convergence signal
below; no equation or conclusion from it is used here.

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

Replay environment:

```text
Python 3.14.6, SymPy 1.14.0, msolve 0.10.1.
```

The lowercase linear-`B` candidate/checker/review hashes in this freeze are
respectively

```text
note   4ce6dfe9bcd6a032a2814a055cdc963550c122630c61686b67c95e95874d8ffa
review 99c3b04383ff7d9e2009c794f7cf4bc614d533252a6852ad2cacde04288c3bfe
check  b5c45c42330aabdd090dc1eaca0330bb366ff2fbc1b2d88abb380bf26b675d15
```

## Independent replay receipts

The exact commands below were run from the frozen worktree. All exited zero.
The `[-1]` lines are the checkers' characteristic-zero algebraic-closure
no-solution markers, always obtained after expanding the legal inverse
equation; finite-field output was not used as characteristic-zero evidence.

```text
python3 research/r29-local-repeated-root-polar/check_four_two_exclusion.py
  PASS R29 [4,2] exclusion
  high-contact ideal forces B=0; legal [4,2] branch has B!=0

python3 research/r29-local-repeated-root-polar/check_uniform_fourfold_audit.py
  PASS omitted C0=0 fourfold chart: exact local intersections 7 and 9

python3 research/r29-local-repeated-root-polar/check_uniform_fourfold_exclusion.py
  PASS uniform multiplicity-four exclusion
  d=0 has nonzero fifth contact; d!=0 cannot have F5=F6=F7=F8=0 with b*e!=0

python3 research/r29-local-repeated-root-polar/check_triple_root_perfect_cube_bound.py
  PASS triple-root perfect-cube bound
  simple common root <=14; T=0 gives 13; double common root gives 14

python3 research/r29-local-repeated-root-polar/check_four_two_other_double_root.py
  PASS [4,2] other-double-root distribution: local contribution <=9
  fourfold root has B(a)=b*h^2!=0 and contributes 3; coupled total <=12<24

python3 research/r30-general-polar-rules/check_four_two_allocation_ledger.py
  PASS R30 [4,2] allocation ledger
  B=0: separate double-root contribution <=3

python3 research/r30-general-polar-rules/check_four_two_open_allocation_compression.py
  PASS R30 open [4,2] allocation compression
  (2,0) C0=0: branch-complete I_a=7+nu, rho=0 gives I_a=9

python3 research/r30-general-polar-rules/check_four_two_c0_hensel_p7.py
  PASS R30 [4,2] (2,0), C0=0 next Hensel coefficient
  P7=(21,200), F27=(40,793), Q characteristic-zero legal system: [-1]

python3 research/r30-general-polar-rules/check_four_two_simple_at_double_r10.py
  PASS R30 [4,2] (0,1) next Hensel coefficient
  R10=(21,1366), Q characteristic-zero legal system: [-1]

python3 research/r30-general-polar-rules/check_four_two_split_simple_closure.py
  PASS R30 [4,2] split-simple closure
  R9=(14,155), exact Q[T] gcd(U,V,W)=T^32

python3 research/r30-general-polar-rules/check_four_two_linear_b_degree_drop.py
  PASS R30 [4,2] (0,1) linear-B degree-drop chart
  direct branch-complete system g5=...=g9=0: [-1]
```

The R29 note-04 discovery/Luna review correctly rejected the old shortcut
`C0 != b^2/(4e) => I=6`: the legal `C0=0` chart has an omitted branch and
exact local witnesses `I=7,9`. The synthesis therefore uses the repaired
R30 branch-complete `C0=0` chart and P7 replay, not that retracted shortcut.

## Exhaustive degree-`<=2` split

For `B0` nonzero, the two root orders are exactly

```text
(ord_a B0, ord_c B0) in {(0,0),(1,0),(0,1),(1,1),(2,0),(0,2)}.
```

The zero polynomial `B0=0` is a separate stratum. The following table records
the fixed-cell conclusion. `I_a` and `I_c` are the extra strict-transform
polar contributions at the fourfold and double roots.

| stratum | fixed-cell evidence and bound | conclusion |
|---|---|---|
| `B0=0` | R29 gives `I_a<=9`; the R30 ledger's smooth double-root graph gives `I_c<=3` from leakage `D0!=0`. | `I_a+I_c<=12<24`; closed. |
| `(0,0)` | First-band rule gives `I_a=3`; `B0(c)!=0` gives `I_c=1`. | Total `4`; closed. |
| `(1,0)` | First-band rule gives `I_a=4`; `B0(c)!=0` gives `I_c=1`. | Total `5`; closed. |
| `(2,0)` | At the fourfold root, the finite nonzero-`C0` branch gives `I_a=6`, the reviewed exceptional branch `C0=b^2/(4e)` gives `I_a<=14`, and the repaired `C0=0` charts give `I_a=7`, `I_a=9`, or `I_a<=14` (`rho=0`, `rho!=0`). Since `B0(c)!=0`, `I_c=1`. | Maximum displayed total `15<24`; closed in the literal finite quadratic cell. |
| `(1,1)` | Split-simple exact projection certificate excludes the required `I_c=20`: the exceptional `H=0` branch is empty, and the generic necessary system has exact `gcd_Q[T](U,V,W)=T^32`, contradicting legal `T!=0`. | Closed. |
| `(0,1)`, finite quadratic | `B0=b t(t-j)`, `b!=0`, finite `j`, `j!=0,-1`; the reviewed R10 system is empty on `q u(u+1)H L!=0`. Here `I_a=3`, so the required `I_c>=21` cannot occur. | Closed only for this finite chart. |
| `(0,2)` | Reviewed R29 note 10/11 has `B0=b(u-c)^2`, `I_a=3`, and the complete double-root continuation gives `I_c<=9`. | Total `<=12<24`; closed. |
| `(0,1)`, degree drop `b2=0` | Reviewed R30 note 52/53 directly uses `B0=p t`, `p!=0`, so the second projective zero is infinity. `I_a=3`; the smooth double-root graph has `g5=...=g9=0` empty after `z p(C1+p^2+2)-1=0`, hence `I_c<=9`. | Total `<=12<24`; closed at the projective boundary. |

The `(0,1)` row is exhaustive because its other zero is either finite and
distinct (`j` finite, `j!=0,-1`), collides with `c` (`(0,2)`), collides with
`a` (`(1,1)`), or is the projective point at infinity (`b2=0`). The collision
`h=0` is not an allocation boundary: it leaves the `[4,2]` cell and is
outside this synthesis.

## What is and is not closed

**Closed conditionally in this fixed cell.** Subject to the inherited
packet-13 24-unit budget, leakage/nonvanishing divisors, separated roots,
smooth local polar branches, and literal source-coordinate coefficient image,
the named evidence now covers every degree-`<=2` `B0` allocation for `[4,2]`.
No row has a legal critical-point-free parameter set at the required budget.

**Not closed here.** The following remain outside the claim:

- the source-to-chart/passport bridge and the derivation of this normalized
  `q=3, ell=0, r=2` packet from an arbitrary Keller pair;
- root-collision/separation boundaries (`h=0`), leakage-zero boundaries, and
  any rank/component not satisfying the displayed legal divisors;
- other passports (`r>2`, `ell=1`, the immersed `g=1` endpoint) and other
  opposite-face partitions, including the lower multiplicity-two sectors;
- any global Keller conclusion, polynomial inverse construction, or the
  unrestricted JC2 mission.

The R29 note 06 perfect-cube result remains a triple-root local bound with its
own open simple-shared-tangent locus; it is not silently promoted to a
multiplicity-four or `[4,2]` statement. The uppercase independent projective
candidate present in the worktree is only supporting convergence: it reaches
the same `I_c<=9` boundary conclusion in a separately reconstructed chart,
but is excluded from this note's inputs and is not needed for the table.

**RESULT.** Candidate fixed-cell completeness only; no promotion, no graph or
PLAN update, and no unrestricted theorem claim.
