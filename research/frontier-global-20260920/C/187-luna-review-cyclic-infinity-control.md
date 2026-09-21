# Independent v2 audit: cyclic-union infinity-transport control

VERDICT: PASS (scoped bounded countercontrol; corrected v2 only).

## Freeze and exact correction

Reviewed v2: `/tmp/sol-cyclic-union-infinity-control-v2.md`, SHA-256
`a56edecedcab4c968ebe1ad3518b5c37e56de2df3a640083fde1f8938694542f`.
Superseded v1: `/tmp/sol-cyclic-union-infinity-control.md`, SHA-256
`1f59a95d1c9cbd4a7fad6e31bb86a7620904747eae70d56d44b6e4fc6bafba44`.
The v1 rational discriminant values are not certified and are not used here.
The v2 scope remains only an explicit `(3,5)` affine-ordinary control; it is
not a Keller example, graph-dual refutation, or cyclic-union classification.

The diff changes the two printed discriminant constants and compresses some
already checked derivations.  It does not change the family, implicit curve,
Puiseux expansion, node equations, pair resultant, finite-good assertions, or
the claimed infinity multiplicities.

## Corrected discriminants: independent exact replay

From the primitive integer polynomials printed in v2, direct exact SymPy
`discriminant` gives exactly

    disc(945*t^8+2835*t^6+2556*t^4+795*t^2+160)
      =1296190862096829959814748307610795648000000,

and

    disc(2187*t^10+945*t^9+7290*t^8+2835*t^7+8505*t^6
         +369*t^5+4050*t^4-2850*t^3+675*t^2-1055*t+1017)
      =-97105890183715664114967311323128931616846952931242336990000000000.

Both match v2 exactly and are nonzero.  The first polynomial has constant
term `160`, so `R_0=t f_0` has nine distinct roots.  The second gives ten
distinct roots of `R_1`.

## Unchanged geometric checks

Independent elimination gives the implicit equation, up to `-1/729`,

    5a^6x-9a^5y+135a^3x^3+729x^5-729y^3.

Formal reversion of `t^3+a t=z^3` gives the v2 Puiseux coefficients
`-a/3`, `a^3/81`, `a^4/243`; substitution gives the first difference
`(5a^3/81)x^(-1/3)`.  A nonzero vertical shift contributes a constant
first difference, so the infinity-contact mechanism is unchanged.

The equations for a self-intersection remain

    v=s^2+a,   s^4+a s^2+a^2/9=0,

with two nonzero `Y=s^2/a` roots and two signs of `s`, hence four unordered
pairs.  The displayed tangent determinant reduces to
`2a(3s^2+2a)`, nonzero on those roots; there are no affine cusps.

For the pair `a=1,b=2` and vertical shift `c`, direct elimination still gives
the displayed `R_c/(-729)`.  Exact replay gives degree `9` and `10` and
nonzero discriminants at `c=0,1`.  As an independent smoothness/noncollision
check, the intrinsic-node parameter polynomials are, up to units,

    N_1=81t^8+243t^6+234t^4+72t^2+1,
    N_2=81u^8+486u^6+936u^4+576u^2+16.

For each shift `c=0,1`, the exact gcd of the mutual resultant with `N_1`,
and of the reversed resultant with `N_2`, is `1`.  Thus no finite mutual
intersection is an intrinsic node.  Squarefree normalization resultants
then give transverse smooth finite intersections (the visible `c=0`
intersection at the origin has slopes `5/9` and `10/9`).

The two degree-five projective curves are distinct irreducible curves with no
common component.  Bezout and the affine counts therefore still give

    I_infinity(D_1,D_(2,0))=25-9=16,
    I_infinity(D_1,D_(2,1))=25-10=15.

## Scoped conclusion

Both tuples satisfy the finite ordinary/noncoincidence conditions while their
projective infinity contact differs.  Hence a cyclic-union transport theorem
cannot use only finite-good geometry; it must fix the infinity Puiseux/contact
or simultaneous-SNC stratum.  This is exactly the intended live-mechanism
control.  It does not challenge graph-dual same-shape transport and makes no
Keller or unrestricted JC2 claim.

No first gap remains in the corrected concrete control.  Reopen only if the
consumer changes its transport hypothesis so that constant projective infinity
type is unnecessary, or changes the finite-good locus to exclude one tuple.
No repository or Git state was modified.
