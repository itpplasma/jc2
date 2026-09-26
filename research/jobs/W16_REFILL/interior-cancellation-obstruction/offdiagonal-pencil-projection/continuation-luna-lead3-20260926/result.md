# Exceptional-pencil continuation: full coefficient system and remaining block

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Continuation of the
reviewed off-diagonal pencil on one unchanged polynomial pair. This result
records an exact full-array formulation and identifies why the actual
exceptional-root endpoint test remains open. It proves no Keller source
exclusion.

## Fixed source and complete equations

Fix `P,Q in C[c,y]`, with `P_c Q_y-P_y Q_c=kappa != 0`, and write

```text
P=sum_(i=0)^m A_i(c)y^i,       Q=sum_(j=0)^n B_j(c)y^j.
```
The ordered off-diagonal collision scheme is the full affine scheme
`D=V(p,q)`, where `p=(P(c,s)-P(c,t))/(s-t)` and similarly for `q`.
The Jacobian identity gives the polynomial inverse for `s-t` modulo
`(p,q)` recorded in the reviewed pencil result, so this formulation
retains the saturated scheme and all its multiplicities.

The *complete* coefficient equations imposed by the same Keller pair are

```text
C_l(c)=sum_(i+j=l+1) [j A_i'(c) B_j(c)-i A_i(c) B_j'(c)],
C_0=kappa,  C_l=0 for 1<=l<=m+n-1.                         (K)
```
These follow by collecting powers of `y` in the actual Jacobian. They
include every leading and lower coefficient; they are not a second-pair
control or a finite truncation. For common leading forms
`A_m=alpha*rho^m0`, `B_n=beta*rho^n0`, the exceptional set is exactly
`Sigma=V(rho)`. At a root `c0` where `ord(rho)=e`, the top coefficient
orders are `ord_c0(A_m)=m0 e` and `ord_c0(B_n)=n0 e`; the orders and
leading units of the lower `A_i,B_j` must be read from the same arrays.

## Exact endpoint discriminator over an actual root

Take any branch of the saturated projective closure above an actual
`c0 in Sigma`, with a local parameter `u`, `c-c0` of order `e'`, and
source coordinates having pole orders `r_s,r_t` (zero denotes a finite
coordinate). For each actual coefficient set
`nu_i=ord_c0(A_i)` and `mu_j=ord_c0(B_j)`, with order infinity for a
zero coefficient. The terms in `P(c,s)` have valuations
`e' nu_i-i r_s`; those in `P(c,t)` have valuations `e' nu_i-i r_t`;
for `Q` they are `e' mu_j-j r_s` and `e' mu_j-j r_t`. Equality of the
full polynomial values requires equality of the resulting Puiseux series,
not merely equality of their minimum valuations. Thus an endpoint test
must use the actual lower coefficients, cancellations among terms tied
at the minimum, and subsequent terms after each such cancellation.

This includes all projective directions: `r_s>r_t` and `r_t>r_s` give
the two one-sided endpoints; equal positive pole orders retain the actual
leading ratio and its later cancellation terms; a finite coordinate is
also retained by setting its pole order to zero. Applying this simultaneously
to P and Q retains both target coordinates, every branch, and branches
whose leading ratio is a root of unity. Away from Sigma the stable-degree
argument in the frozen result already forces simultaneous escape and
`lambda in mu_gcd(m,n)\{1}`. That argument does not extend over Sigma:
the vanishing of `A_m,B_n` changes the minimum-valuation terms.

System (K), together with the local valuation equalities, is a precise
all-array formulation of the remaining saturated endpoint problem. The
available differentiated exceptional row gives restrictions on
`A_(m-1),B_(n-1)` in its stated asymmetric simple-order cases, but it does
not determine the other `nu_i,mu_j`, exclude tied-term cancellation, or
settle the endpoint branches. I found no consequence of (K) that rules
out all those branches for arbitrary actual `P,Q`. Hence the exact block
is: prove from the full same-pair system (K) that the saturated closure
has no endpoint over every root of `rho`, or exhibit a source-derived
branch satisfying (K) and all endpoint equations. The first falsifier for
a proposed universal endpoint exclusion is a branch at an actual root
with a lower coefficient cancelling the nominal top term; omitting that
coefficient, using only the generic root-of-unity condition, or using a
raw unsaturated projective closure does not test the claim.

The frozen degree-drop control remains a hostile test for a scalar norm
shortcut, not a source counterexample: its displayed Jacobian is
nonconstant, so it fails `kappa != 0`. The stable-degree escaping control
also has nonconstant Jacobian. Neither supplies the exceptional branch
required to falsify (K), and neither has been transferred to the original
Keller pair. Conversely, generic immersion or an empty finite collision
search proves no fibre empty.

## Exact downstream contribution

For `W16_SCOPE_ASSEMBLY`, this pins the pencil branch to a conditional
source-exclusion task: if the same-pair equations prove no generic pole
and no saturated endpoint over Sigma, the collision map is proper. Even
then, the frozen finite-free argument permits a positive even collision
length; a genuinely empty fibre is still needed for the same-source
injective-line consumer. The current work supplies neither properness nor
that empty fibre, so it does not close this consumer.

For `W16_INTEGRALITY`, this calculation supplies no direct whole-source
invariant in the literal ring `R=C[P,Q]`, no monic equation for the
reciprocal derivation coefficient, and no normalization-to-source descent.
The geometric collision-pencil alternative remains logically distinct
from the literal-`R` integrality suffix. No implication to that suffix is
claimed.

No source transfer, promotion, or shared-state edit was made.
