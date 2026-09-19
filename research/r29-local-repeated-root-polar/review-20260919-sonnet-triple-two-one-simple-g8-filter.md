# Cross-model independent review (Sonnet) — R29_Q3_TRIPLE_TWO_ONE_SIMPLE_G8_FILTER

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

## Frozen inputs

Research repo base: `ec8c284addd7da48d581ecaacb6b23cdc4fe6095` (main, rebased).

```text
26-triple-two-one-simple-zero-g8-filter.md
  a8b7e84318ee330aab41156efdc2bdf4e06d213ecc6bce645ebbb8a53b40aad9
27-triple-two-one-simple-zero-g8-luna-review.md
  a9fda35a7769360eab85b4357180dedd38e59a5c587a69c5db254c2405574c6b
check_triple_root_3_2_1_simple_zero_g8_filter.py
  0983e66ea062af8e2ced3ad2dd17db06199918efefe80b1e7a7d37bfbdc1cc39
```

Note the collision: `26-triple-two-one-simple-zero-g8-filter.md` (this
node's note) shares its numeric prefix with
`26-triple-two-one-simple-zero-later-filter-luna-review.md` (the previous
node's Luna review). Both filenames are frozen exactly as they appear on
main; this is a pre-existing note-numbering quirk, not something this
review introduces or should silently rename.

## Replay

`timeout 300 python3 check_triple_root_3_2_1_simple_zero_g8_filter.py` →
PASS (exit 0), reproduced directly in this session.

## Independent derivation

Script: `review_20260919_sonnet_triple_two_one_simple_g8_filter.py`
(run with `sage <file>`).

**Next contact coefficient (`g8`).** On the `H5=0` branch, at two random
rational instances, `g8` (cleared by `256h^27q^11`) was confirmed
**cubic in `C2`** by exact third finite difference, with leading
coefficient exactly `-256h^15m^2q^7`, matching the note and matching
`../jc2-formal`'s `exceptionalP8LeadingCoefficient`.

**Resultant / gcd claim.** `Res_C2(P6,P7)` (the two cleared quadratics)
was reconstructed by exact Lagrange interpolation of `g6,g7` at `C2=0,1,2`
(then rescaled by `32h^19q^7`, `64h^23q^9`) and Sage's own `resultant()` —
a different codebase from the checker's sympy computation. At three random
rational points constrained to `J5=0` (`J5` is linear in `b`, so this
locus is parametrized exactly: `b=-[J5|_{b=0}]/(8h^15q^5)`), the resultant
is confirmed **nonzero** at all three — exactly the content of
"`gcd(R67,J5)=1`" up to the manifestly-nonzero-on-the-legal-locus
prefactor `576h^21m^3q^10`. Additionally, at one further generic instance
with `h` kept as a genuine ring indeterminate (`c,q,m,b` concrete,
*not* constrained to `J5=0`, since this check is only about the prefactor
power, not the coprimality-with-`J5` claim), the `h`-adic valuation of
`Res_C2(P6,P7)` was computed exactly and equals **21**, matching the
claimed `h^21` prefactor exactly (not more, not less).

This is instance/spot evidence for the coprimality claim, not a full
symbolic Groebner/saturation proof: `R67` itself (68 degree, 284 terms in
5 variables) was not independently reconstructed in closed form, unlike
the exceptional-double-zero node's `l8,l9,Q` (which are small enough for a
full independent Groebner/saturation certificate; see that node's
review). Three random points avoiding a proper hypersurface intersection
is meaningful evidence but is not the same strength of guarantee as an
exact Nullstellensatz-style certificate.

## Verdict

**PASS**, with the instance-evidence scope for the resultant/gcd claim
stated explicitly above. The `g8` leading-coefficient claim and the
`h^21` prefactor power are confirmed exactly (not merely at random
points); the `gcd(R67,J5)=1` claim is confirmed at three random points on
`J5=0` and not contradicted.

## Comparison with the Luna review

Agreement with the Luna review's framing: "gcd/resultant statements
remove common hypersurface factors but do not show that the simultaneous
zero set is empty. A true local bound still requires later contacts." No
disagreement on the mathematics. This review adds the independent
resultant reconstruction (different tool, different points) and the exact
`h^21`-valuation check, which the Luna review did not perform.

## Lean scope comparison

`../jc2-formal/JC2Formal/R29/TripleTwoOneG8Filter.lean`
(head `f5ecf0e90300ba66ebdef8fe0d15dd5a231f524e`) records
`exceptionalP6Degree/P7Degree/P8Degree` (`2,2,3`), the exact denominators
(`32h^19q^7`, `64h^23q^9`, `256h^27q^11`), and the leading coefficients
`exceptionalP6LeadingCoefficient=-16h^10m^2q^4`,
`exceptionalP7LeadingCoefficient=-24h^10m^2q^4*exceptionalP7Pivot`,
`exceptionalP8LeadingCoefficient=-256h^15m^2q^7` — all matching this
review's independent recomputation exactly, with `exceptionalP7Pivot`
correctly requiring its own separate nonvanishing hypothesis (matching the
note's "the g7 leading coefficient has its own explicit pivot factor").
The `H5!=0` branch's `Q6,Q7,Q8` fingerprints are recorded only as inert
`PolynomialFingerprint` metadata (no resultant, gcd, or cofactor theorem),
and the docstring says so explicitly. No scope mismatch: Lean claims
exactly what is proved, and its exact-arithmetic theorems match this
review's independent numbers.

## Exact scope

Fixed packet-13 `q=3, ell=0, r=2` cell, `[3,2,1]` partition, simple-zero
chart, contacts through `g8` only. Not a local bound or `[3,2,1]`
closure; the `P6,...,P9` simultaneous zero problem and later contacts
remain open. Does not address other partitions, other source cells,
`r>2`, `ell=1`, the immersed endpoint, or unrestricted JC2. The 24-unit
polar budget remains a CONDITIONAL inherited assumption
(`R27_Q3_SMALLEST_POLAR_BUDGET`).
