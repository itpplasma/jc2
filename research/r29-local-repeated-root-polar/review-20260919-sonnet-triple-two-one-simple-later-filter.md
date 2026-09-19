# Cross-model independent review (Sonnet) — R29_Q3_TRIPLE_TWO_ONE_SIMPLE_LATER_FILTER

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

## Frozen inputs

Research repo base: `ec8c284addd7da48d581ecaacb6b23cdc4fe6095` (main, rebased).

```text
25-triple-two-one-simple-zero-later-filter.md
  9580e8f72c86c2fe3da191ad1c6b2d5422309f6180787c319e85fec21825f18e
26-triple-two-one-simple-zero-later-filter-luna-review.md
  c358ae7b532d5c374fc68a2e54f9cd4c19dae5f94ad6c2a6eae2ea8dd5d7568a
check_triple_root_3_2_1_simple_zero_later_filter.py
  24a42a00089d75995a783c59b9575afb07bd402bba3104e1d336d0a248e28e27
```

## Replay

`timeout 300 python3 check_triple_root_3_2_1_simple_zero_later_filter.py`
→ PASS (exit 0), reproduced directly in this session.

## Independent derivation

Script: `review_20260919_sonnet_triple_two_one_simple_later_filter.py`
(run with `sage <file>`).

**H5!=0 branch.** At two random rational instances (generic `C1`, i.e. not
solved from `H5=0`), the raw numerators `M6,M7` of `g6,g7` after the
`g2=g3=0` (`C0,d0`-forced) substitution were confirmed **quadratic in
`C2`** by exact second finite difference, and their leading coefficients,
scaled by the checker's own denominators (`256h^19q^9` for `M6`,
`1024h^23q^11` for `M7`), match `-128h^10m^2q^6` and `768h^10mq^6*H7`
exactly.

**H5=0 branch.** At two further instances, with `C1` solved from `H5=0`
and `C0,d0` forced, `g6` (cleared by `32h^19q^7`) was confirmed quadratic
in `C2` with **both** displayed coefficients matching: leading
`-16h^10m^2q^4` and linear `16h^5q^2*L1`; `g7` (cleared by `64h^23q^9`)
matches its leading coefficient `-24h^10m^2q^4*(2bhq+3hm-9mq)`.

The full multivariate degree/term-count/gcd fingerprints of the cleared
`Q6,Q7` residuals on the `H5!=0` branch (up to 586 terms in six variables,
per the note) were **not** independently re-derived at full symbolic
generality: an earlier attempt to build the same Newton-Puiseux recursion
over a genuinely symbolic 8-variable Sage polynomial ring did not
terminate in reasonable time (it was abandoned after several minutes with
no output, in favour of the concrete-instance approach above, which is
fast and still catches sign/coefficient/exponent errors with high
confidence). This is a scope limitation of this review, stated honestly;
the checker's own sympy computation of those fingerprints was replayed
successfully above and is not independently contested.

## Verdict

**PASS**, with the scope limitation above stated explicitly. The
structural claims that materially matter for the [3,2,1] budget
bookkeeping (quadratic-in-`C2` shape and correct leading coefficients on
both branches, which fix where later contacts can still bite) are
independently confirmed; the large multivariate gcd=1 fingerprints for
`Q6,Q7` are replayed but not independently re-derived from scratch.

## Comparison with the Luna review

Agreement with the Luna review's acceptance of the `H5!=0`/`H5=0` pivot
split and its statement that this is "a finite filter only... not a
no-solution certificate." No disagreement on the mathematics reviewed
here. The Luna review is based on the full symbolic checker output
(including the `Q6,Q7` gcd=1 fingerprints this review did not
independently re-derive); this review adds independent confirmation of
the lower-order structural claims that the Luna review also relied on but
did not itself re-derive by a different method.

## Lean scope comparison

`../jc2-formal/JC2Formal/R29/TripleTwoOneLaterFilter.lean`
(head `f5ecf0e90300ba66ebdef8fe0d15dd5a231f524e`) formalizes `H5`, `K5`
(with `K5_eq` unfolding it to `16h^5mq^3*H5`), the fully explicit `R5_0`
(independently checked above), `g5`, the `H5!=0` pivot solvability
(`h5_ne_zero_c2_solution`), the `H5=0` branch's `C1` solution
(`exceptionalC1`, `H5_exceptionalC1_eq_zero`), `J5` and
`R5_0_exceptional_eq_four_q_sq_J5`, and the explicit `H5=0` quadratic `g6`
equation with `exceptionalG6_leading_coeff_ne_zero`. Its docstring
explicitly states it does **not** introduce the `Q6,Q7` cofactors or a
Bezout certificate, matching this review's own scope limitation and the
note's "not a no-solution certificate" framing exactly — no scope
mismatch. The `g7` quadratic data on `H5=0` and the `g8`/`g9` layers are
carried in the downstream `TripleTwoOneG8Filter.lean` /
`TripleTwoOneG9Filter.lean` files (see those nodes' reviews).

## Exact scope

Fixed packet-13 `q=3, ell=0, r=2` cell, `[3,2,1]` partition, simple-zero
chart, contacts through `g7` only. Not a `[3,2,1]` closure or a
no-solution certificate; the common zero locus of `Q6,Q7` (and of `P6,P7`
on `H5=0`) and all later contacts remain open. Does not address other
partitions, other source cells, `r>2`, `ell=1`, the immersed endpoint, or
unrestricted JC2. The 24-unit polar budget remains a CONDITIONAL
inherited assumption (`R27_Q3_SMALLEST_POLAR_BUDGET`).
