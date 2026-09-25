# Independent review: same-factor restriction test

25 September 2026. **VERDICT: PASS WITH SCOPE.** The factorization and signed initial-term equations follow under both fixed substitutions. The scoped no-go is valid as a statement about what the frozen identities establish; it does not assert that paired initial forms of one source polynomial are mathematically independent.

## Freeze and patch audit

Reviewed `result.md` (SHA-256 `15794eb5576fa221865fadd223ad26ebc842467fd4d3ec829fb5a8fc9f8ee879`) against base commit `7780bc1ca9b4e31a2990592e04a98e46a3de68cf` (tree `60643d575971220857f9c185f88a35cc4e20b166`). The candidate patch SHA-256 `f55022e97e6ac5ab248b77035ab3097111339c42ef80eb3cfbb006ec2d2d2af44` matches the freeze and its added content matches `result.md`. The freeze SHA-256 is `8d54285959acb52b53637e51b5f076a3cecfe326bb232b43d9854f964b37c338`. All three listed input hashes match their files.

## Mathematical audit

The exact-J squarefreeness input applies to this same (G=Q^2-P(P+1)^2), so (G=c\prod h_j) has each irreducible source factor once. Under either substitution, the Laurent expansion is multiplicative, with valuation ν_i additive. The nonzero boundary restriction makes ν_i(G)=0, hence \(\sum_j\nu_i(h_j)=0\).

Direct substitution of the two frozen boundary maps gives
\[
G_0(w_0)=-\tfrac7{16}w_0^2(8w_0^2+1),\qquad
G_1(w_1)=-\tfrac1{16}(56w_1^4+119w_1^2+64).
\]
Thus multiplying the leading coefficients gives exactly \(c\prod_jH_{i,j}=G_i\) in each chart; the scalar is retained. Since the initial coefficients are nonzero polynomials in the chart parameter, the first identity also gives \(\sum_j\operatorname{ord}_{w_0=0}H_{0,j}=2\). For (G=fK), additivity gives \(\nu_i(f)+\nu_i(K)=0\) and multiplicativity gives \(H_i(f)H_i(K)=G_i\), including the scalar in (K). No sign or unit error found.

The same source factor (h_j(x,y)) defines both initial coefficients, but the displayed factorization equations are marginal, columnwise product identities. They do not say which factor of (G_0) pairs with which factor of (G_1), nor assign the order-two root to an individual source factor. A relation may follow from the source polynomial's support and cancellations under the two substitutions; the result correctly identifies that as missing input and does not claim such relations are impossible. The conclusion is therefore a scoped no-go from the listed identities, not a proof that no source-valid selector exists. No root-partition restriction or (m=9)/JC2 conclusion is obtained.

No correction is required.
