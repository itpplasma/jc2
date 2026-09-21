# Adjacent-order trigonal source exclusion in every degree

21 September 2026. AUTHOR composition awaiting final dependency review.

## Exact claim

For every integer m>=1, no polynomial Keller map of generic degree mu>1
has complete reduced nonproper support an irreducible affine curve with
a polynomial parametrization of degrees (3,3m+2) and two distinct finite
unibranch points of types A_(2m) and A_(2m+2).

## Frozen inputs

The normal form is `codex-adjacent-trigonal-normal-form.md`, SHA256
`6c51d85304df5b66c65eeac1147c248c657241cb475ca1541292c6d62f54955d`.
Its independent normal-form review is
`luna-review-adjacent-trigonal-normal-form.md`, SHA256
`a80b9c418a480d1ae101072705da9ea9b005bbfd1d4e08e89a3d15dc0c90f238`.

The canonical singularity and real-corridor proof is
`sol-asymmetric-iterated-cubic-v2.md`, SHA256
`fb88d271a595488e04ab81712e3574fa515b0c8971122733584dc640ce805da3`.
Its separate independent review is required before promotion.

The source consumer is canonical C218, SHA256
`1796e56789aa29155d3d5b22b00514b0d67849ced0371803650ddc508578684a`,
with C219 review SHA256
`e20f0bb4348e7032461a99ef4037266d7d6899a17a415ee0adbd43c08c9d7af8`.
It imports the actual-Keller C201/C202 source interface, C31 local
retention and Euler, and C126 missing-branch separation at their reviewed
scopes. No abstract reconstructed source is substituted.

## Proof and real-structure adapter

The normal-form theorem supplies an actual polynomial automorphism of
the complex target, taking the complete divisor to (p,Q_m), where

    p=t^3/3-t^2/2,
    Q_0=(t-1)^2,
    Q_(j+1)(t)=integral_0^t p'(z)Q_j(z) dz.

These displayed polynomials have rational real coefficients. This is the
required real-structure adapter: the original complex curve need not be
real in its original coordinates. Postcompose the original Keller map
with this polynomial target automorphism. Its original A2 source and
generic degree are unchanged, its Jacobian is multiplied by a nonzero
constant, and its complete nonproper divisor is carried by equality to
the displayed real curve.

The canonical-geometry theorem proves finite birationality, exactly the
two stated unibranch singularities without extra endpoint preimages,
ordinary nodes everywhere else, and no node preimage in (0,1). C218
therefore applies to this actual transformed target and original source.

Writing N for the number of nodes, it gives jointly generating endpoint
groups and one common retained test R of cardinality d. Transitivity for
mu>1 makes the two endpoint fixed subsets of R disjoint, so n0+n1<=d.
The original-source Euler identity, including all N nodes, gives

    1=N*mu-(1+2*N)*d+n0+n1+N*(2*d-mu)=n0+n1-d.

The two statements contradict one another. The value N=m is proved by
the geometric input but is not needed for this cancellation.

## Boundary

This is a second unbounded-degree template, including (3,5) A2+A4,
(3,8) A4+A6 and all higher adjacent-order pairs. It does not exclude
(3,8) A2+A8 or any arbitrary asymmetric configuration. Additional
nonproper components, special nonprimitive infinity and unrestricted
JC2 remain outside its scope. A final review must close both frozen
geometry inputs and their faithful use in C218 before promotion.
