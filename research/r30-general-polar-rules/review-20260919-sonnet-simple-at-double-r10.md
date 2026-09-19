Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# Cross-model review of R30_Q3_SIMPLE_AT_DOUBLE_R10

19 September 2026. Base: worktree `task/review-fourfold-sonnet-20260919` from
`origin/main`. Scope: node `R30_Q3_SIMPLE_AT_DOUBLE_R10`
(`docs/proof-graph.yaml`), status `EXACT-COMPUTATION-SCOPED`, review
`research/r30-general-polar-rules/06-four-two-simple-at-double-r10-luna-review.md`.
`[4,2]` allocation `(0,1)`, generic (`H!=0`) branch, legal locus
`q*u*(u+1)*H*L != 0`.

## Frozen inputs (sha256)

```
3b90cf8de5023ab589768e8b20cd463e039199092562aef623901aa645d755e0  04-four-two-simple-at-double-reduction.md
96ef96ace10ed6a1f82871a620c128e444e891e1fce443d3e23954e5b535ec37  05-four-two-simple-at-double-r10.md
7927637a78b78dc6327e8050441036da246e4854b19a68432d4dddbcfcba444c  06-four-two-simple-at-double-r10-luna-review.md
92bc8cb3baf65a707d66bdd98bd3135630f6bc7195575248669e64e1e5c722be  check_four_two_simple_at_double.py
390b427d044e94a5455891c32adb7e5de3abe5385daad010b9acffc2f08dcad1  check_four_two_simple_at_double_r10.py
5d5058c0b71f17e529f7d34b2d25c4d1d5a92080294dbe5efd1a6fe14eef4f30  review_20260919_sonnet_simple_at_double_r10.py
```
(paths relative to `research/r30-general-polar-rules/`)

## Reading the existing Luna review first

`06-four-two-simple-at-double-r10-luna-review.md` gives **INDEPENDENT-PASS
WITH EXPLICIT SCOPE**: reran the checker (48.3s), got the identical printed
lines including `F_32003 saturation: reduce(1,S[1])=0, exponent 3` and
`msolve` `[-1]:`; **independently confirmed from `msolve --help` and two
control systems that `[-1]` means no solution in the algebraic closure**
(the same check I planned to run independently — see below, where I
reproduce this with my own control examples rather than trusting the
description); confirmed the expanded-vs-factored auxiliary equation
distinction is load-bearing; reconstructed the packet-13 local family and
root-separation normalization independently; and audited the branch
coverage (`H=0` excluded by the predecessor `q^15` certificate; `q=0`, `u=0`,
`u+1=0` correctly outside this allocation's legal locus; `L=0` is the
forbidden zero-leakage locus, never divided out).

## Replay

- `check_four_two_simple_at_double_r10.py` (`timeout 300`): exit 0, output
  identical to the note's expected lines: `R10 fingerprint: total degree 21,
  1366 terms, degrees (12,9,12,9)`, `F_32003 saturation: reduce(1,S[1])=0,
  exponent 3`, `Q characteristic-zero legal system: [-1]:`.

## Independent derivation

`review_20260919_sonnet_simple_at_double_r10.py` (exit 0, `OVERALL: PASS`),
structured identically to the sibling `(2,0)` review for direct comparability:

1. **msolve output-contract verification**, same two control systems as the
   `(2,0)` review (`x^2+1=0` -> `[0,[1,[]]]:`, not `[-1]:`; `x=0,x=1` ->
   `[-1]:`). This independently reproduces, with my own runnable examples,
   the fact the Luna review states it checked but does not display.
2. **Fresh, independently-coded msolve re-invocation** on `R6,...,R10` plus
   the expanded auxiliary `z*q*u*(u+1)*H*L-1`, extracted from the checker's
   own namespace via `runpy.run_path` and serialized with fresh code (not
   the checker's `msolve_text`): **`[-1]:`**, reproduced.
3. **Independent finite-field saturation at a fresh prime** `F_40009` (the
   note and its Luna review only checked `F_32003`): Singular's
   `sat_with_exp` gives **exponent 3, `reduce(1,S[1])=0`** — the SAME
   saturation exponent as at `F_32003`, at a different prime with no shared
   arithmetic accident, which is exactly the kind of cross-prime agreement
   that gives confidence the finite-field unit ideal is not a
   modulus-specific artifact.

## Consistency and scope checks

- The `boundary:` field ("independently reviewed exact-computation exclusion
  of the fixed normalized q=3, ell=0, r=2 (0,1) R6,...,R10 legal system
  only") matches both notes and my own reading: this closes only the
  generic `H!=0` branch of allocation `(0,1)`; the exceptional `H=0` branch
  is closed separately in note 04 by the `q^15` elimination (also replayed
  as part of `check_four_two_simple_at_double.py`, not separately reran
  here since it is unchanged from note 04's own already-reviewed claim).
- No drift found between the node's `result:` field and the note: both cite
  "1366 terms", "degrees (12,9,12,9)", "F_32003 ... exponent 3", "msolve
  [-1]".

## Verdict

**PASS.** Independently confirmed by a fresh msolve re-invocation and new
finite-field saturation evidence at a second prime giving the same exponent,
on top of a clean checker replay.

## Comparison with the Luna review

Full agreement. The Luna review already performed the `msolve --help` +
control-system contract check in prose; this review reproduces that exact
check as a runnable artifact and adds a genuinely new independent
computation (a second prime's saturation) that neither the note nor the
Luna review contains.
