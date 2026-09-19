Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# R29_Q3_TRIPLE_THREE_PARTITION — Sonnet cross-model review

19 September 2026. **INDEPENDENT-PASS, agrees with the Luna Max reviews
(notes 21-Bzero and 22-nonzero-B).** JC2 remains **OPEN**. No dashboard
`status`/`review` field is changed by this note.

## Frozen inputs

Reviewed base: `1da1560e28ceb968a32b8cc5ca9780526d299cb4`. SHA-256, matching
the reviewed set:

```text
20-triple-three-three-Bzero-coupling.md        29dab9eb43c0cdcbd268182ad53b094d84f6cdd7df6b581e295b2ac328430c06
21-triple-three-three-nonzero-B-accounting.md  f2667c0e5ebaba69f1bcc84de25a95ee744af4f52028cf97003cf31b6c5ba754
21-triple-three-three-Bzero-luna-review.md     95c593f6440fa62a1e12bab99896c18290ce5ea59f33b4ff179f61f809f1969b
22-triple-three-three-nonzero-B-luna-review.md 2d66926d8413ba05867c8dd9104292ebea2406175e1607d6ea42380c34e62d20
check_triple_root_3_3_Bzero_coupling.py        e7bf24428f967fc967b139cc295b253437799aa02a83e300d823fb6d06aac610
check_triple_root_3_3_nonzero_B_accounting.py  306ae7f24e52faf1e2fa9542acad3e606c401787575ddbe13e047c901e9dfdb6
```

Note: `docs/proof-graph.yaml`'s `review:` field for this node points only
to note 22 (nonzero-B); note 21-Bzero's separate Luna review of the coupled
`B=0` stratum is also read and replayed here since both strata are needed
for the node's full `result:` claim.

## Replay

```text
check_triple_root_3_3_nonzero_B_accounting.py   PASS (0.3s)
check_triple_root_3_3_Bzero_coupling.py         PASS (1.1s)
```

Both outputs match notes 21/22 exactly: nonzero-B allocation totals
`4,5,5,6,16,16`; B=0 coupled bound `8+14=22<24` via the `h^5 w^2` Groebner
consequence and unit-ideal saturation by `h*w`.

## Independent derivation (different engine)

Companion script: `review_20260919_sonnet_triple-three-partition.py`
(sympy for the shared mechanical construction, Singular for every verifying
step). Run: `python3
research/r29-local-repeated-root-polar/review_20260919_sonnet_triple-three-partition.py`
(0.8s).

**1. B=0 coupling, cross-engine Groebner basis.** Reconstructed the exact
`(Erho, E, Ka_red, Kc_red)` system in `(rho,w,a,h)` that note 20's checker
builds (`rho^3+1`; a degree-6 `E`; degree-10/11 reduced `k2` numerators),
then computed its Groebner basis and saturation with **Singular**, not
sympy's `groebner` (used twice, for the basis and again for the saturation,
in the checker itself). Result: `h^5*w^2` and `h^4*(rho+1)` both reduce to
`0` modulo the basis (confirming they are ideal consequences), and after
adjoining `zz*h*w-1` the saturated ideal has `SI[1]==1` and `reduce(1,SI)=0`
— i.e. it is exactly the unit ideal over `Q`. This independently confirms,
via a different Groebner engine, that no legal (`h!=0,w!=0`) point has both
triple-root contributions exceeding 8.

**2. Model-independent Newton-polygon check of the imported `ord(B)`
rule.** Note 21 imports "`ord_root(B)=0 => I=2`, `ord_root(B)=1 => I=3`"
from the reviewed local bundle. This was checked with a construction that
does **not** reuse the packet-13 `C,D,E` formulas at all: for six random
GENERIC local families (random low-degree `A` with an exact triple zero at
`v=0`, random `B` with the prescribed order of vanishing, and independent
random `C,D,E`), direct Singular `vdim` at the origin gives exactly `2` (3
trials, `ord(B)=0`) and exactly `3` (3 trials, `ord(B)=1`) in every case.
Since this holds for arbitrary `C,D,E`, it confirms the rule is a robust
low-order Newton-polygon fact (`F` has order exactly 2 in `v` independent
of `S`, `G` has order exactly `1+ord(B)` in `S` at `v=0`), not an artifact
fragile to the specific packet-13 coefficient choices — a strictly more
independent check than replaying the note's own derivation would give.

**3. Nonzero-B allocation arithmetic**, re-derived directly from the
imported local values `{0:2, 1:3, 2:14}` and the exhaustive degree-two
allocation list `(0,0),(1,0),(0,1),(1,1),(2,0),(0,2)`: totals
`4,5,5,6,16,16`, all below `24`. Matches the checker exactly.

## Hunt for omitted strata

The partition `[3,3]` case analysis is exhaustive by construction: `B` is
either identically zero (note 20) or not (note 21), and if nonzero its
degree-`<=2` vanishing orders at the two distinct triple roots sum to at
most 2 (proved as a genuine divisibility/coprimality fact, both in the
research checker and independently in the Lean consumer — see below), which
enumerates all six cases. No omitted stratum found. The `B=0` stratum's own
case analysis (`C0!=0` gives 4, no finite common tangent gives 6, common
tangent is necessarily simple because `bw+3f=0` reduces to `3f=0` when
`B=0`, forcing `k1=0` identically) was not independently re-derived from
scratch in this review (it reuses the reviewed local-bundle machinery
audited in the companion triple-root-local-bundle review); the Groebner/
saturation *consequence* of that case analysis was independently confirmed
by Singular as described above.

## Verdict

**PASS.** First bad bridge: none.

## Comparison with the Luna Max reviews (notes 21-Bzero, 22)

Full agreement on both strata and on the final `22<24` / `16<24` bounds.
Independent value added: the B=0 Groebner/saturation claim, which is the
most delicate step in this node (a "no legal simultaneous solution" claim,
structurally the same kind of claim as the historical z=infinity omission
if a branch were missed), is now confirmed by a second Groebner engine
(Singular) rather than resting on sympy's `groebner` alone; and the
imported `ord(B)` local-contribution rule is confirmed by a model-
independent construction rather than by replaying the packet-13-specific
derivation. No disagreement found.

## Exact scope

Closes only the fixed normalized packet-13 `q=3, ell=0, r=2` cell,
opposite-face partition `[3,3]`. Depends on
`R29_Q3_TRIPLE_ROOT_LOCAL_BUNDLE` (reviewed separately) and on
`R27_Q3_SMALLEST_POLAR_BUDGET`, whose `24`-unit opposite budget is an
inherited **CONDITIONAL** result on the packet-13 normalization/source-to-
chart bridge
(`research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md`);
not re-audited here, only entered as the `24` constant. Does not close
`[3,2,1]`, other partitions, other source cells, `r>2`, `ell=1`, the
immersed endpoint, or unrestricted JC2.

## Lean scope comparison

`JC2Formal/R29/TripleThreePartition.lean` matches this node's scope
faithfully and, in one place, formalizes strictly more than the note needs:
`rootMultiplicity_sum_le_two` is a genuine Lean theorem (proved from
Mathlib coprimality/divisibility lemmas for `(X-C a)^m*(X-C c)^n | B`) that
the two vanishing orders of a nonzero degree-`<=2` polynomial at distinct
points sum to at most 2 — this is a real proof of the allocation-exhaustion
fact used implicitly by note 21's checker, not merely an imported premise.
`allocation_totals` and `allocation_total_lt_budget` are then proved by
`decide`/`omega` from `localContribution : ℕ -> ℕ` (`0↦2, 1↦3, _↦14`),
reproducing the `4,5,5,6,16,16<24` arithmetic exactly as a kernel-checked
fact, not merely printed. For `B=0`, the module is explicit and honest that
the Groebner/unit-ideal output is **not** asserted as a Lean theorem: the
`BZeroCouplingPremise` structure carries `not_both_gt_eight` as a bare
premise field with a docstring stating it "is the mathematical output of
the position-honest coupled certificate, not a disguised Lean theorem," and
only the resulting *arithmetic* consequence (`<=22<24`) is proved
(`bzero_coupling_total_bound`, `bzero_coupling_budget_bound`). This exactly
matches the CONDITIONAL/EXACT-COMPUTATION-SCOPED boundary drawn in note 20
and confirmed above: no scope inflation, no hidden axiom, no illegal
strengthening of an unproved Groebner claim into an unconditional theorem.
