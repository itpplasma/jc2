# Source-dependent `D` defeats the one-variable carrier-degree shortcut

12 September 2026. AUTHOR PROOF / exact hostile control; original unrestricted
plane JC2 remains OPEN.

The constant-`d` one-active monomial closure uses that the `R_p` carrier is a
polynomial in one rational function `c(z)`. That degree argument is not valid
for Laurent source-dependent `d(z)`, because Euclidean carry introduces mixed
monomials in `c` and `d`.

Take the minimal discriminator

    p=2, beta=3, a=2,
    C_0=c(z)t^2,       D=t^3+d(z),
    S=a_7 A^(7/2).

For the binomial index `m=5`,

    2m=3*3+1,
    t^10=t*(D-d)^3,

and the `D^(-2)` term in the reduction uses `k=1`, since
`q=2*(m-1)-k=7`. Its exact coefficient is

    a_7*binom(7/2,5)*binom(3,1)*c^5*d^2
      =-21*a_7*c^5*d^2/256.                            (1)

No other `m` for the single column `q=7` contributes to the same `R_2,t`
carrier. Choosing `c(z)=z`, `d(z)=z^(-2)` and `a_7=-256/21` makes (1) equal
to `z`. Hence a source-linear carrier can arise from two rational functions,
even though every individual `c`-power has degree greater than one.

This does not satisfy the full pre-scalar rows, endpoint conditions, affine
plane regularity, or the four inverse identities. It is a reusable universal
discriminator: any attempt to extend the constant-`d` one-variable degree
proof to moving/Laurent `D` is false. The next theorem must use the linked
pre-scalar equations together with pole regularity or source/descent data.

Replay: `check_source_dependent_d_carrier_degree_countercontrol.py`.
