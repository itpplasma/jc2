# Quartic `[4,1,1]`: R21–R27 compress to one exact differential identity

25 September 2026. **Exact pointwise reduction; no existence or exclusion.**
For the normalized `d=4,h=2,k=5, lambda=1, kappa=-2` prefix, the variable
`A2` family makes the normalized fiber coefficient `f2` free. Retaining the
same-array power recurrence through `R20`, the seven rows `R21`–`R27` at
`x=s-a=2` are equivalent to one polynomial differential identity. The
calculation applies at `(a,s)=(0,2)` and `(2,4)`; their normalized data agree.
It does not decide whether the identity has a solution.

## Same-array fiber recurrence

Let `f=A/A0` and `g=B/B0` at the selected fiber, with `z=t^(-1)`. Then

```text
f=1+2z+f2*z^2+...+f8*z^8,
g=1+5z+g2*z^2+...+g20*z^20.
```

In the reviewed R2/J2/membership family,
`A2=A2*+C(s)` with `deg C<=18`. Since `A0( a+2 )=2^16*3^4`, evaluation of
`C` makes `f2` arbitrary. Corrected R2 gives

```text
g2=(5/2)f2+15/2.
```
For `3<=m<=20`, the coefficient of `g_m` in `R_m` is `2`; hence those
rows uniquely set `g_m` equal to the coefficient `w_m` of the formal series
`w=f^(5/2)` with constant term `1`. Explicitly,

```text
2*w_m = [z^m] f^5 - sum_(i=1..m-1) w_i*w_(m-i).
```

Thus this reduction keeps the full common-power coefficient link: the `g_i`
are not chosen independently at each row. The reviewed family preserves the
stated R2, J2, `H^P_6`, and `H^Q_18` constraints; its `theta` parameter first
enters R28 and does not affect this test.

At either marked fiber, set

```text
c = G0/B0^2 = 1/(2^52*3^13),
R21=...=R25=0,  R26=c,  R27=(57/16)c.
```

For `W=sum_(i=0..20) w_i*z^i`, the rows satisfy, for `21<=m<=27`,

```text
R_m = [z^m](W^2-f^5) = -2*sum_(i=21..m) w_i*w_(m-i).
```
The first five zero rows therefore give `w21=...=w25=0`; the last two give
`w26=-c/2` and `w27=23c/32`.

## Differential identity

The formal series obeys `2*f*w' - 5*f'*w = 0`. Since `W` agrees with `w`
through degree 20, write `E=w-W`. Then

```text
L = 2*f*W' - 5*f'*W = -2*f*E' + 5*f'*E.
```
Its coefficients below degree 20 vanish. Under the seven R-row targets,
`[z^20]L=...=[z^24]L=0`, while

```text
[z^25]L = -52*w26 = 26c,
[z^26]L = -54*w27 - 47*f1*w26 = (131/16)c.
```
Also `deg L<=26`: `deg f<=8`, `deg W<=20`, and the possible degree-27
coefficient cancels as `(2*20-5*8) f8*w20=0`. Hence the entire R21–R27
fiber system is equivalent to

```text
2*f*W' - 5*f'*W = c*z^25*(26 + (131/16)z),
W = [f^(5/2)]_(degrees 0..20).
```

An independent binomial expansion gives a compact expression for the high
coefficients. Write `f=r^2+D`, where
`r=1+z+r2*z^2+r3*z^3+r4*z^4` and
`D=z^5*(d5+d6*z+d7*z^2+d8*z^3)`. The terms of `f^(5/2)` through degree 20
from powers `D^0,D^1,D^2` are polynomials of degree at most 20. Since
`D^6` starts at degree 30, coefficients 21–27 come exactly from

```text
(5/16)D^3/r - (5/128)D^4/r^3 + (3/256)D^5/r^5  (mod z^28).
```
The verifier checks this independently against the formal square-root
recurrence.

## Scope and first remaining gap

This is a pointwise reduction at `x=2` for each of the two marked cases. It
neither finds a fiber solution nor certifies that none exists. It does not
construct a global polynomial coefficient array, impose the remaining
membership rows or endpoints, or exclude the quartic profile. The next gap is
to decide whether any `f2,...,f8` satisfy the displayed identity; only after
that can the fiber values be tested for realization by the same global arrays
and remaining rows. No source-admission, W16, or JC2 conclusion follows.
