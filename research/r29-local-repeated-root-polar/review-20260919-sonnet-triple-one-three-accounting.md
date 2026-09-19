Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# R29_Q3_TRIPLE_ONE_THREE_ACCOUNTING — Sonnet cross-model review

19 September 2026. **INDEPENDENT-PASS, agrees with the Luna Max review
(note 18).** JC2 remains **OPEN**. No dashboard `status`/`review` field is
changed by this note.

## Frozen inputs

Reviewed base: `1da1560e28ceb968a32b8cc5ca9780526d299cb4`. SHA-256, matching
note 18's frozen set:

```text
16-triple-root-3-1-1-1-accounting.md   58acd29fd942326e3a5926d06221d5003ba2645ba8f0893c33b8b949120852b5
18-triple-root-3-1-1-1-luna-review.md  435c0d5b6afa84b9cc3b218475e1471b191fcf038fd8b995905980e190934405
check_triple_root_3_1_1_1_accounting.py 2e3daebd2d638de08b8b9c29bf1f3dde743c8424ffddfe716aaca2c00271051e
```

## Replay

```text
check_triple_root_3_1_1_1_accounting.py   PASS (0.3s)
```

Output matches note 18: `F(0,alpha)=A0'(alpha)` unit at `p,q,r`,
contributions `(0,0,0)`; imported triple-root bound `I_a<=14`; opposite
budget `24`; maximum partition contribution `14`.

## Independent derivation

Companion script:
`review_20260919_sonnet_triple-one-three-accounting.py` (sympy only, no
second engine needed — the partition-level bridge here is a single
polynomial-derivative evaluation, not a Newton-Puiseux computation, so the
strongest independent check is a from-scratch symbolic re-derivation plus
numeric witnesses rather than a different CAS engine). Run: `python3
research/r29-local-repeated-root-polar/review_20260919_sonnet_triple-one-three-accounting.py`
(0.4s).

1. **Symbolic identity, derived independently of note 16's own
   presentation:** for `A0=(u-a)^3(u-p)(u-q)(u-r)`, direct sympy
   differentiation confirms `A0'(p)=(p-a)^3(p-q)(p-r)`, and the analogous
   expressions at `q,r`, by expanding `A0` and differentiating rather than
   quoting the product-rule shortcut used in the note.
2. **Numeric non-vanishing:** at six random rational pairwise-distinct
   instances of `(a,p,q,r)`, `F(0,p),F(0,q),F(0,r)` are all nonzero,
   confirming the "unit in the local ring" claim concretely (e.g. one
   instance gave `(324,-6500,-1053/32)`, all nonzero).
3. **Budget arithmetic:** `14+0+0+0=14<24`, re-derived directly from the
   imported values.

This is a genuinely elementary bridge (product of nonzero linear factors at
pairwise-distinct points is nonzero), so no CAS engine disagreement is
possible in principle; the value of an independent pass here is confirming
the note's formula is transcribed correctly and that no sign/index error
hides a wrong claim about *which* root's derivative vanishes.

## Hunt for omitted strata

None found. The only three simple roots `p,q,r` are exhaustively covered
(the fourth root `a` is the triple root, handled by the imported bundle);
`A0` has exactly four roots by construction (`3+1+1+1=6`, matching the
degree-six opposite face), so no root position is left unaccounted for. No
illegal division: `F(0,p)` is a *product* of nonzero factors under the
stated pairwise-distinctness hypothesis, not a quotient.

## Verdict

**PASS.** First bad bridge: none.

## Comparison with the Luna Max review (note 18)

Full agreement. Note 18 already states the identity is "exact...no source
translation or genericity assumption is used"; this review confirms that by
an independent expansion and by numeric witnesses rather than accepting the
note's own product-rule presentation at face value. No disagreement found.
Note 18 also separately replays the R27 budget checker; this review takes
the `24`-unit budget as an imported CONDITIONAL constant (see below) rather
than re-auditing `R27_Q3_SMALLEST_POLAR_BUDGET` itself, which is out of this
review's assigned scope.

## Exact scope

Closes only the fixed normalized packet-13 `q=3, ell=0, r=2` cell,
opposite-face partition `[3,1,1,1]`. Depends on
`R29_Q3_TRIPLE_ROOT_LOCAL_BUNDLE` (reviewed separately, see the companion
Sonnet review in this folder) and on `R27_Q3_SMALLEST_POLAR_BUDGET`, whose
24-unit budget is an inherited **CONDITIONAL** result — it holds only after
the stated zeroth-row/source normalization and the packet-13
normalization-bridge hypothesis are granted
(`research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md`).
This review did not re-audit that upstream conditionality; it enters here
only as the `24` constant against which `14` is compared. Does not close
`[3,3]`, `[3,2,1]`, other passports or source cells, `r>2`, `ell=1`, or
unrestricted JC2.

## Lean scope comparison

`JC2Formal/R29/TripleOneThreeAccounting.lean` formalizes exactly this
scope and no more. It proves, as genuine Lean theorems (not premises), the
residue-field identities `facePolynomial_derivative_eval_{p,q,r}` (matching
the exact product formulas checked above) and
`facePolynomial_derivative_{p,q,r}_ne_zero` under a `PairwiseDistinctRoots`
hypothesis structurally identical to this node's distinctness assumption,
plus `sourceF_at_{p,q,r}_isUnit` (the residue-ring unit statement) and
`tripleRootContribution_lt_oppositeBudget` (the `14<24` arithmetic). The
two numeric inputs `tripleRootContribution<=14` and `oppositeBudget=24` are
carried as `Packet` structure fields with an explicit docstring stating
"Neither field is replaced by an opaque theorem" — i.e. they are honestly
imported data, not axioms or hidden theorems, matching this node's own
`EXACT-COMPUTATION-SCOPED` status. The docstring also explicitly states the
file "does not formalize the local-ring lift or the strict-transform
intersection contribution" and "is not the R29 exclusion theorem" for a
full local ring/ideal argument — an honest, undersold rather than oversold
scope. No scope mismatch found between the Lean module and the research
node.
