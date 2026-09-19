# Cross-model independent review — R30_Q3_TWO_TWO_TWO_COMPLETENESS_SYNTHESIS

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r30-general-polar-rules/46-q3-two-two-two-completeness-synthesis.md
  sha256: 77760b3a45443f318e7cb87d42f6a44bf69f290be610994dddcebc0dbcb07900
```

Matches the Luna review's recorded digest exactly. This node has no
checker of its own (pure synthesis of notes 13-21, "performs no new
elimination").

## Replay

All seven checkers named by the synthesis's "Replayed controls" section
were independently replayed by me in this batch (six as dedicated node
reviews; the note-13 confluent-Hermite dependency as a sanity check here):

```text
check_three_root_confluent_hermite.py                 PASS (sanity-replayed here)
check_q3_two-two-two_next_contacts.py                  PASS (see next-contact review)
check_q3_two-two-two_g5.py                             PASS (see g5-strata review)
check_q3_two-two-two_one_zero_genus_delta.py           PASS (see one-zero review)
check_q3_two-two-two_two_zero_genus_g6.py              PASS (see two-zero-g6 review)
check_q3_two-two-two_two_zero_g56_generic.py           BLOCKED (env, sage CLI) / functionally
                                                        PASS via extracted-worker replay
                                                        (see generic-g56 review)
check_q3_two-two-two_two_zero_midpoint.py              PASS (see midpoint review)
```

The generic-g56 environment issue is a sage-version CLI incompatibility in
this sandbox, not a mathematical defect; see that node's review for detail.
All seven are consistent with the synthesis's claimed replay table.

## Independent derivation: case-split completeness audit

The synthesis's only new content is the case split itself, so I formally
audited its combinatorial completeness with
`review_20260919_sonnet_completeness_synthesis.py` (4 claims, all PASS):

1. **Vandermonde exclusion**: the value-Vandermonde determinant
   `(c-a)(d-a)(d-c)` is the exact obstruction to a nonzero quadratic (or
   lower-degree) band vanishing at all 3 distinct marked roots — confirmed
   symbolically.
2. **Mutual exclusivity of double vs. two-simple**: `b(u-rho)^2` evaluated
   at any second distinct point `sigma` is `b(sigma-rho)^2 != 0` — a
   double zero at one marked root uses up the quadratic's entire root
   budget, so it cannot coexist with a zero at a second marked root.
3. **Exhaustiveness**: 335 random nonzero-band/distinct-triple instances
   were classified by brute force; every instance fell into exactly one of
   `{none, one_simple, one_double, two_simple}` with no double-counting and
   no 3-root hit (which would have contradicted Claim 1).
4. **Uniqueness of the extra rank-drop locus**: factoring the two-simple
   pivot-determinant numerator `-b*h^2*(h-2k)` gives exactly `{b, h^2,
   h-2k}` — `h-2k` is the *only* factor beyond the already-excluded
   legality factors `b,h`, confirming the generic/midpoint split covers
   the entire two-simple-zero stratum with no third, undocumented
   position-degenerate chart.

I also checked, by re-reading each cited node's boundary statement against
the synthesis's summary of it (one-zero genus/delta: away-corner capacity
10 vs. delta>=11; two-zero bridge: `I_a+I_(a+h)=23`, both `>=6`; generic:
`(6,17)` excluded by the genus/intercomponent argument; midpoint: both
`g6` nonzero, `12 != 23`) — every summary is a faithful, non-inflated
restatement of what I independently verified in the corresponding node
review. No node's scope was silently widened in the assembly step.

## Verdict: PASS

Full agreement with the Luna review, including its verdict fields (`FIRST
BAD BRIDGE: none`, `REPLACEMENT ARGUMENT: none`) and its non-claims list.
I found no gap in the case split and no misrepresentation of any cited
node's boundary. This is a genuine, honestly-scoped assembly: it "performs
no new elimination," and none of the individual reviews in this batch
found anything that would change that assessment.

Exact scope confirmed unchanged: conditional on packet-13 reconstruction,
lambda!=0, distinct roots, submersion/reduced fibers, and the fixed
24-unit budget (itself an inherited CONDITIONAL result —
`research/r24-common-prefix/13-q3-smallest-source-polar-budget.md`,
already independently cross-reviewed in
`research/r24-common-prefix/audit-20260919-sonnet-polar-budget.md`). Root
collisions, the source/normalization bridge, `lambda=0`/`b=0`, other `A0`
partitions, `r>2`, the `ell=1` passport, the immersed `g=1` endpoint, and
unrestricted JC2 remain explicitly open, exactly as stated.

## Lean scope comparison

No Lean module traces to this node in
`docs/r27-r30-formalization-provenance.yaml` (as expected: it is a pure
synthesis of already-formalized/reviewed pieces, and the individual
consumer modules are compared in each component node's own review above).
