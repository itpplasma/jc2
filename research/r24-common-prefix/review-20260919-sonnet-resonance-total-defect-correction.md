# Working review: R24_RESONANCE_TOTAL_DEFECT_CORRECTION

Model: Claude Sonnet (claude-sonnet-5), 2026-09-19. Cross-model independent
review; the Luna Max review is recorded separately in the node's `review`
field. Policy: working review recorded per node, not the final independent
review publication gate.

## Frozen inputs

Branch `task/review-r24-leakage-sonnet-20260919`, base commit
`487014800e3b27c5afc04bff05a3b4a8efaeba83` (origin/main).

```
sha256  f786a2cafd2ded94f6a8042e8297d3110321f80c368d900dcb2e9ed27c03e11e  research/r24-common-prefix/06-resonance-total-class-correction.md
sha256  8248cf33bfe61c063a534f0c649639e9c4cd230ae459763d9e9add00cede691d  research/r24-common-prefix/check_resonance_total_class.py
sha256  00d66670368856f13243fa2cfd1284d8708bd6cf0f1b34528e500f5ce907b6ae  docs/route-ledger.md
```

Also read `research/r24-common-prefix/05-degenerate-cusp-resonance-trap.md`
(the "packet 05" this node explicitly corrects) to identify precisely what
`h(omega)` denotes (the row-1 leakage scalar `h_1` evaluated at the simple
root `omega` of `g`, per packet 05 section 2) before constructing an
independent second instance.

## 1. Search for existing reviews

`grep -ril` for the node id, "resonance-total-class-correction", and
"resonance-total-defect" over `research/` and `docs/` found no prior review
file. First review of this node.

## 2. Replay

```
timeout 300 python3 check_resonance_total_class.py
```
Result: **PASS**, exit 0 ("PASS total-residual falsifier: old=-2,
increment=+2, total=0").

## 3. Independent derivation

Script: `review_20260919_sonnet_resonance-total-defect-correction.py` (this
folder). The note's checker tests the corrected formula
`Theta_n(omega)=E_n(omega)+h(omega)((E_{n-1}/g)'(omega))/n` on exactly one
literal native instance (repair monomial `S=x^4H`, landing at `n=4`,
`R=8W^2`, `rho=8`). Independently:

- **(F1)** Recomputed that same instance from an independently-written
  `defect()` routine (own Jacobian/substitution code, not copied), matching
  the checker's numbers exactly (`R=8W^2`, `rho=8`, predicted `Theta_4(0)=0`,
  matches `Qp`'s actual row-4 defect `0`).
- **(F2)** A genuinely **second** literal native instance: searched several
  candidate repair monomials by direct computation (not by guessing a
  number to match) and found `S=x^3H` lands the first nonzero old residual
  at row 2 with `ord_0(R)=2` exactly (`R=6W^2`), the hypothesis packet 05
  needs. This gives `n=3`, `rho=((R/g)')(0)=6`, old row-3 defect `E_3(0)=-2`,
  predicted `Theta_3(0)=E_3(0)+h(0).rho/n=-2+1.6/3=0`, matching `Qp`'s actual
  row-3 defect (`0`), independently confirming the corrected formula on
  different data (different monomial, different row, different `R`,
  different `rho`). Note honestly: the old defect (`-2`) and the final
  increment (`+2`) happen to coincide numerically with instance F1's values
  because `rho/n=6/3=8/4=2` for both — a coincidence of this specific
  `(P,Qp)` pair, not a weakness of the check (the intermediate quantities
  `R`, `rho`, `n`, and the monomial are all genuinely different).
- **(F3)** Re-derived, directly from the recurrence `D_k` (not assumed from
  the note), the elementary fact underlying packet 05's difference formula
  `(1)`: a change confined to row `n` alone leaves `D_k` untouched for
  `k<n-1` and changes `D_{n-1}` by exactly `n.L(deltaA_n,deltaB_n)` —
  verified symbolically for abstract rows at `n=3`.

Run:
```
python3 review_20260919_sonnet_resonance-total-defect-correction.py
```
Result: 8/8 PASS (exit 0).

## 4. Scope hunt

- **Omitted strata**: the formula is stated (and tested, both by the note
  and here) only at a **simple** root `omega` of `g`; the note does not
  extend it to higher-order roots — `R24_MULTIPLE_ROOT_LEAKAGE_JET_FILTER`
  is the separate node for that case, correctly left out of scope here.
- **Quantifier drift**: none found; the note's boundary field ("This
  repairs the universal consumer only... does not exclude a nonzero
  residual class") matches what is actually shown (a repair mechanism, not
  an exclusion theorem).
- **Illegal division**: `(R/g)'` requires `g | R` at `omega` to leading
  order implicitly via `ord_omega R>=2` (from packet 05); both F1 and F2
  satisfy this by direct computation (`R.subs(W,0)==0` and
  `diff(R,W).subs(W,0)==0`, checked explicitly, not assumed).
- **Scope mismatch**: the note explicitly states this does not alter "the
  independent fixed-rectangle row-11 theorem" nor exclude a nonzero residual
  class — both statements are consistent with what F1-F3 show (a repair
  bookkeeping identity, not an exclusion).
- One honest limitation of this review: both concrete instances use the
  *same* underlying pair `(P,Qp)` from packet 06 (only the repair monomial
  differs), so this is "two data points from one native family," not two
  unrelated native families. Constructing a wholly independent second
  native `(P,Q)` pair with its own genus/root structure was judged out of
  proportion to this node's scope (it would duplicate the much heavier
  `R24_GLOBAL_POLYNOMIAL_APPROXIMATE_ROOT` construction) and is reported
  here rather than silently assumed away.

## 5. Downstream consumers

`grep depends_on docs/proof-graph.yaml`: consumed by
`R24_NATIVE_ARBITRARY_DEPTH_SATURATION` (AUTHOR-PROOF) and
`R27_NATIVE_LEAKAGE_CHAIN_CLOSURE` (OPEN).

## Verdict

**PASS.** The corrected total-defect formula replays and independently
re-derives correctly on a second, genuinely different literal native
repair, and the elementary difference-formula fact it rests on is re-derived
directly from the recurrence. No wording repair needed.

## Exact scope

Established: the corrected formula `Theta_n(omega)=E_n(omega)+h(omega)
((E_{n-1}/g)'(omega))/n` at a simple root, on two literal native repairs of
the same `(P,Qp)` pair, plus the general difference-formula mechanics
`(1)`. Not established: a second native family independent of `(P,Qp)`;
behavior at non-simple roots (separate node); whether every leakage class
eventually produces a resonant defect (explicitly the open question the
note's own section 5 states).
