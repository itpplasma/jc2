# Independent Luna Low review: retained line three-jets

**Verdict: PASS WITH SCOPE.** Audited the frozen candidate against base
`5082c318e229cda86c9c31732bf068b688347b08` on 25 September 2026.
The candidate correctly shows that the first three restrictions to the actual
source line have unrestricted image and that the same elements can satisfy
`J_source|L0=kappa` for the stated diagonal terminal profile. It does not
produce a global bracket-constant pair, an admitted chart, or a full pair.

## Freeze/provenance

Recomputed SHA-256 values match `freeze.json` for `result.md`,
`candidate.patch`, and all six declared input files. The named base commit
exists. No candidate, freeze, queue, graph, or status file was modified. The
review and provenance are confined to this directory.

## Local completion and maps

In `I=C[Y,Z,B]/(Y^2B-Z(Z-1))`, the line ideal is `(Y,Z)` and the quotient is
`C[B]`. The defining polynomial has derivative with respect to `Z` equal to
`1-2Z`, a unit at `Z=0`. Formal implicit solution therefore gives the unique
branch

```text
Z=z0(Y,B)=(1-sqrt(1+4Y^2B))/2=-BY^2+B^2Y^4-2B^3Y^6+... .
```

Equivalently the completed ring is `C[B][[Y]]`. For each `r=1,2,3`,
`rho_r` is reduction modulo `Y^r` after substituting `z0`; its target is
`C[B][Y]/(Y^r)`. Every target jet `sum_{i<r} f_i(B)Y^i` is the image of that
same polynomial in `I`. Thus each map is surjective and the combined
three-coefficient image is all `C[B]^3`. In particular the `-B F_Z` term in
the coefficient of `Y^2` in an ambient representative creates no constraint:
adding `Y^2g(B)` adjusts that coefficient arbitrarily.

## Source embedding and line distinction

The substitution `Z=XY^2`, `B=X(Z-1)` satisfies the displayed relation.
The relation is irreducible and its principal ideal is the kernel (the image
has dimension two), so this is the exact intersection presentation. On
`Y=0`, the source has `Z=0`, `B=-X`; this is `L0`. The component `L1=(Y,Z-1)`
has no source points with `Y=0`, since source substitution forces `Z=0`
there. The candidate consistently treats `L1` as normalizer-only and never
uses it as the source curve or in the `rho_r` calculation.

## Same-element construction and diagonal degrees

For even `d>=4`, coprime `h,k>=2`, `m=dh/2`, `n=dk/2`, the polynomials
`f=mT^(m-1)+1` and `g=nT^(n-1)+tau` are coprime: any root of `f` is
algebraic over `Q`, while `g` cannot vanish there when `tau` is
transcendental. Bezout gives `Ug-fV=1` with `deg U<=m-2`, `deg V<=n-2`.

The displayed `P,Q` are elements of the same ring `I`; no independently
assigned boundary data are used. After source substitution,
`B=X(XY^2-1)` has unique top `Y` term `X^2Y^2`. Hence `B^m` and `B^n`
have unique leading terms `X^(2m)Y^(2m)` and `X^(2n)Y^(2n)`. The correction
terms `Y(1-2Z)U(B)` and `Y(1-2Z)V(B)` have degree at most `2m-1` and
`2n-1`, respectively; this uses the erratum to the earlier two-boundary
review. Thus the terminal data are `p=dh`, `s=dk`, `rho=X^d`, `R=d`,
`G=d>=4`, with leading constants one.

At `L0`, `Z=-BY^2+O(Y^4)` implies `1-2Z=1+O(Y^2)`; therefore modulo `Y^3`
the actual elements have jets `(B^m+B)+kappa YU(B)+0Y^2` and
`(B^n+tau B)+kappa YV(B)+0Y^2`. For the source bracket convention
`{F,G}=F_XG_Y-F_YG_X`, direct differentiation gives
`{Y,B}=1-2Z`, and consequently

```text
J_source(P,Q)|L0
 = kappa (U(B)g(B)-f(B)V(B)) = kappa.
```

This verifies compatibility of the unrestricted restrictions with the
nonzero Jacobian condition for every stated profile.

## Injectivity and scope

The restrictions to `L0` are `B^m+B` and `B^n+tau B`; their derivatives
have no common zero by the Bezout identity, so the line map is immersed.
That does not prove global injectivity. The candidate explicitly declines to
invoke the injective-line theorem, and correctly observes that the full
Keller hypothesis is also absent. Its construction only matches the local
three-jets, the source-line Jacobian value, and the claimed leading data. It
does not assert the off-line Jacobian equations, all-row membership, a full
Keller pair, or chart admission. No overclaim found.

No mathematical defect found within the packet's stated scope.
