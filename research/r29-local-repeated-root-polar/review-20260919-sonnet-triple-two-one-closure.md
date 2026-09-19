# Cross-model independent review — R29_Q3_TRIPLE_TWO_ONE_CLOSURE

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Scope of this node and of this review

`R29_Q3_TRIPLE_TWO_ONE_CLOSURE` has no dedicated research note; it is a
synthesis recorded directly in `docs/proof-graph.yaml`, combining three
already-scoped pieces:

1. `R29_Q3_TRIPLE_TWO_ONE_PARTIAL` (notes 19/20): `B=0` and allocations
   `(0,0),(1,0),(2,0)`, plus the `C1=0` sub-branch of the double-zero
   allocation `(0,2)` (`I_c<=6`).
2. `R29_Q3_TRIPLE_TWO_ONE_EXCEPTIONAL_DOUBLE_ZERO` (notes 21/22): the
   complementary `C1=2h^3q` sub-branch of `(0,2)` (`I_c<=10`).
3. `R29_Q3_TRIPLE_TWO_ONE_GENUS_DELTA_CANDIDATE` (notes 36/37): the
   remaining simple-zero allocations `(0,1)` and `(1,1)`.

**Nodes 1 and 2 above (research notes 19-22) are outside the six-node batch
assigned to me** (they belong to the first half of this chain, reviewed
separately) and I did not replay their checkers or re-derive their algebra
in this pass. My review of `CLOSURE` therefore covers exactly what is
`CLOSURE`'s own specific claim: that combining these three pieces is a
**complete, non-overlapping** partition-space argument, plus the parts of
node 3 that I already independently re-derived in full above. `CLOSURE`
reuses `check_triple_root_3_2_1_genus_delta_candidate.py` as its only
checker (already replayed under the genus/delta review, PASS, 0.9s); there
is no separate `CLOSURE`-only checker to run.

**Cross-model review status of the upstream first-half nodes:** as of this
review, `docs/proof-graph.yaml` records no `cross_model_review` field yet
for `R29_Q3_TRIPLE_TWO_ONE_PARTIAL` or
`R29_Q3_TRIPLE_TWO_ONE_EXCEPTIONAL_DOUBLE_ZERO`. This is a live-set
coverage gap for full publication-gate closure (per PLAN.md's review
policy), not a defect in `CLOSURE`'s own synthesis logic.

## Independent verification of the synthesis's completeness

This is the substantive thing I could check independently for `CLOSURE`
itself: **is the case list exhaustive and non-overlapping?**

The local first band `B0(u)` at the double root is a polynomial of degree
`<=2` (three coefficients `b0,b1,b2`). Its allocation is described by
`(ord_a B0, ord_c B0)`, the vanishing orders of the *same global* `B0` at
the triple-root position `a` and the double-root position `c` (`a!=c`).
A nonzero polynomial of degree `<=2` has at most 2 roots counted with
multiplicity over `C`, so for `a!=c`:

```text
ord_a(B0) + ord_c(B0) <= deg(B0) <= 2      (whenever B0 is not identically 0).
```

I checked this constraint directly: of the 9 a priori pairs in
`{0,1,2}x{0,1,2}`, only 6 satisfy `sum<=2`: `(0,0),(1,0),(2,0),(0,1),(1,1),
(0,2)`. The excluded triples `(2,1),(1,2),(2,2)` (sums 3,3,4) are
mathematically impossible for a nonzero degree-`<=2` polynomial with two
distinct evaluation points — not omitted cases, vacuous ones. Together with
the separately-handled `B0=0` (identically zero) case, this gives exactly 7
cases, **exactly matching** the 7 cases the closure text lists (`B=0`;
`(0,0),(1,0),(2,0)`; `(0,2)`; `(0,1),(1,1)`). No allocation is missing and
none is double-counted.

I also checked the internal split of `(0,2)` between notes 19/20 and
21/22 for exhaustiveness (this is the one place the closure's own
completeness claim rests on a fact proved inside the out-of-scope note 19,
so I read the relevant lines of note 19 without replaying its checker):
note 19 reports the `g5` pivot on the `(0,2)` (double-zero, `m=0,b!=0`)
chart as `g5=C1*b*(-C1+2h^3q)/(4h^6q^2)` — this is a genuine finite-contact
requirement (an inherited necessary vanishing condition on this chart), and
its numerator factors as `C1*b*(-C1+2h^3q)`, whose only roots in `C1`
(given `b!=0`) are `C1=0` and `C1=2h^3q`. These are exactly the two
sub-branches notes 19/20 and 21/22 respectively cover. This confirms the
`(0,2)` split is itself exhaustive by an explicit quadratic factorization,
not an assumed dichotomy — I verified this algebraically by inspection
(`C1*b*(2h^3q-C1)` has exactly the two displayed roots), without needing to
replay note 19's checker.

## Verdict: PASS at the synthesis's exact scope

The combinatorial completeness of `CLOSURE`'s case list is verified
independently: the enumeration of `(ord_a,ord_c)` allocations is exhaustive
given the hard degree bound on `B0`, the `B0=0` case is handled separately
and does not overlap the nonzero cases, and the internal `(0,2)` split
between the two upstream notes is itself forced by an explicit quadratic
factorization rather than assumed. Combined with my full independent
re-derivation of the genus/delta piece (node 5 above, PASS), I find no gap
in `CLOSURE`'s own synthesis logic.

This verdict does **not** independently re-verify the two upstream first-
half checkers (`check_triple_root_3_2_1_double_root_partial.py`,
`check_triple_root_3_2_1_double_partial.py`,
`check_triple_root_3_2_1_double_exceptional.py`) or their algebra beyond
the single factorization fact quoted above; that replay and independent
audit is the first-half reviewer's assignment and remains a listed
dependency, not something this review certifies.

## Exact scope

`CLOSURE` excludes only the fixed normalized packet-13 `q=3, ell=0, r=2`
`[3,2,1]` partition, conditional on: the packet-13 source reconstruction,
affine submersion, and the inherited 24-unit opposite-face polar budget
(`R27_Q3_SMALLEST_POLAR_BUDGET`, status **CONDITIONAL**,
`research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md`,
independently audited in
`research/r24-common-prefix/audit-20260919-sonnet-polar-budget.md`). It
does not address other partitions, passports, source cells, `r>2`, `ell=1`,
the immersed endpoint, the post-`q=3` general theorem, or unrestricted JC2,
exactly as its own boundary text states.

## Comparison with the Luna review

`CLOSURE`'s `review:` field points at the same Luna review as
`GENUS_DELTA_CANDIDATE` (`37-triple-two-one-genus-delta-luna-review.md`),
since the closure step itself introduces no new mathematics beyond
combining already-reviewed pieces. I agree with this structure: Luna's
review audits the genus/delta bridge in full (see my comparison in that
node's review above) and the combinatorial completeness argument I checked
here is elementary enough that it does not require a separate dedicated
review pass, though I record it explicitly here since neither the closure
text in `proof-graph.yaml` nor the genus/delta Luna review spells out the
`ord_a+ord_c<=2` degree argument or the `(0,2)` quadratic-split argument in
so many words.

## Lean scope comparison

No dedicated Lean file targets the `CLOSURE` synthesis itself (it is a
`proof-graph.yaml`-only accounting node); the relevant Lean scope
comparison for its genus/delta constituent is given under
`R29_Q3_TRIPLE_TWO_ONE_GENUS_DELTA_CANDIDATE` above.
