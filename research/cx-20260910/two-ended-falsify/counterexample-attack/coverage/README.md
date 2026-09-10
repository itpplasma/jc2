# Search coverage: exact domains, evidence, and mathematical exclusions

This directory indexes coverage. It does not replace PLAN.md as the live
research dashboard. A missing case is never inferred from a completion
percentage, and a time limit never becomes an exclusion.

`external-results.json` records published and concurrent exclusions at exact
versions. Its trust grade and scope are part of each no-retry decision: an
external claim may suppress duplicate computation without becoming a theorem
proved in this repository. Validate its structure with
`python coverage/check_external_results.py`.

The canonical domain `target-two-interior-v1` contains exactly 3,264,012
coefficient-labeled first components. Its specification, inclusive intervals
of independently verified case IDs, and evidence hashes are recorded in
`target-two-interior-v1.json`. Case IDs agree with the submitted cluster
enumeration. Query one with:

    python coverage/ledger.py --query 0

Run from the counterexample-attack directory, using the local interpreter.
The query reports **finite mate-certificate coverage** and mathematical
counterexample exclusion in separate fields. The latter must not be
misreported as a no-mate certificate.

`ledger.py --ingest PATH` accepts a completed gzip JSON certificate packet
or gzip JSON-lines shard, validates every polynomial against its case ID,
and rechecks the exact dual identity before adding coverage. It merges
overlapping ID intervals, so reimporting a packet cannot inflate the count.
Malformed, truncated, mislabeled, or invalid packets leave the prior ledger
unchanged. Candidate records require separate direct mathematical review.
Unresolved records remain unresolved unless an exact exclusion covers them.

## Finite domains already independently verified

| Domain | Cases | Scope |
| --- | ---: | --- |
| Small top (6,12), zero/one/two lower terms | 15,665 | Recorded coefficient alphabets; Q rectangle (9,18) |
| Target top (32,40), zero/one lower term | 5,401 | Four-value alphabet; Q rectangle (48,60) |
| Target top (32,40), two terms from small window | 15,664 | Signs +/-1; Q rectangle (48,60) |

These finite families are pairwise disjoint as first-component records.
The third embeds in `target-two-interior-v1`; it must NOT be counted again
if the same cases return from the cluster. The original packets, their
precise support conventions, and independent review hashes remain in
../sparse and ../review.

## Mathematically covered families

- [One-lower theorem](../sparse/one-lower-theorem.md): arbitrary complex
  lower coefficient and any polynomial mate degree, in its exact box.
- [Diagonal theorem](../diagonal.md): x+F(x^a y^b), a>=1,b>=2,
  F nonconstant, no mate of any degree.
- [Old-template gradient theorem](../critical-review.md): its full
  parameter family has a gradient zero, with the stated degree assumptions.
- [Full two-lower counterexample exclusion](../strategy/axis-residual.md):
  ALL of `target-two-interior-v1`, indeed arbitrary nonzero coefficients,
  cannot yield a counterexample. For 4,560 sign-labeled axis cases this
  proves no mate at any degree. For the complement the quoted line theorem
  says that a Keller mate would produce an automorphism. These conclusions
  have different meanings and are retained separately.

The full two-lower domain is therefore CLOSED FOR COUNTEREXAMPLE SEARCH,
even though many individual cases have no imported finite certificate.
The clusters were canceled for this mathematical reason. Their completed
and partial files are preserved remotely at the locations in ../cluster.
They must not be labeled exhaustive completed computation.

## Rules for the next search

Specify a new immutable domain ID whenever the support window, coefficient
alphabet, fixed terms, or mate bound changes. Keep execution state apart
from independently verified coverage. New jobs should skip both validated
case IDs and applicable proved families, recording which predicate applies.
A theorem with unresolved hypotheses cannot supply a skip predicate.

The next minimal fixed-top-plus-x family needs three additional support
points: a pure x power of degree at least two, a pure y power of degree at
least two, and a y-linear monomial. This is a necessary support bound,
not a construction or a claim that the new family is likely to succeed.
