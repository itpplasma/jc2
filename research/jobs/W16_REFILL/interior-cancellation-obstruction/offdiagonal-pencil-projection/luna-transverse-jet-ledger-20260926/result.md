# Transverse Taylor ledger at actual exceptional roots

26 September 2026. Consumer `W16_SCOPE_ASSEMBLY`. This continues the same
unchanged source pair and gives a conditional empty-fibre criterion at an
actual exceptional root. It does not exclude all saturated endpoints.

## All coefficient rows in local form

Fix the same `P,Q in C[c,y]` with `P_c Q_y-P_y Q_c=kappa in C*` and an
actual root `c0` of `rho`. Put `x=c-c0` and write the finite Taylor arrays

```text
P(c0+x,y)=sum_(r>=0) x^r P_r(y),
Q(c0+x,y)=sum_(r>=0) x^r Q_r(y).
```
Here `P_r,Q_r` are the actual Taylor coefficients of this pair, zero outside
its finite `c`-degree. Equating coefficients of `x^h` in the unchanged
Jacobian identity gives, for every `h>=0`, the exact polynomial identities

```text
H_h(y)=sum_(r+s=h+1) (r P_r(y) Q_s'(y)-s P_r'(y) Q_s(y))
      = kappa                         if h=0,
        0                             if h>=1.                 (T_h)
```
This is the full same-pair coefficient system expressed at `c0`: no degree
truncation or replacement pair is made. For any Puiseux endpoint branch
`x=z^k`, the collision equations are simultaneously

```text
sum_r z^(kr)(P_r(s(z))-P_r(t(z)))=0,
sum_r z^(kr)(Q_r(s(z))-Q_r(t(z)))=0.
```
Thus every branch, including one-sided escape, simultaneous escape, and
root-of-unity leading ratios, must satisfy these identities together with
all `(T_h)`. They retain every lower coefficient and every post-cancellation
term. I cannot deduce from `(T_h)` that all such saturated branches are
absent; in particular the higher identities alone have not produced an
empty fibre in the general case.

## New local consequences

The first transverse identity is

```text
P_1 Q_0' - P_0' Q_1 = kappa.                                (T_0)
```
Consequently `gcd(P_0',Q_0')=1` in `C[y]`: a common root would make the left
side zero there. If `P_0` is constant, `(T_0)` reduces to
`P_1 Q_0'=kappa`. Since both factors are polynomials over `C`, both are
nonzero constants, so `Q_0` is affine-linear. Therefore

```text
P(c0,s)=P(c0,t) and Q(c0,s)=Q(c0,t)  =>  s=t,
```
and the exceptional off-diagonal fibre over this actual `c0` is empty.
The symmetric conclusion holds if `Q_0` is constant. More generally, if
either specialization already has degree one, its own equality forces
`s=t`; this also gives an empty fibre.

These criteria concern the specialization of the actual source pair, not a
cover or a control example. They do not use generic properness, immersion,
or finite collision searches. The remaining case has both specialized
components of degree at least two; coprimality of their derivatives and the
full identities `(T_h)` have not been shown to rule out finite collisions or
any endpoint branch there. No universal rank-zero conclusion follows.

## Scope and block

This yields a source-level narrowing: for any actual root `c0` of `rho` at
which one specialized component is constant (or either has degree one),
the saturated collision scheme has no point in its affine fibre. It does not
settle the projective closure above arbitrary roots, and does not combine
with properness to prove source injectivity. To close the dispatched test
requires either applying the criterion to a root actually certified by the
source's literal coefficient/primality data, or a further argument for the
remaining degree-at-least-two specializations that excludes every Puiseux
endpoint and supplies a genuinely empty fibre. No source/cover or `q=1` to
`q>1` transfer is asserted.
