Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# Cross-model review of R24_HOSTILE_REVIEW_PREPARAMETER

19 September 2026. Base: worktree `task/review-fourfold-sonnet-20260919` from
`origin/main`. Scope: node `R24_HOSTILE_REVIEW_PREPARAMETER`
(`docs/proof-graph.yaml`), status `INDEPENDENT-PASS`, review
`research/r24-common-prefix/00-hostile-review.md` part B, reconstructing the
lemma in `research/r23-frontier/02-preparameter-nonsplitting.md` section 3.

## Frozen inputs (sha256)

```
7419a3bb24e4b057374aa5caf9c2d45b77591cfe1affc3f6afcafc79a4e03a14  research/r24-common-prefix/00-hostile-review.md
5dedfa990889ca0fbc500c3278a9341688ec02ed779dd40bba0418a6fd9693d6  research/r23-frontier/02-preparameter-nonsplitting.md
5f76cb9588ce51f45dc7cb7c6300b27b996b408872720a3be622fde9cd9837d8  research/r23-frontier/check_preparameter_prefix.py
1af2b0b57360cb3552829c94b08c0dbfbe3c5407796e7ca5f33513f0575c4320  research/r24-common-prefix/check_terminal_newton.py
d02e99ab101e450a998098823e72a074194f7c991bc03610fa1cfbdfe795cf4a  docs/proof-graph.yaml
61f153b82e30979853754de1fa934b60fad9bfd6d787edf116b3dd1554f9a70f  research/r24-common-prefix/review_20260919_sonnet_hostile_review.py
```

## Replay

- `research/r23-frontier/check_preparameter_prefix.py` (`timeout 300`): exit
  0, `"passed": 6` of 6 (row1_no_solution / row2 identities / row4 /
  toric+scaled Jacobian checks), matching the note's claim that "the row
  identities are exact symbolic algebra and are covered by
  `check_preparameter_prefix.py`."
- `research/r24-common-prefix/check_terminal_newton.py` (`timeout 300`): exit
  0, `PASS: 78/78 exact checks`, matching
  `02-terminal-newton-and-controls.md` line 165's claim of 78/78.
- No checker is registered in `files:` for this graph node itself (only the
  prose review file); the same "251/251"/"Fraction-based root oracle"
  provenance gap noted for the sibling node applies here and is not
  re-litigated.

## Independent derivation

The central claim of part B is field-theoretic, not a fresh polynomial
identity: "A source branch lying in a degree-`k_j` factor has
coefficient/residue field over `C(p)` of degree at most `k_j`." The note
derives this via "the residue-field degree inequality over `C(p)((t))`."

**Independent method used here (`check_B_ramification_identity` in
`review_20260919_sonnet_hostile_review.py`, exit 0, part `B: True`):** rather
than restating the note's own valuation-theoretic sentence, I invoke the
textbook fundamental identity `e*f = n` for a finite extension `L/K` of a
complete discretely valued field `K` (here `K=C(p)((t))`, a Henselian field,
so the valuation extends uniquely to any finite `L`; Serre, *Local Fields*,
Ch. II Prop. 10, or Neukirch, *Algebraic Number Theory*, Ch. II Thm 6.8) and
exhibit it on two structurally opposite concrete degree-`k` extensions for
`k=2,3`:

1. **Totally ramified** `L=K(t^{1/k})`: ramification index `e=k`, residue
   degree `f=1` — the coefficient field never grows, `f=1<=k`.
2. **Totally unramified in this sense** `L=K(theta)`, `theta^k=p` for `p` a
   free transcendental parameter: `e=1`, `f=k`, verified by confirming
   `Z^k-p` is irreducible over `C(p)` for `k=2,3` via `sympy.factor_list`
   (irreducibility holds for every `k>=1` since `p` is transcendental over
   `C`, the polynomial ring analogue of Eisenstein at the "prime" `p`).

In both cases `e*f=k` exactly and `f<=k`, with equality attained only in the
second (maximally coefficient-field-growing) case, and never exceeded. This
confirms, by a route independent of the note's own phrasing, that a
degree-`k_j` Newton-Hensel factor cannot force a coefficient/residue field of
degree exceeding `k_j` over `C(p)` — exactly the bound the lemma's proof
needs to contradict the assumed degree-`r` target orbit once `k_j<r`.

I also independently checked the immediately preceding step used to launch
the contradiction: "the characteristic polynomial `Psi(W)` governing the
first split is independent of `p`" because `r*nu < r*delta` when `nu<delta`
(so the `-p*t^{r*delta}` term has strictly larger weighted order and cannot
appear in the weight-`nu` characteristic equation). This is a direct
order-of-vanishing comparison (`r*nu < r*delta` for `nu<delta`, `r>0`) and
requires no further checking beyond the stated inequality, which is correct
by hypothesis `nu<delta`.

## Consistency check on the hostile-review record

Same finding as recorded in the sibling review
(`review-20260919-sonnet-hostile-review-simple-cluster.md`): the note
disclaims outside-reviewer status for itself and recommends `AUTHOR-PROOF`,
while the graph carries `INDEPENDENT-PASS` justified by an uncorroborated
"coordinator checkpoint 21" reference not locatable in the current tree. Not
re-derived twice here; see that file for detail. It applies identically to
this node since both cite the same review file and the same "checkpoint 21"
justification clause.

I additionally checked that the lemma's *stated hypotheses* (simple nonzero
face root, `mu=1`; reviewed Chau adapter gives exactly `r` index-one
branches; degree-`r` target orbit; `C'(alpha) != 0`) are exactly the four
numbered hypotheses in `02-preparameter-nonsplitting.md` section 3, and that
the node's own `boundary:` field ("Depends on the already reviewed degree-r
target orbit and does not cover repeated face roots") correctly reflects
hypothesis 3 (assumed, not proved here) and the `mu=1` restriction. No
quantifier drift found between the lemma's prose and the node's `boundary:`.

## Verdict

**PASS**, exact scope as stated. The field-theoretic core survives an
independent derivation via the standard `ef=n` identity for complete
discretely valued fields, exhibited concretely at both ramification extremes
for `k=2,3`; the weight-inequality step that isolates the `p`-independent
characteristic polynomial is a direct, correct arithmetic comparison. Both
available checkers for the surrounding chapter replay clean (6/6, 78/78).

## Comparison with the Luna review

As with the sibling node, no separate Luna Max verdict distinct from
`00-hostile-review.md` exists to compare against; this review supplies the
outside-reviewer opinion the note's own text says was absent, using a
textbook-grounded route (`ef=n` for complete DVR extensions) rather than the
note's own "residue-field degree inequality" phrasing, reaching the same
conclusion.
