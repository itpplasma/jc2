# Cross-model independent review (Sonnet) — R29_Q3_TRIPLE_TWO_ONE_SIMPLE_G9_FILTER

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

## Frozen inputs

Research repo base: `ec8c284addd7da48d581ecaacb6b23cdc4fe6095` (main, rebased).

```text
28-triple-two-one-simple-zero-g9-filter.md
  b706b78f3f015d08757a86d113fc77bf1d1b2eaf32e044a97e5561026d9c3ca7
29-triple-two-one-simple-zero-g9-luna-review.md
  205598b23879bb23b4d974e5820ddc2fc3d88ecd8ce235447fa6adbf062ec03c
check_triple_root_3_2_1_simple_zero_g9_filter.py
  8956442372fbce5327caf13ca4ea653bc27d41c9bf8110db1c24940d8c65e043
```

## Replay

`timeout 300 python3 check_triple_root_3_2_1_simple_zero_g9_filter.py` →
PASS (exit 0), reproduced directly in this session.

## Independent derivation

Script: `review_20260919_sonnet_triple_two_one_simple_g9_filter.py`
(run with `sage <file>`).

**Next contact coefficient (`g9`).** On the `H5=0` branch, at two random
rational instances, `g9` (cleared by `2048h^31q^13`) was confirmed
**cubic in `C2`** by exact third finite difference, with leading
coefficient exactly `-1280h^15m^2q^7*(4bhq+7hm-21mq)`, matching the note
and `../jc2-formal`'s `exceptionalP9LeadingCoefficient` (including the
pivot factor) exactly.

**Resultant / gcd claim.** `Res_C2(P6,P9)` (`P6` quadratic, `P9` cubic,
both reconstructed by exact Lagrange interpolation and cleared by their
stated denominators) was computed with Sage's own `resultant()` — a
different codebase from the checker's sympy computation. At three random
rational points constrained to `J5=0` (parametrized exactly, `J5` being
linear in `b`), the resultant is confirmed **nonzero** at all three,
matching the content of "`gcd(R69,J5)=1`" up to the manifestly-nonzero
prefactor `102400h^30q^14m^2`. As with the `g8`-filter node, this is
instance/spot evidence for the coprimality claim (`R69` has 102 degree,
2073 terms in five variables and was not independently reconstructed in
closed form), not a full symbolic Groebner/saturation proof.

## Verdict

**PASS**, with the instance-evidence scope for the resultant/gcd claim
stated explicitly. The `g9` cubic leading-coefficient claim (including its
own pivot factor) is confirmed exactly at random instances; the
`gcd(R69,J5)=1` claim is confirmed at three random points on `J5=0` and
not contradicted.

## Comparison with the Luna review

Agreement with the Luna review's framing that the `g9` layer "removes
another common hypersurface factor but does not make the remaining ideal
unit," and that "the `P6,P7,P8,P9` simultaneous zero problem and all later
contacts remain open." No disagreement on the mathematics. This review
adds the independent resultant reconstruction and random-point coprimality
witness, which the Luna review did not itself perform by an independent
method.

## Lean scope comparison

`../jc2-formal/JC2Formal/R29/TripleTwoOneG9Filter.lean`
(head `f5ecf0e90300ba66ebdef8fe0d15dd5a231f524e`) records
`exceptionalP9Fingerprint` (degree 3, 4 terms), the exact denominator
`2048h^31q^13`, the exact `exceptionalP9Pivot=4bhq+7hm-21mq` and
`exceptionalP9LeadingCoefficient=-1280h^15m^2q^7*exceptionalP9Pivot` (with
its own separate pivot-nonvanishing hypothesis, matching the note), and
the `genericQ9Fingerprint`/`exceptionalResultantResidualFingerprint`
metadata (degree/term/variable-degree data only, no resultant or gcd
theorem, exactly as its docstring states). The Lean leading coefficient
matches this review's independent recomputation exactly. No scope
mismatch: Lean's proved content (degree data and the two pivot-nonvanishing
theorems) is a proper strict subset of the note's claims, and both agree
where they overlap.

## Exact scope

Fixed packet-13 `q=3, ell=0, r=2` cell, `[3,2,1]` partition, simple-zero
chart, contacts through `g9` only. Not a local-contact cap or a partition
closure; the `P6,...,P9` simultaneous zero problem and all later contacts
remain open. Does not address other partitions, other source cells,
`r>2`, `ell=1`, the immersed endpoint, or unrestricted JC2. The 24-unit
polar budget remains a CONDITIONAL inherited assumption
(`R27_Q3_SMALLEST_POLAR_BUDGET`).
