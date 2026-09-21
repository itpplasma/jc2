# All-parameter balanced trigonal source exclusion

21 September 2026. AUTHOR composition, awaiting dependency and fresh final review.

## Exact theorem

For every integer k>=1, an irreducible plane curve admitting a polynomial
parametrization of degrees (3,3k+1) with two distinct finite unibranch
A_(2k) singularities cannot be the COMPLETE nonproper divisor of a
polynomial Keller map of generic degree mu>1.

This excludes an infinite parameter family, not all trigonal curves or JC2.
It does not claim the assertion for one component of a larger divisor.

## Frozen proof inputs

1. `codex-balanced-trigonal-normal-form.md`, SHA256
   `4ca6e5c25f3a243cb3bca9bfe6e9400cd346ccf208354a2817e75ebd8bf39fc8`.
2. `sol-iterated-cubic-node-theorem.md`, SHA256
   `431ee9863a9e571b23f23ef9ad768a9d8a627f8e2e6dd5a3bf13bfdd8f9cedb3`.
3. `sol-real-trigonal-corridor.md`, SHA256
   `1796e56789aa29155d3d5b22b00514b0d67849ced0371803650ddc508578684a`;
   independent review `luna-review-real-trigonal-corridor.md`, SHA256
   `e20f0bb4348e7032461a99ef4037266d7d6899a17a415ee0adbd43c08c9d7af8`.
4. Canonical C201/C202 actual-Keller-source interface, C31 local source
   Euler and retained transport, and C126 actual-node branch separation,
   at the exact reviewed scopes imported by input 3.

The first two inputs require their own independent review; the presence of
this composition is not a promotion of them.

## Proof

Assume such a Keller map exists. Input 1 gives a polynomial target
automorphism taking its complete nonproper divisor to the curve (p,F_k),
where p=t^3/3-t^2/2 and F_k is the real rational-coefficient iterated
integral in inputs 1--2. Postcomposition preserves constant nonzero
Jacobian, generic degree, and the original affine plane source. Since the
target automorphism is proper, the new complete nonproper set is exactly
the image of the old one.

Input 2 proves that this polynomial parametrization is finite birational,
its two critical image points are unibranch A_(2k) with no additional
preimages, and all other finite singularities are ordinary nodes.
Input 1 proves that none of those nodes has a normalization preimage in
(0,1). All hypotheses of input 3 are therefore satisfied on this SAME
transformed target and the SAME original Keller source.

For clarity the terminal numerical contradiction is independent of the
node count. If N denotes that count and d the retained degree along the
irreducible smooth divisor, the actual source identity is

    1 = N*mu -(1+2N)*d + n_0+n_1 + N*(2d-mu)
      = n_0+n_1-d.

The real corridor supplies jointly generating endpoint groups K_0,K_1
and a common actual retained test R_B of cardinality d. Their retained
fixed subsets are disjoint because the complement action is transitive
of degree mu>1. Hence n_0+n_1<=d, a contradiction.

## Coverage and non-claims

All k>=1 are covered without enumerating degrees, groups or finite actions.
The normal-form step also covers arbitrary complex coefficients in the
specified two-cusp stratum; reality is obtained by a lawful polynomial
target automorphism, not imposed as an extra original-source hypothesis.
The exact number N=k is available from input 2 but is unnecessary in the
Euler cancellation. No complex-wiring extension of input 3 is used.

Higher asymmetric cusp orders, additional nonordinary singularities,
nonprimitive infinity and reducible nongraph configurations remain outside
this theorem. Universal source-labelled incompatibility remains OPEN.
