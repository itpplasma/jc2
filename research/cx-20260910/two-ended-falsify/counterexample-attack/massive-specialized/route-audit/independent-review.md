# Independent review of the two scoped lemmas

Subsequent correction: this review missed the overbroad sentence suggesting
automatic transfer of the remaining-factor interval to the Q side. The
finite-source norm and interpolation arguments survive; the Smith lower
bound requires a divisibility hypothesis that fails after swapping. See
../../../positive-continuation/critical/joint-critical.md. The hash below
records the original reviewed input, not the corrected current file.

Review base: `d813b92afc0f9b56055f10fe8e68be5798f02370`.
Reviewed file SHA-256:
`797900ba059567af4d4cc0bee62b237dc0a89e3b309fd60a553786ae067e230c`.

Verdict: **PASS within the stated scope.**

For Lemma A, the finite-source y-order makes `Q_y` a unit, giving
determinant valuation `(b-1)r`. Changing to the w-lattice preserves that
determinant, not the individual Smith exponents. Monic factorization and
quotienting the root-block identities justify both remainder bounds without
an integral product decomposition. The displayed `(6,6,9)` control checks.

For Lemma B, the bound `m+l-alpha*h <= m+n-1` is correct. Exactly `m+n`
distinct samples suffice when they share one parameter vector. The
separate-fiber control correctly leaves the unavoidable quadratic `D^-3`
coefficient.

No invalid inference was found. This review certifies the two scoped lemmas,
not a proof or refutation of JC2 and not the ranked strategic judgments in
`audit.md`.
