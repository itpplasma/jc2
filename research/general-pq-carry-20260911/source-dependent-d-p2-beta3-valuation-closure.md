# A valuation-cone closure for one moving-`D` stratum

12 September 2026. AUTHOR PROOF with exact symbolic replay. Original
unrestricted plane JC2 remains OPEN.

## Frontier packet

This is a family-level G0 result for one residual stratum, not a bounded
Magnus sample and not a Keller counterexample. It tests whether the
source-dependent moving-`D` countercontrol can survive the complete first
pre-scalar rows.

Take

```text
p=2, beta=3,
D=t^3+d(z),
C_0=c(z)t^2,
A=D^2+C_0,
S=sum_r a_r A^(r/2),
```

with finite Magnus support and `c,d` nonzero rational functions at a fixed
source place. Put `u=ord(c)` and `v=ord(d)` and assume the strict cone

```text
3u+2v < 0,       3u-4v > 0.                             (1)
```

The source-attached countercontrol `c=z,d=z^(-2)` lies in this cone.

## Principal `R_1` coefficients

For a column `r=2K-1` with `K>0`, expand with

```text
n_m=floor(2m/3),  e_m=2m-3n_m,
t^(2m)=t^(e_m)(D-d)^(n_m).
```

The `R_1` term with `m=K` and no `d`-carry has `t`-residue `e_K` and
coefficient

```text
a_(2K-1)*(-1)^(n_K)*binom(K-1/2,K)*c^K*d^(n_K).       (2)
```

For the same `t`-residue in the same column, the remaining terms have
`m=K+3h` and their valuation exceeds (2) by
`h(3u-4v)>0`. For a lower positive odd column `2K'-1` with the same residue,
`K'=K-3ell`, its principal valuation exceeds (2) by
`ell*(-3u-2v)>0`. Columns with another residue do not enter the same `t`
coefficient.

The positive even columns contribute no `R_1` coefficient with `t`-residue
one: their exponent `r/2` is an integer and the required carry occurs only
after the binomial expansion has terminated. Negative columns cannot satisfy
the simultaneous inequalities `0<=2m-r-1<=floor(2m/3)` for a nonconstant
`t` residue. These claims are exact term-index statements, not a saturation
of a coefficient stratum.

Therefore descending on `K` at each residue gives

```text
R_1=0  ==>  a_(2K-1)=0 for every positive odd column.    (3)
```

## Consequence for the scalar row

In the `t` coefficient of `R_2`, positive even and negative columns again
have no admissible term. Every possible positive odd contribution is removed
by (3). Hence

```text
R_1=0  ==>  [t]R_2=0.                                   (4)
```

In particular, this valuation class cannot supply the required nonzero
source-attached `R_2` carrier. For `c=z,d=z^(-2)`, (2) specializes to the
unique lowest terms used to eliminate every positive odd column, while the
previously recorded mixed `c^5*d^2` carrier is still visible before the
`R_1` equations are imposed.

## Boundary

The strict inequalities in (1) are deliberate. Equality can create tied
unit-level terms and is not covered. The theorem also fixes `p=2`, `beta=3`
and one active digit `C_0`; it does not cover arbitrary moving `D`, several
digits, independent Laurent monomials, endpoints, affine pole regularity,
or original-plane attachment. It is a genuine valuation-cone deletion from
the residual G0 search, not unrestricted JC2 progress.

Replay: `check_source_dependent_d_p2_beta3_valuation_closure.py`.
