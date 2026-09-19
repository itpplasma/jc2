# Working review — R30_SHARED_BAND_ZERO_BUDGET

**Model:** Claude Sonnet (Sonnet 5, `claude-sonnet-5`). Cross-model
independent review by Claude Sonnet; the Luna Max review is recorded
separately in the node's `review:` field. Policy: this is a working review
under the repository owner's 2026-09-19 decision that reviews target only the
live dependency set; recorded in the node's `cross_model_review:` field. It
is not the final independent/publication-gate review.

## Frozen inputs

- Base commit: `487014800e3b27c5afc04bff05a3b4a8efaeba83` (origin/main,
  "Promote reviewed q3 normalization and completeness").
- Reviewed files and SHA-256 (same note/checker pair as
  R30_POLAR_BRANCH_EULER_IDENTITY, which this node depends on):

```text
research/r30-general-polar-rules/00-general-polar-rules-and-falsification-programme.md
  33255d3f1bbe27dfc29535577b6f05db5e61dc2ea621af17bea079817e1f574b
research/r30-general-polar-rules/check_general_polar_rules.py
  2959ac48d78d26ed10ba488da1961db96b1d83eaa7d3d1627d2528db7a7eee59
```

## 1. Existing-review search

`grep -ril` for the node id and for `general-polar-rules` under `research/`
and `docs/` finds no prior review file for this node beyond the "review:
pending" mention in `docs/reviews/fable-review-db989-20260919.md:229`. First
working review of this node.

## 2. Replay

Same checker as R30_POLAR_BRANCH_EULER_IDENTITY (this node's own `files`/
`checker` fields point at the same pair):

```text
$ timeout 300 python3 research/r30-general-polar-rules/check_general_polar_rules.py
PASS R30 general polar rules
first-band checks: 36
...
```

Result: **PASS**, real time ≈1.8 s. The 36 replays vary `M` and `h` but each
one tests a **single** repeated root of `A(v)` at a time.

## 3. Independent derivation

Script: `review_20260919_sonnet_shared-band-zero-budget.py` (same folder),
deterministic, seed 20260919, no network.

The node's own boundary text says "the general statement rests on the
displayed smooth-branch leading-term proof, not the finite tests," and the
checker never actually exercises the "distinct roots compete for the same
finite-degree B zero budget" claim, since it never puts more than one
repeated root of `A` in play at once. This review targets exactly that gap:
build `A(v)` with **two or three simultaneous repeated roots** (mixed
`h in {2,3,4}`) sharing **one** global `B(v)`, and independently compute
each local intersection number `I_a` by the order-of-restriction method
(own Newton solver at each root's local coordinate; see the companion
review's script for the same method applied to a single root).

Replay:

```text
$ timeout 300 python3 research/r30-general-polar-rules/review_20260919_sonnet_shared-band-zero-budget.py
instances with >=2 simultaneous repeated roots tested: 10
exact budget inequality 2H+D<=deg(B) held on: 10 / 10
ord_a(B)=2 witness (excluded "later band" stratum): h= 4  resultant-valuation I_a= 6 ; order-of-restriction is inconclusive here because both F,G are singular at this point, confirming this case sits outside the first-band rules and needs the higher-order data the note flags as open
ALL PASS: review_20260919_sonnet_shared-band-zero-budget
```

Findings:

- On 10 random multi-root instances, each root's local rule (`I=h-1` when
  `B(a)!=0`, `I=h` when `B(a)=0,B'(a)!=0,h>=3`) held exactly as stated, and
  the aggregate budget inequality `2H+D <= deg(B)` held in every case — no
  counterexample to the counting claim.
- The one-directional character of the implication was checked explicitly:
  `I_a>h` was confirmed to force `ord_a(B)>=2` on every instance where it
  occurred (forward direction asserted in code), and a converse witness was
  built (`h=4`, `ord_0(B)=2`) where the order-of-restriction method is
  **inconclusive** because both `F` and `G` are singular at that point (the
  first-band rules genuinely do not determine `I_a` there). Falling back to
  a resultant valuation (cross-check only, not part of the independent
  method) on that instance gives `I_a=6`, i.e. `6 > h+1`, not just `h+1` —
  a real, currently-open case, not a hidden error: it lands exactly in the
  "B identically zero and the h=2 simple-zero stratum are separate... later
  bands may still raise contact" gap the note itself names as open. This
  review corroborates that the omission is genuine (the excess can be more
  than one unit) and does not silently get absorbed by the stated rules.

## 4. Hunt for omitted strata / illegal division / quantifier drift

- **Omitted stratum, confirmed genuine and correctly flagged**: any root
  with `B(a)=0` **and** `B'(a)=0` (`ord_a(B)>=2`) is outside both displayed
  rules. §3's witness shows the excess intersection there is not bounded by
  the same leading-order argument (order-of-restriction fails because both
  curves are singular), and a resultant cross-check gives an excess of 2 (not
  1) above `h`. The note's own boundary language already excludes this case
  ("B identically zero and the h=2 simple-zero case is... separate"; "later
  bands may still raise contact") — no undisclosed gap, but this review
  confirms by direct computation that the gap is real and not vacuous.
- **No illegal division** found in the first-band derivations themselves
  (both branches used, `s=s(v)` on the `G=0` or `F=0` curve, require exactly
  the nonvanishing hypothesis already stated as the rule's premise).
- **Quantifier drift**: none found. "`I_a>h => ord_a B>=2`" is used strictly
  as one-directional in the note; this review's converse witness (§3) shows
  the note is correct not to claim the biconditional.
- **Aggregate counting claim itself**: `sum_a ord_a(B) <= deg(B)` is an
  elementary consequence of the fundamental theorem of algebra for nonzero
  `B`, not new content; the substantive, independently-confirmed content is
  that the per-root local rules used to build `H` and `D` are correct even
  when several repeated roots of `A` are present simultaneously and share
  one `B`, which the note's own checker never tests directly.

## 5. Lean consumer scope comparison

`docs/r27-r30-formalization-provenance.yaml` (in `../jc2-formal`) lists
`R30_SHARED_BAND_ZERO_BUDGET` consumed by `JC2Formal/R30/FirstBandRules.lean`
(interfaces `firstBandG_sDerivativeAtOrigin`, `firstBandF_sDerivativeAtOrigin`,
`firstBandG_branch_coeff`, `firstBandG_branch_coeff_ne_zero`). Direct
inspection of `JC2Formal/R30/FirstBandRules.lean` (header docstring, lines
1-20) states explicitly: "The local intersection-order statements in the
research note are deliberately not asserted here. In particular, no
implicit-branch or contact-order theorem is inferred from the coefficient
identities below." `grep` for `sorry`/`axiom` in the file finds none.

**No scope drift found.** The Lean module formalizes only the coefficient
facts underlying the rules (`G`'s/`F`'s `s`-derivative at the origin equals
`(M-1)B(0)`/`B'(0)` and is nonzero under the stated hypothesis) — it does
**not** assert `I=h-1` or `I=h` as an intersection-multiplicity theorem, and
it certainly does not assert the aggregate budget inequality or the
multi-root case this review probed. The Lean scope is strictly narrower than
both the note's stated result and this review's independent checks, which is
the conservative direction.

## Verdict

**PASS.** No wording repair needed. The first-band rules replay correctly
under an independent order-of-restriction method, including on genuinely new
instances (multiple simultaneous repeated roots sharing one `B`) that the
note's own checker does not exercise, and the aggregate budget inequality
holds on every instance tried. The excluded "later band"
(`B(a)=0,B'(a)=0`) stratum is confirmed genuinely open and correctly flagged
as such — not silently subsumed. Lean consumer scope is strictly narrower
(coefficient algebra only) than the note's own boundary language, so there
is no drift to repair on either side.

Exact scope of this PASS: the two displayed local rules and the resulting
budget inequality, for `B` not identically zero and away from the
`ord_a(B)>=2` stratum; that stratum remains OPEN exactly as the note states.
