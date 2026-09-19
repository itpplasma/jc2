# Cross-model independent review — R30_Q3_TWO_TWO_TWO_NEXT_CONTACT

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r30-general-polar-rules/14-q3-two-two-two-next-contact-filter.md
  sha256: 4382e43da0dc57f51b8a51b1e39a9f1ff34cc744f192bd2200d85ca3c0c414d7
research/r30-general-polar-rules/check_q3_two-two-two_next_contacts.py
  sha256: 491c5127e92a30b3da73aa2a57204b8d90c51d879e476ee5f5d7a994133ff5a4
```

Both hashes match the digests recorded in the Luna review
(`15-q3-two-two-two-next-contact-filter-luna-review.md`); no drift since that
review.

## Replay

`timeout 300 python3 research/r30-general-polar-rules/check_q3_two-two-two_next_contacts.py`
→ **PASS**, output identical to the note's recorded transcript.

## Independent derivation

`review_20260919_sonnet_next_contact.py` (this folder) re-derives g1..g4 by a
method independent of the note's recursive `branch[]` construction: for 5
random rational instances of `(w,z,p,q,r,c0,c1,c2,d0,d1)` it solves
`F = Psi_u = 0` for `x(s)` by direct order-by-order series reversion (solve
the linear-in-`t` equation at each order from `sp.series`, not the note's
`-residual/(2*A2)` recursion), substitutes into `G = 4*Psi - s*Psi_s`, and
compares the resulting rational numbers against `g1=3p, g2=2J2, g3=J3, g4=0`.
Result: **PASS, 5/5 trials**, exact rational equality at every order. This
confirms the Hensel/Euler-resonance computation is not an artifact of the
note's particular recursive implementation.

I also checked by hand that the "no root / one simple / two simple / one
double" case list for a nonzero quadratic on 3 distinct roots is exhaustive
(a quadratic has at most 2 roots, counted with multiplicity, so 3 distinct
points give exactly these 4 patterns) and that the value-Vandermonde argument
for "B0 vanishing at all 3 distinct roots ⇒ B0 ≡ 0" is correct (a nonzero
quadratic has at most 2 zeros). No gap found.

## Verdict: PASS

Agreement with the Luna review: full agreement on the g1..g4 formulas, the
`g4 = 0` Euler-resonance claim, the exhaustive B0-zero-pattern case list, and
the `B0 = 0 ⇒ sum I_alpha <= 9` cap. I independently confirm the Luna-noted
checker defect (the pre-repair separation check `separation - separation == 0`
was tautological) is fixed in the frozen version I replayed — the current
checker computes `W'(a), W'(c), W'(d)` explicitly via `sp.diff` and compares
against the closed forms `(a-c)(a-d)`, etc. No further defect found; no
additional scoped-wording repair needed beyond what Luna already recorded.

Exact scope confirmed unchanged: literal `packet-13` q=3 `[2,2,2]` local jet
through `g4` only; `g5` and later contacts, other partitions/passports, and
any polar-budget or JC2 conclusion remain explicitly open, as stated in the
note's boundary and reproduced in `docs/proof-graph.yaml`.

## Lean scope comparison

`JC2Formal/R30/Q3TwoTwoTwoFilter.lean` (theorems `first_coefficients`,
`local_denominators_ne_zero`, `b0_zero_g2_or_g3_ne_zero`,
`totalContact_le_nine_of_branch_cap`, `b0_zero_contact_cap`) faithfully
transcribes the g1..g4 definitions and the B0=0 branch-cap argument. The Lean
statement is honestly **narrower** than the research note in exactly the way
its own docstrings say: the contact-stop semantics ("g2 != 0 implies contact
<= 2", "g2 = 0 and g3 != 0 implies contact <= 3") are supplied as hypotheses
`h_stop_g2`/`h_stop_g3` rather than derived from a formalized Hensel/Newton
lemma, and no root-indexed geometric adapter or nonzero-B0 g5 treatment is
present. This matches the recorded `independent_formal_review_status` in
`docs/r27-r30-formalization-provenance.yaml`. No scope inflation found.
