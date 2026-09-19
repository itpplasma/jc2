Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# Cross-model review of R30_Q3_C0_DOUBLE_P7_FILTER

19 September 2026. Base: worktree `task/review-fourfold-sonnet-20260919` from
`origin/main`. Scope: node `R30_Q3_C0_DOUBLE_P7_FILTER`
(`docs/proof-graph.yaml`), status `EXACT-COMPUTATION-SCOPED`, review
`research/r30-general-polar-rules/08-four-two-c0-next-hensel-p7-luna-review.md`.
`[4,2]` allocation `(2,0)`, `C0=0` chart, legal locus
`b*rho*(rho^2-a) != 0`.

## Frozen inputs (sha256)

```
471ef83a3abe0012c681a98ac1020dc09146c2bc1a8217cd74c7ce598c5ac4d2  03-four-two-open-allocation-compression.md
1d520f83746cac5d36bbf92c9580b4afaaed72c5227ff4b5cb4555ddb4083b05  07-four-two-c0-next-hensel-p7.md
907a371a7f2969782e94cd9a3ecf4477c420c6337b09bbe98760dd57098890a7  08-four-two-c0-next-hensel-p7-luna-review.md
73914e3ca40704541cef99606bec421d813933189757acc8d4d18e58e8673447  check_four_two_open_allocation_compression.py
67d002eb8b90caf2b3a8200b518306a01c312d78b0b993fb77169fb133bf7638  check_four_two_c0_hensel_p7.py
284ce441bb43c98998181b8a12b96c330d5fb8c60ed2195b1651f8b12c8e5c7c  review_20260919_sonnet_c0_double_p7.py
```
(paths relative to `research/r30-general-polar-rules/`)

The note (`07-...md`) and checker (`check_four_two_c0_hensel_p7.py`) hashes
above are **byte-identical** to the "candidate note/checker hashes" the Luna
review itself records (`1d520f83...`, `67d002eb...`): no drift since that
review.

## Reading the existing Luna review first

`08-four-two-c0-next-hensel-p7-luna-review.md` gives **INDEPENDENT-PASS WITH
EXPLICIT SCOPE**: reran the checker, got the same `P7`/`F27` fingerprints and
`msolve` `[-1]:`; confirmed `H_w(0,-rho)=-2*b*rho` makes `b*rho!=0` exactly
the simple-branch locus; confirmed `nu>=8` forces `k2=...=k7=0`, i.e.
`P2=...=P7=0`; confirmed the auxiliary equation is expanded (not factored)
before the msolve call; and cross-checked note-03's branch coverage
(ramified, `v=0`, `v=s^2 z` for `rho=0`; ramified and both linear-chart
branches for `rho!=0`). No independent re-derivation of `P7`/`F27` from a
different method is recorded there — the Luna review is a careful replay-plus-
bridge-audit, not a from-scratch second derivation.

## Replay

- `check_four_two_c0_hensel_p7.py` (`timeout 300`): exit 0, output identical
  to the note's "Expected final lines", including `msolve` `[-1]:`.

## Independent derivation

`review_20260919_sonnet_c0_double_p7.py` (exit 0, `OVERALL: PASS`) supplies
what the Luna review did not: independent evidence using different tools and
new computations, not a second read of the same msolve call.

1. **msolve output-contract verification.** Read `msolve --help` directly:
   its documented contract is "`[-1]:`" exactly when there is "no solution in
   an algebraic closure of the base field", and when there IS a nonempty
   0-dimensional variety, the default (no `-P` flag) output is instead "real
   solutions to the input system" — a materially different, non-`[-1]:`
   format. Built two control systems to confirm this operationally, not just
   from the help text: `x^2+1=0` (no real root, nonempty complex) returns
   `[0, [1, []]]:` (an explicit empty-real-list marker, NOT `[-1]:`), while
   `x=0, x=1` (truly inconsistent, empty over Qbar) returns exactly `[-1]:`.
   This directly falsifies the concern that `[-1]:` could be a real-root-mode
   artifact: msolve visibly distinguishes the two cases, and the checker's
   result is the true-emptiness one.
2. **Fresh, independently coded msolve re-invocation.** Extracted `P[2..6]`,
   `P7`, `a,b,rho,C2` from the checker's own namespace (`runpy.run_path`,
   legitimate reuse of the shared construction, not of its verdict), built
   the augmented system with a from-scratch polynomial serializer (different
   code from the checker's `msolve_text`), and reran msolve: **`[-1]:`**,
   reproduced independently.
3. **Independent finite-field saturation, new evidence.** This node's own
   checker runs **no finite-field check at all** — only the char-0 msolve
   call. I ran an additional, genuinely new saturation
   `sat_{b*rho*(rho^2-a)}(P2,...,P7) = (1)` in `F_40009[C2,a,b,rho]` via
   Singular's `sat_with_exp` (the same mechanism the sibling R10 node's own
   checker uses over `F_32003`, applied here at a fresh prime never used by
   this chart before): **exponent 6, `reduce(1,S[1])=0`** — confirmed unit
   ideal. (An initial attempt at a full char-0 Groebner-basis unit-ideal
   test via Singular's generic `std` on the 5-variable system did not
   terminate within several minutes and was abandoned in favor of this
   saturation route, which finished in seconds — consistent with msolve's
   specialized solver being the right tool for the char-0 claim, and
   Singular's saturation algorithm, not its generic `std`, being the right
   independent cross-check.)

## Consistency and scope checks

- `nu>=8` forcing `P2=...=P7=0`: verified against the note's own accounting
  `I_a=7+nu`, required `nu=16` (from `I_a<=14` claim requiring the excess
  `nu>=8` region to be empty) — matches note 07's displayed logic exactly;
  no quantifier drift between the boundary text ("legal `rho!=0` Hensel
  branch is excluded") and the actual scope of the msolve/saturation system
  (both fix `C0=0` and the `(2,0)` allocation only).
- `boundary:` field correctly states this closes only the stated `C0=0`
  chart within `(2,0)`, not other `(2,0)` charts, other `[4,2]` allocations,
  `[4,1,1]`, or JC2 — matches the note and my own reading of the algebra
  (the `rho=0` branch is bounded separately at `I_a=9` in note 03, not by
  this system).

## Verdict

**PASS.** The msolve emptiness claim survives an independent contract check
(with explicit falsifying/non-falsifying control examples), a fresh
independently-coded re-invocation, and new finite-field saturation evidence
at a prime never previously used for this chart. Scope exactly as stated.

## Comparison with the Luna review

Agreement on the verdict and scope. This review adds: explicit, tested
confirmation that msolve's `[-1]:` is a genuine algebraic-closure-emptiness
certificate rather than a real-root artifact (the Luna review for the
sibling R10 node did the same "`msolve --help` plus two control systems"
check; this P7 node's own Luna review did not record that check, so this
fills that specific gap); a second, independently-coded msolve replay; and
brand-new finite-field saturation evidence this node previously lacked
entirely.
