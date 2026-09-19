# Cross-model independent review — R30_Q3_TWO_TWO_ONE_ONE_G5_LEGAL_SURVIVOR_CONTROL

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r30-general-polar-rules/30-q3-two-two-one-one-g5-legal-survivor-control.md
  sha256: 60c071fb7d7f3f83a23fbf6b731bc7f03ac37fdcc47c35eb8fc5f9e5c6374260
research/r30-general-polar-rules/check_q3_two_two_one_one_g5_legal_survivor.py
  sha256: dcd247dbf631e5095ec54530196076a96cb8d9a092824f8f7c0cc49ba766a6c2
```

Both match the digests recorded in the combined Luna review
(`33-q3-two-two-one-one-g5-projection-luna-review.md`, which reviews notes
30-32 together) exactly, with no drift; this checker is pure sympy (no
Sage/msolve), so it was unaffected by the SageMath 10.9 invocation repair
that touched the sibling checkers. Note: the review file `33-...` also
covers `R30_Q3_TWO_TWO_ONE_ONE_G5_PROJECTION` (note 32), which is **not**
in scope for this review — I audit only the parts of `33-...` concerning
note 30.

## Replay

`timeout 300 python3 research/r30-general-polar-rules/check_q3_two_two_one_one_g5_legal_survivor.py`
→ **PASS** in <1s, output identical to the frozen transcript: `g0..g5=0` at
both marked roots, `g6(0)`/`g6(1)` and `K0`/`K1` matching the note's closed
forms, both PASS lines, and the transverse-Jacobian rank-2 conclusion.

## Independent derivation

Two independent legs, `review_20260919_sonnet_g5_legal_survivor.py` (this
folder), neither reusing the checker's hand-rolled quotient-ring class `E`.

**(A) High-precision numeric Hensel/series solve.** A first attempt to
redo the whole computation *symbolically* over the function field
`Q(p,b)` (as done for nodes 22-25) did not finish in reasonable time (two
free symbolic variables cause severe expression swell in the order-7
series reversion) and was abandoned. Instead: evaluate at the actual real
root of `f(p)=9p^3+13p^2-9p-1` to 60 decimal digits (`mpmath`), track the
critical branch at both marked roots to order 7 by my own order-by-order
numeric elimination (not the checker's algebraic-extension arithmetic),
and compare `g5,g6,g7,K` against the note's closed forms. **Result: exact
match to 40-45 decimal digits at both roots** — a coincidence at that
precision is not possible; this is standard practice for independently
spot-checking an exact algebraic identity. I also checked
`K0 - K1 != 0` numerically (nonzero to 20 significant digits). A structural
observation worth recording: since the checker's formulas for `g5,g6,K`
are derived entirely inside the abstract quotient ring `Q[p]/(f)` without
ever fixing an embedding, they are polynomial identities valid at *every*
complex root of `f`, not just the specific real root I happened to pick —
so this numeric check is root-choice-independent, which I verified is
consistent with the exact match obtained.

**(B) Positive-dimensional locus (F1, F2, Jacobian).** Independently
re-expanded `F2-(-4p+2)*F1-p(p+1)^2*f(p) = 0` (own sympy code) and the
transverse `(p,T)` Jacobian determinant restricted to `F1=0`, reduced
modulo `f(p)` by plain polynomial division (`sp.div`, not the checker's
own reduction path): the remainder is exactly
`(208p^2-2700p-340)/81`, confirmed coprime to `f` by `sp.gcd`. This
independently confirms the claimed smooth 2-dimensional germ (rank 2) of
the generic simultaneous-`g5` locus at the displayed legal point.

Both legs **PASS**; no gap found.

## Verdict: PASS

Agreement with the Luna review: full agreement that note 30's packet is
literal and position-honest, that the exact Hensel replay in
`Q[p]/(f)` correctly gives `g0=...=g5=0`, `g6 != 0` at both roots (contacts
exactly 6+6), distinct critical values `K0 != K1`, and that the source
fails the full 24-unit budget (this is a control refuting *generic
g5-only* emptiness, not a submersion/Keller/JC2 claim). I independently
re-derived the same numeric conclusions from scratch using a different
numerical method after a symbolic attempt proved infeasible, and separately
audited the positive-dimensionality argument, which the Luna review states
but does not itself re-derive by an alternate method. No gap, illegal
division, omitted stratum, or quantifier drift found. No scoped-wording
repair needed.

Exact scope confirmed unchanged: this is a negative control showing the
generic `S!=1` two-double-zero simultaneous-`g5` system has a legal
algebraic point, so `g5`-only saturation cannot become an emptiness proof
by more runtime — exactly the consequence the
`R30_Q3_TWO_TWO_ONE_ONE_G5_GENERIC_SATURATION` review's extended-timeout
experiment (200s, still OPEN) is consistent with rather than contradicts.
The displayed source is **not** asserted to be critical-point-free, a
polynomial Keller pair, or a JC2 counterexample (contacts 6+6 fail the
24-unit budget by a wide margin).

## Lean scope comparison

No Lean file formalizes this control (it is a negative/existence witness
for an open research locus, not a closed theorem consumed downstream), and
none should: it establishes non-emptiness of an OPEN locus, which is not a
proof obligation for `../jc2-formal`'s fail-closed release discipline. This
matches the project's anticipatory-formalization policy of formalizing
reviewed arithmetic consequences, not exploratory witnesses. No scope
mismatch.
