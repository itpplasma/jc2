# Positive Magnus normal form at a nonprimitive 2:3 endpoint

11 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

Let `p=2d,q=3d` and let the endpoint common root have maximal power index
`G=J^e`, where the marked endpoint theorem gives `e|d`. Put `c0=d/e`.
The proper-power endpoint mode theorem permits new noncomposition columns only
at

    k=c0*ell,  1<=ell<=3e,
    r=q-k.

There are initially `3e` such columns. The cases `ell=e` and `ell=3e` have
indices `r=p` and `r=0`, so polynomial target shears remove the `A` and
constant columns. Independently of `e`, the constant target translation
`A'=A+2a_d/3` sends the coefficient at `r=d` to zero: only `r=d` and the top
`r=3d` term can contribute to the transformed half-power coefficient. Since
`r=d` corresponds to `ell=2e`, this removes a third allowed mode.

Thus after all polynomial target normalizations the nonprimitive endpoint has
at most

    **3e-3**

effective positive fractional columns, indexed by

    ell in {1,...,3e} minus {e,2e,3e}.

For the cheapest tuple `d=4`, the proper indices are `e=2,4`. At `e=2` the
remaining indices are

    r=10,6,2,

so the exact positive normal form is

    A^(3/2)+a10*A^(5/4)+a6*A^(3/4)+a2*A^(1/4).

At `e=4` nine fractional columns remain. This theorem retains every one of
them; it does not infer their vanishing.

The first unsupported implication is now precise: endpoint mode spacing and
target normalization do not provide equations coupling these `3e-3` fixed
coefficients to the canonical negative tail. Closing the nonprimitive branch
requires such a retained-column producer, not another attempt to remove the
half-power coefficient.
