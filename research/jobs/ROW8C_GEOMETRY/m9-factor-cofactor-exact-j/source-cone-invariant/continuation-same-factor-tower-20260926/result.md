# Same-factor exact-J tower and the marked divisor ledger

26 September 2026. **SCOPED NO-GO / PRECISE BLOCK.** For one actual squarefree factorization
\[
G=Q^2-P(P+1)^2=h_aC_a,
\]
the complete exact-J coefficient tower gives the global identity
\[
dG\wedge dP=-2Q\,dx\wedge dy.
\]
Reducing this same identity modulo \(h_a\) gives
\[
C_a\,dh_a\wedge dP=-2Q\,dx\wedge dy\quad (\bmod h_a).
\]
This is the already reviewed factor-gradient/conormal identity, not an additional coefficient constraint on the marked root table. No new double-root assignment, seven-root grouping restriction, or source-global divisor bound follows from the supplied evidence.

## What the full tower contributes

Coefficientwise expansion of \(J(P,Q)=1\) is exactly the polynomial identity above after differentiating \(G\); it is not a second equation independent of the same \(P,Q\). Applying the product rule to the fixed factorization and then restricting to \(h_a=0\) yields the displayed factor identity. At the generic point, squarefreeness makes \(C_a\) a unit, and exact-J makes the conormal determinant nonzero. Thus the induced map of the normalization of \(h_a=0\) to the smooth locus of the target cubic is generically unramified. This is the factor-local content already established in `continuation-factor-conormal-20260926/factor_identity_followup.md`.

At the marked charts, taking leading terms of this same identity gives the reviewed product equations for the same factor and cofactor, including `H_i(h_a)H_i(C_a)=G_i` and `nu_i(C_a)=-nu_i(h_a)`. The local marked derivative calculation in `geometry-scope/intersection-consumer/intersection-luna-check-20260926/result.md` likewise cancels the factor valuation and fixes only the normalized derivative's marked order. These are compatible views of the same product-rule identity. The full tower has not supplied a transport map that identifies a marked chart place with a specified place of the normalization of this actual `h_a`, or that evaluates the conormal divisor there.

## Comparison with the pencil-sections ledger

The corrected pencil packet `research/lane-depth/ROW8C_GEOMETRY/m9-all-source-obstruction/pencil-sections/repair-20260925/result.md` fixes, for each actual prime B over the target cubic, the map `h_B=phi o qbar_B`, its full pole divisor `4 qbar_B^*[infinity]`, and the marked local index-three data. It keeps retained-prime genus and remaining ramification open; genus-zero RH applies only to missing primes. Its curve-level identities permit arbitrary degree and do not determine the seven-root partition or the double-root place.

The factor-gradient identity supplies no missing term in that ledger: its restriction lives on `h_a=0`, whereas the pencil ledger needs actual normalization-place data, including all other finite places and every place over infinity, for the same source prime. The already known marked orders and pole divisor cannot be combined into a new bound without that divisor comparison. No status-insensitive rationality or RH bound is used here.

## Exact missing bridge and next discriminator

The missing implication is a source-valid divisor comparison for the conormal section defined by `C_a dh_a wedge dP` on the normalization of the actual factor `h_a=0`: identify the marked valuation places (including the double-root mark), compute the orders of this section and its complementary factors at every finite and added infinity place, and prove that the resulting divisor degree constrains the same `qbar_B` map or the seven-root grouping. The present packet gives generic nonvanishing and chart initial products, but no such place-identification/divisor formula. Finite-jet lifts and abstract rational-map controls do not decide this bridge because neither carries the global exact-J source and this same factor/cofactor.

**Disposition:** no additional factor/cofactor invariant found; the requested next test is blocked precisely at transport of the generic conormal identity to the complete marked-plus-infinity divisor on one actual factor normalization. Scope is `ROW8C_GEOM_CONSUMPTION`; no m=9 or JC2 exclusion follows. Fresh independent review is required before any decisive promotion.
