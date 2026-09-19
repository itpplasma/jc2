# Cross-model independent review — R29_Q3_TRIPLE_TWO_ONE_SIMPLE_G10_CHECKPOINT

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r29-local-repeated-root-polar/31-triple-two-one-simple-zero-g10-checkpoint.md
  sha256: 477ac31f9055b790445aeb52287f8ceb1847472d1a0ae4dd6bf0d1151e1a124b
research/r29-local-repeated-root-polar/check_triple_root_3_2_1_simple_zero_g10_checkpoint.py
  sha256: 58afb65e86f813dcb092dcbd80cc689c59915e8fd189358cf6560d501dcc6522
```

Both match the Luna review's frozen digests exactly; no drift.

## Replay

`timeout 300 python3 check_triple_root_3_2_1_simple_zero_g10_checkpoint.py`
→ **PASS** in 1m43s, output identical to the recorded transcript
(`H5!=0: Q10` degree/terms `92 5593`; `H5=0: P6..P10` degrees `(2,2,3,3,4)`;
`P10` leading coefficient `-3072*h**20*m**2*q**10`).

**Important scope note before the independent derivation:** unlike the
other three filter nodes in this batch, this node makes **no coprimality or
common-zero claim at all**. It is a pure fingerprint checkpoint on the
generic `H5!=0` branch (`Q10`) and a coefficient staircase on the
exceptional `H5=0` branch (`P6..P10`), and the note explicitly disclaims
any resultant/saturation conclusion: "An exact symbolic attempt at
`Res_C2(P6,P10)` did not finish within the bounded exploratory run
(approximately one minute) and was stopped." There is therefore nothing to
"verify emptiness" for in this specific node — the appropriate independent
check is fingerprint recomputation plus an attempt at the resultant the
note itself left undone.

## Independent derivation (`review_20260919_sonnet_triple_two_one_g10_checkpoint.py`)

**1. Independent branch reconstruction.** Rebuilt the complementary-
allocation (`m!=b*h`) branch through `g10` via an order-by-order `sp.solve`
Newton recursion (not the checker's convolution helper), independently
re-deriving the `C2` pivot at each of 2 random rational legal instances,
and confirmed the resulting numeric `g10` matches the checker's own `Q10`/
content/monomial-factor extraction algebra exactly (2/2 matches).

**2. The `Res_C2(P6,P10)` attempt, retried with a different engine.**
Extracted the checker's own `exceptional[6]`, `exceptional[10]` (the
literal `P6`, `P10` on the `H5=0` branch) and computed `Res_C2(P6,P10)`
directly in **SageMath** rather than SymPy. Result:

```text
Res_C2(P6,P10) computed in 0.03s
  = 589824 * m^2 * q^18 * h^40 * R127
```

where `R127` is irreducible, total degree 127, with 3903 terms. **This
finding is worth flagging to the coordinator as adjacent, non-blocking
information**: the note's "did not finish (approximately one minute)" is
an accurate report of what was actually tried, but it should not be read as
evidence that this resultant is intrinsically hard — a different
implementation (Sage's Singular/FLINT multivariate resultant) computes it
in a fraction of a second on the identical `P6`, `P10`. Moreover, `R127`
(degree 127, 3903 terms) is **exactly** the fingerprint of `S610`, the
residual computed by the sibling node
`R29_Q3_TRIPLE_TWO_ONE_SIMPLE_H5_G10_FILTER` via a division-and-norm route
instead of a raw resultant (see that node's review, which independently
confirms `Res_C2(P6,P10) = 144*a6^3*h^10*q^6/m^4 * S610` exactly). In other
words, the project's own later note already supersedes this checkpoint's
abandoned resultant attempt via a smarter (and, as it turns out, also fast)
construction; I did not find that this checkpoint node itself needs any
repair, since it never claims the resultant result. I am reporting this
as useful context rather than acting on it, per "make the smallest complete
change" — the resultant computation is not part of this node's own claims.

## Verdict: PASS

The checkpoint's own claims (fingerprints, leading coefficients, denominator
identities, and the explicit non-claim about `Res_C2(P6,P10)`) are all
confirmed. No omitted chart, illegal division, or unsupported bridge found
beyond what the note already states as open (the shared allocation, the
`H5=0` ideal `J5=P6=...=P10=0`, and all contacts after `g10`).

## Exact scope

Unchanged: fixed packet-13 `q=3, ell=0, r=2` `[3,2,1]` cell, complementary
`m!=b*h` allocation, through `g10`. No local cap or `[3,2,1]` closure
claimed. The inherited 24-unit opposite-face polar budget
(`R27_Q3_SMALLEST_POLAR_BUDGET`, **CONDITIONAL**) is a listed dependency
but does not enter this node's own fingerprint/staircase algebra; the
triple-root contribution `I_a=2` quoted at the end of the note is imported
from the reviewed local bundle, not re-derived here.

## Comparison with the Luna review

No disagreement. Luna independently rebuilt the branch through `g10` with a
separate no-factor coefficient recurrence and confirmed the same
fingerprints, leading coefficients, and legal-division audit, without
attempting the resultant. My review adds the resultant retry (finding it
tractable in Sage) as extra, non-blocking information not covered by either
the note or the Luna review; this does not change the PASS verdict of
either review, since neither claims the resultant result.

## Lean scope comparison

Not directly formalized among the two files named for this review batch.
No scope comparison issue arises here.
