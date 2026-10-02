VERDICT: PASS WITH SCOPE

REVIEWED SCOPE:
Fresh independent audit of `henselian-gap-adapter.md` only. Base commit:
`932c0e15b25f415432a18b251224edeb23412ba3`. Restricted two-path patch
SHA256: `a2f49cfad2b181472e4d013bde185b8426c7206f0a03fb2650c9fe8fcc9e6441`.
Candidate SHA256: `1d55d428a6e1c3fee6c1be0e7baf0d3bfeeac90d679739266d131b6b5ac8db5e`.

Input hashes checked: endpoint
`r2s3-endpoint-20261002.md` `c82ace48aeeb4fd3ce4ed8d0858eb808e05023a81679b44c06392ca8ac22e332`;
two-infinity gap `ef3e8842dc56f4fa86f1ac02497413e3a9dc2093ff262fba4bf76d1a6f52e522`;
prior graded-field `0993ba2633265a751ad30c9103fcf161d0e52d90fb7b9c61bc9d4e1daeba48ba`;
prior odd-remainders `9be4e5e311dad99410361688efb39fcb6be457367f25be8988ea68337e7779cf`.
The two-path patch digest reproduces from the supplied base and paths.

FIRST BAD BRIDGE: None in the adapter's stated claims. In particular, it
does not transport original `C[[1/x,1/y]]` support to mixed valuations,
does not infer extension uniqueness, and does not claim an aggregate upper
bound for `mu`.

EXACT PHASE AUDIT:

1. **Hensel root and carrier transfer.** From
`U=Q^2-beta^2 P^3-2 beta aP`,
`V=Q^2/(beta^2 P^3)=1+2a/(beta P^2)+U/(beta^2P^3)` has residue 1 at
w. The correction orders are `4D/g` and `(5D-2)/g`, both positive.
Hensel's lemma in `K_w^h` gives the unique square root s with residue 1.
For `rho=Q/(beta P s)`, direct substitution gives `rho^2=P` and
`Q/(beta rho^3)=s`, so its residue is 1. The other root has residue -1.
For each extension nu, the valued embedding `K_w^h -> L_nu^h` carries
these identities along; no source Laurent-series evaluation is involved.
The derivation E extends uniquely across the separable algebraic extension
in characteristic zero. Differentiating `rho^2=P` and using `EP=2kappa P`
gives `E rho=kappa rho`.

2. **Orders and exact gap.** With `c=e/g`, restriction gives
`nu(P)=-2Dc` and `nu(Q)=-3Dc`. Since both `2Dc` and `3Dc` are integers,
`H=Dc` is an integer. Also `nu(U)=-(D+2)c`. In the norm identity
`Delta*(beta rho^3+a/rho+Q)=a^2/P-U`, the right side has order
`-(D+2)c`: `U` has negative order and `a^2/P` positive order. The second
factor has order `-3H`, with leading residue `2 beta rho^3` nonzero because
`res(Q/(beta rho^3))=1`. Therefore
`nu(Delta)=(2D-2)c>0` for every extension. This is an exact order result;
it neither discards any extension nor bounds their total degree.

3. **Remainder identities.** Substituting `W=rho-epsilon` and
`A=2rho epsilon-epsilon^2` into the definitions gives (2) and (3).
I independently expanded both identities over the rational function field
in formal symbols; both differences vanish. These algebraic identities
transfer through each henselian embedding. No negative-coordinate support
for epsilon is asserted or used.

4. **Nonprincipal W and root branches.** Write `r=pole(W)`. If `r>H`,
then `epsilon~-W`; the dominant coefficients are `beta/8 W^4` for Z3
and `-beta^2/32 W^6` for Z5. If `r<H`, including W a unit or zero,
then `epsilon~rho`; combining the displayed terms gives `-3beta/8 rho^4`
and `5beta^2/32 rho^6`. For `r=H`, z is a residue unit. The leading
coefficients factor as
`(beta/8)(z-1)^3(z+3)` and
`-(beta^2/32)(z-1)^5(z+5)`. Thus for z!=1 they cannot both vanish;
z=-3 and z=-5 cancel only their respective leading term. The opposite
root z=-1 remains, with coefficients `-2beta` and `4beta^2`.
Only z=1 is the principal approximation case.

5. **Principal epsilon valuations and ties.** For z=1, nonzero epsilon
has integer `k=pole(epsilon)<H`, which includes poles (k>0), units (k=0),
and zeros (k<0). In Z3, the only possible maximal poles are
`H+3k` and `-(D-2)c`; they cross at
`k=-(2D-2)c/3`. Strict sides give the asserted exact pole; at equality
cancellation can lower it, so the stated upper bound is the right claim.
For Z5 the candidate maxima are `H+5k`, `k+2c`, and `-2H`. The first
transition is `k=-(D-2)c/4`; the second is `k=-2H-2c`. In each open
interval the stated term is strictly largest, and at either tie the two
leading terms may cancel, so only the corresponding upper bound follows.
The remaining listed terms are strictly below the piecewise maximum when
k<H. In particular k=0 gives pole H for both remainders. Positive-order
epsilon zeros are included, not discarded.

CONDITIONAL SUFFIX THAT SURVIVES:
All carrier, norm-order, algebraic-identity, and pointwise pole-case
claims survive for every normalized extension nu. Principal cases with
transition cancellation remain unresolved pointwise, as the candidate says.

REPLACEMENT ARGUMENT: None needed for stated claims.

NON-CLAIMS: No transfer of original formal support; no exclusion of any
mixed extension; no uniqueness, `mu<=p-q`, aggregate degree bound,
integrality of W over R, or JC2 conclusion.

REOPENING CONDITION: Any later aggregate argument must control every
extension, including both principal-transition cancellations, without
using original epsilon support or silently dropping a branch.
