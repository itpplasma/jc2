# Primitive lambda is removable by a constant target translation

11 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

## Statement

In the primitive 2:3 endpoint branch put `p=2d,q=3d`. After the recorded
polynomial target shears, write the normalized Magnus expansion

    B=(sum_r a_r A^(r/p))_+,
    a_(3d)=1, a_(2d)=0, a_d=lambda.

Then the constant target translation

    A'=A+c, B'=B,   c=2lambda/3

preserves the residual hypotheses and changes the transformed coefficient at
`A'^(1/2)` to zero. Consequently primitive `lambda!=0` is not a separate
branch: after an affine target automorphism it belongs to the primitive
`lambda=0` branch, with every later coefficient retained.

## Coefficient calculation

Substitute `A=A'-c`. A term with index `r` contributes to `A'^(1/2)` only if

    r/p-k=1/2

for an integer `k>=0`, equivalently `r=d+2dk`. Since `0<=r<=q=3d`, the only
possibilities are `r=d` and `r=3d`. Therefore

    a'_d=a_d + a_(3d)*binom(3/2,1)*(-c)
        =lambda-(3/2)c.

Taking `c=2lambda/3` gives `a'_d=0`. Terms with `r<d`, including every later
positive and negative Magnus column, cannot contribute upward to index `d`;
they are transformed and retained. The removed polynomial `A` column remains
polynomial, and its translation only changes a target constant.

## Preservation of the residual problem

The map `(A,B)->(A+c,B)` is a polynomial target automorphism. It preserves the
nonzero scalar Jacobian, degrees, leading two-line forms, monicity and the
depressed `t^(deg A-1)` coefficient. The hatted proper-power endpoints and
their primitive common root are leading data and are unchanged by a constant
lower term. Source-root invariance is also unchanged.

Polynomial inversion transports in both directions. If `(g1,g2)` inverts
`(A',B)`, then replacing its first target argument `r` by `r+c` gives an
inverse for `(A,B)`; conversely use `r-c`. Thus the translation neither assumes
nor loses any of the four polynomial inverse identities.

## Consequence and scope

Every primitive 2:3 residual branch can be normalized to `lambda=0` before the
square-core analysis. This closes the separate primitive `lambda!=0`
dependency, but it does not close the remaining primitive `lambda=0`
higher-band branches, nonprimitive endpoints, or unrestricted JC2. All
lambda-zero results retain their existing AUTHOR-PROOF/review status.
