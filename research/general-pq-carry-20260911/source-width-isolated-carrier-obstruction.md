# Source-width obstruction and the linked-collision boundary

12 September 2026. AUTHOR PROOF with exact symbolic replay. Original
unrestricted plane JC2 remains OPEN.

## Frontier packet

This note isolates a reusable part of the hatted Newton attack. It treats
individual Laurent digit monomials and identifies exactly when their first
pre-scalar witness cannot cancel. It is not a universal producer theorem
because source/residue collision fibres can carry lower-column cancellations.

For

```text
A=D^p+sum_h C_hD^h,
deg_t(C_h)<beta,
```

consider a digit monomial `C_h=z^a t^b`, with `0<=b<beta`, in the `n`-fold
term of a Magnus column. After reducing `t^(bn)` by `D=t^beta` (the moving
lower coefficients only add carry terms), its deficit width is

```text
ell_h(n)=(p-h)n-floor(b*n/beta).                       (1)
```

For `h>=1`, the successive differences are `p-h` or `p-h-1`; in particular
they are positive on average and at most `p-1`. If `q` is the effective top
Magnus index, the first `n` with `ell_h(n)>q` reaches a canonical row

```text
j=ell_h(n)-q,  1<=j<=p-1.                              (2)
```

If the associated source/residue fibre contains no other raw contribution,
the coefficient is the nonzero top-column term

```text
a_q*binom(q/p,n)*c_h^n,                                 (3)
```

and `R_1=...=R_(p-1)=0` forces loss of that digit or of the active top mode.
This argument is symbolic in `p,beta,h,b` and retains zero coefficients; the
only extra hypothesis is fibre isolation.

## Exact coupled example

At `alpha=1,beta=3,p=4`, take

```text
D=t^3,
C_0=c_0*z^(-3),
C_1=c_1*z^(-1)t,
C_2=c_2*z^(-2)t^2.
```

With `x=z^3,w=z^2t`, the hatted data are

```text
Dhat=w^3,
Chat_0=c_0*x^7,
Chat_1=c_1*x^5*w,
Chat_2=c_2*x^2*w^2.
```

For the top column `q=7`, the `C_2^6` term has
`ell_2(6)=8`, hence lands in `R_1`, with exact coefficient

```text
binom(7/4,6)*c_2^6 = 273*c_2^6/65536.                  (4)
```

Its source/residue fibre is isolated when the displayed active monomial is
present, so (4) is a genuine symbolic obstruction in that fibre.

The isolation hypothesis is essential. After setting `c_2=0`, the same
`(row,source,residue)` fibre contains the linked cancellation

```text
-7*a_7*c_1^3/128 + 3*a_3*c_0/4.                        (5)
```

The quartic digit polynomial also has retained discriminant strata; for
example `c_1=0,c_2=1,c_0=1/4` gives
`U^4+x^2w^2U^2+x^7/4=(U^2+x^2w^2/2)^2` at `x=w=1`.
Thus a width witness cannot be promoted by simply discarding collision or
discriminant components.

## Boundary

The source-width inequality is a family-level combinatorial obstruction only
on isolated fibres. The remaining G0 theorem must control the linked
cancellation ideal, including independent Laurent digits, moving `D`, zero
and discriminant strata, common Magnus origin, both endpoints and plane
attachment. Characteristic/Puiseux data alone does not supply that control.

Replay: `check_source_width_isolated_carrier_obstruction.py`.
