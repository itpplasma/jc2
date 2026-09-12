# Monomial-`D` closure of the one-active `C_0=U` Laurent stratum

12 September 2026. AUTHOR PROOF / exact replay; original unrestricted plane
JC2 remains OPEN.

## Family and coefficient formula

Fix `beta>=3`, `Delta=beta-1`, and use

    D=t^beta,   U=z*t^Delta,   A=D^4+lambda_0 U,

with `lambda_0!=0`. Let

    S=sum_r a_r A^(r/4)

be a finite effective Magnus expression; all columns and all later tails are
retained. Put

    phi(m)=3*m+ceil(m/beta),
    f_m=floor(m*Delta/beta)=m-ceil(m/beta),
    rho_m=m*Delta-beta*f_m.

The coefficient of source degree `z^m` is exactly

    [z^m]S
      =z^m*t^rho_m*lambda_0^m*D^(f_m-4*m)
        *sum_r a_r*binom(r/4,m)*D^r.                    (1)

Consequently, for every canonical row `j>=1`,

    [z^m]R_j
      =z^m*t^rho_m*lambda_0^m*a_(phi(m)-j)
        *binom((phi(m)-j)/4,m).                         (2)

There is no sum in (2): the monomial digit makes each source-row coefficient
select one Magnus index. Formula (2) is an exact all-column statement and
does not truncate the post-scalar tail.

## Carrier obstruction

At `m=Delta`, one has `rho_Delta=1` and

    phi(Delta)=3*Delta+1.

Thus the coefficient of the required `z^Delta*t` term in `R_4` is

    lambda_0^Delta*a_(3*Delta-3)
      *binom((3*Delta-3)/4,Delta).                      (3)

If the binomial factor in (3) is zero, the carrier is absent. Otherwise
`(3*Delta-3)/4` is nonintegral, so

    binom((3*Delta-3)/4,Delta-1) != 0.                  (4)

But at source degree `m=Delta-1`, the first pre-scalar row selects exactly the
same Magnus index, since

    phi(Delta-1)-1=3*Delta-3.                           (5)

Therefore `R_1=0` forces `a_(3*Delta-3)=0`, contradicting (3) being nonzero.
Hence the monomial-`D`, one-active `C_0=U` family cannot produce the required
nonzero source-linear `R_4` carrier, for every `beta>=3` and arbitrary fixed
Magnus coefficients.

The argument keeps the multiple-of-four zero stratum: if `3*Delta-3` is a
multiple of four, the relevant power is a polynomial column and both factors
in (3)--(4) are zero. No coefficient is inverted and no digit stratum is
saturated away.

## Frontier boundary

Together with the positive-digit-degree common-`U` theorem in
`laurent-hatted-all-column-source-jet-normal-form.md`, this closes every
constant-`d` common-`U` family at `D=t^beta`. The remaining G0 mechanisms are
the nonzero constant deformation `d`, source-dependent moving `D`, and
Laurent digit states with independent source monomials. This result is not a
Keller pair, an endpoint pair, or unrestricted JC2 proof.

Replay: `check_laurent_hatted_c0_monomial_source_closure.py`.
