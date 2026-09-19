Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# Cross-model review of R24_HOSTILE_REVIEW_SIMPLE_CLUSTER

19 September 2026. Base: worktree `task/review-fourfold-sonnet-20260919` from
`origin/main`. Scope: node `R24_HOSTILE_REVIEW_SIMPLE_CLUSTER`
(`docs/proof-graph.yaml`), status `INDEPENDENT-PASS`, review
`research/r24-common-prefix/00-hostile-review.md` part A.

## Frozen inputs (sha256)

```
7419a3bb24e4b057374aa5caf9c2d45b77591cfe1affc3f6afcafc79a4e03a14  research/r24-common-prefix/00-hostile-review.md
5563f2e7c7b8d6fbc3757b94533c3cecb68567384447aa199221e74e7ad472e2  research/r23-frontier/01-terminal-synthesis-and-divisibility.md
c2ecc972cd19d0954402b45896e1b68253bdd2c89c62139e36705595c3715fda  research/r24-common-prefix/check_global_prefix.py
d02e99ab101e450a998098823e72a074194f7c991bc03610fa1cfbdfe795cf4a  docs/proof-graph.yaml
61f153b82e30979853754de1fa934b60fad9bfd6d787edf116b3dd1554f9a70f  research/r24-common-prefix/review_20260919_sonnet_hostile_review.py
```

## Replay

- `research/r24-common-prefix/check_global_prefix.py` (`timeout 300`): exit 0,
  `PASS: 660/660 exact checks`. This is "the preceding global checker" that
  `02-terminal-newton-and-controls.md` line 165 says reports 660/660 — matches.
- The note's own "supplied R23 checker ... 251/251 PASS" and "R24 ... separate
  symbolic checker with a Fraction-based root oracle" are **not locatable** as
  distinct files in the current tree under `research/r23-frontier/` or
  `research/r24-common-prefix/` (only `check_preparameter_prefix.py`, 6/6
  PASS, and `check_global_prefix.py`, 660/660 PASS, exist as checkers in
  `files:`/nearby). This 251/251 count cannot be independently replayed from
  the present repository state; it is provenance that predates this checkout
  or lives outside the graph's `files:` list. Flagged, not treated as FAIL,
  since node `R24_HOSTILE_REVIEW_SIMPLE_CLUSTER` itself lists no checker.
- No dedicated checker is registered in `files:` for this node (only the
  prose review file). Checker replay for the node itself: **BLOCKED** (none
  registered); the two adjacent checkers above (`check_global_prefix.py`,
  660/660) back the claim this node reconstructs and both PASS.

## Independent derivation

`review_20260919_sonnet_hostile_review.py` (run `timeout 300 python3
review_20260919_sonnet_hostile_review.py`, exit 0, `OVERALL: PASS`)
re-derives, by methods different from the checkers above, the two
self-contained algebraic cores of part A:

1. **Index-one residue formula.** For `z_i=alpha+a_i t+O(t^2)` in the chart
   `x=tz`, `y=t^-2 z^-1`, built `x dy` as an honest derivative
   `x*(dy/dt)` in sympy (not the note's displayed intermediate identity
   `x dy = -2t^-2 dt - t^-1 dz/z`) and read the residue as the `t^-1`
   coefficient, on 5 random rational `(alpha, a_i, next-order term)` triples.
   All 5 match `Res_i = -a_i/alpha` exactly, and the result is independent of
   the free `t^2` coefficient, as it must be for a residue.
2. **Ramified (r=2) companion formula.** Independently checked the sibling
   formula in `01-terminal-synthesis-and-divisibility.md` section 2,
   `Res(x dy) = -2b/alpha + w^2/alpha^2` under `t=sigma^2`, using sympy's
   `residue()` in `sigma` directly (a different mechanism from series
   truncation), on 5 random instances including a free cubic term to confirm
   irrelevance of higher order. All 5 match exactly. This formula is the one
   actually justifying the "every individual residue is zero" step that part
   A of the hostile review leans on; both displayed chart identities check
   out independently.
3. **Divisibility-forces-zero tail.** The claim "a polynomial of degree
   `<= rd-1` divisible by `f^r` (degree `rd`) is therefore zero" is
   elementary but was verified concretely: built the exact-division remainder
   as a polynomial in `z` with generic coefficient symbols `c_0,...,c_{rd-1}`
   and confirmed the Jacobian of the remainder's `rd` coefficients with
   respect to the `c_i` has full rank `rd` (so the only solution making the
   remainder vanish is the zero vector), on 4 random `(r,d,f)` instances.

## Consistency check on the hostile-review record

`00-hostile-review.md` itself states: "this conversation does not supply a
distinct outside reviewer. Accordingly the repository evidence status remains
**AUTHOR-PROOF**; the PASS verdicts below are scoped in-session reconstruction
verdicts, not author-versus-reviewer promotion." The graph node nonetheless
carries `status: INDEPENDENT-PASS`, justified in the node's own `statement:`
field by "Coordinator checkpoint 21 independently reaches the same scoped
verdict" — an external corroboration distinct from the hostile-review note's
self-assessment. I searched the current tree for "checkpoint 21" and found
only unrelated hash-prefixed "checkpoint 216ebaba..." references in
`research/general-pq-carry-20260911/`, which are a different, textually
coincidental token, not this checkpoint. **I could not locate the artifact
that would corroborate "coordinator checkpoint 21" as a second, independent
verdict.** This does not contradict the mathematics (the two independent
re-derivations above both PASS on genuinely new random data and a genuinely
different formula-construction method), but the specific institutional
justification for `INDEPENDENT-PASS` status printed in the graph is currently
unverifiable from the repository alone. This is a documentation-provenance
finding, not a mathematical one; I have not changed `status` or `review`
per instructions.

## Verdict

**PASS** (mathematics). The residue formulas and the elementary
divisibility-forces-zero tail both replay correctly under independent
construction on fresh random data. Checkers available for the wider chapter
(`check_global_prefix.py`, `check_preparameter_prefix.py`) replay clean.
Scope exactly as stated in the node's `boundary:` field: no repeated-root or
later-row extension is claimed or checked here.

**Documentation finding (not a mathematical objection):** the `INDEPENDENT-
PASS` status label is justified in the graph by an uncorroborated
"coordinator checkpoint 21" reference, while the review file's own prose
recommends keeping repository status at `AUTHOR-PROOF`. Recommend the
coordinator either locate/cite checkpoint 21 explicitly or reconcile the
status label with the review file's own disclaimer; I have not altered either
field.

## Comparison with the Luna review

No separate Luna Max review record exists beyond `00-hostile-review.md`
itself (the same file is cited as `review:` for this node); there is no
distinct Luna verdict to compare against beyond what is analyzed above. This
cross-model pass supplies the missing second, differently-derived opinion
that the note's own text says it could not supply for itself.
