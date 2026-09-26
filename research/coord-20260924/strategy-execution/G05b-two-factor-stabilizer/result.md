# G05b: the two shortest nonlinear reduced words fail at D0

24 September 2026. Exact symbolic calculation; no CAS used. This packet
extends G05 only by the two specified two-factor families.

## Claim and scope

Let

```text
U_n(x,y)=(x+a*y^n,y),    L_m(x,y)=(x,y+b*x^m),
```

where `m,n>=2` and `a,b` are nonzero complex constants. In the literal
marked chart

```text
t=xy, B=x^3*y^2, x=B/t^2, y=t^3/B,
```

neither `U_n o L_m` nor `L_m o U_n` preserves the D0 valuation: in both
cases the transformed `t'=XY` has negative D0 order instead of order one.
Thus both two-factor shapes are excluded from the marked stabilizer for
every allowed degree and coefficient. This uses only the D0 requirement;
no E or M calculation is needed.

This closes word length two in the nonlinear alternating shapes, alongside
the reviewed `U L U` family in G05. It does not classify longer alternating
words or the full marked stabilizer, prove a width bound, or imply anything
about JC2. Nontrivial degree-one affine factors and words with affine
end-factors are not covered here; S18 is only an affine-stabilizer result,
not a transport theorem for affine factors around nonlinear words. They
remain a separate follow-up.

## Exact D0 calculation

Work in the completed D0 local field with `B=B0+O(t)`, `B0!=0`. A bracket
with residue one below is a unit, so the displayed leading coefficients
cannot cancel.

### `U_n o L_m` (rightmost factor first)

Put

```text
Y = y+b*x^m = b*B^m*t^(-2m)*(1+beta),
beta = t^(2m+3)/(b*B^(m+1)),

gamma = B^(1-m*n)*t^(2*m*n-2)/(a*b^n),
D = (1+beta)^n + gamma.
```

Then `ord_t(beta)=2m+3>0`, `ord_t(gamma)=2mn-2>0`, so both `1+beta`
and `D` have residue one. Since `X=x+a*Y^n`, exact factorization gives

```text
X = a*b^n*B^(m*n)*t^(-2*m*n)*D.
```

Consequently

```text
t' = X*Y
   = a*b^(n+1)*B^(m*n+m)*t^(-2*m*n-2*m)*D*(1+beta),
B' = X^3*Y^2
   = a^3*b^(3*n+2)*B^(3*m*n+2*m)*t^(-6*m*n-4*m)*D^3*(1+beta)^2.
```

Thus

```text
ord_D0(t') = -2*m*(n+1),
ord_D0(B') = -6*m*n-4*m.
```

The leading coefficients of `t'` and `B'` are respectively
`a*b^(n+1)*B0^(mn+m)` and `a^3*b^(3n+2)*B0^(3mn+2m)`, both nonzero.

### `L_m o U_n` (rightmost factor first)

Put

```text
X = x+a*y^n = B*t^(-2)*(1+alpha),
alpha = a*t^(3*n+2)/B^(n+1),

beta = t^(2*m+3)/(b*B^(m+1)),
C = (1+alpha)^m + beta.
```

Here `ord_t(alpha)=3n+2>0` and `ord_t(beta)=2m+3>0`; hence `1+alpha`
and `C` have residue one. Since `Y=y+b*X^m`,

```text
Y = b*B^m*t^(-2*m)*C.
```

It follows exactly that

```text
t' = X*Y
   = b*B^(m+1)*t^(-2*m-2)*(1+alpha)*C,
B' = X^3*Y^2
   = b^2*B^(2*m+3)*t^(-4*m-6)*(1+alpha)^3*C^2.
```

Therefore

```text
ord_D0(t') = -2*(m+1),
ord_D0(B') = -4*m-6.
```

The leading coefficients are `b*B0^(m+1)` and `b^2*B0^(2m+3)`, both
nonzero. In each shape `t'` has a pole, while preservation of the ordered
D0 marking requires `ord_D0(t')=1`; this is already a decisive failure.

## Evidence boundary

Each triangular factor is a polynomial automorphism of Jacobian one. The
argument is an exact valuation computation in the stated chart, not a
Keller-source construction. It establishes no claim for affine factors,
longer reduced words, or arbitrary stabilizer elements.

## Frozen inputs

Base commit: `de4c2a107186eeec260021c83740fa3a409a2290`.
Exact paths and SHA-256 values for G05, its independent review, the marked
shear theorem and review, S17/S18 and their reviews, and T06 are recorded in
`freeze.json`. In particular, this calculation uses the same fixed chart
and ordered marking as those packets. The source records retain their
original scopes; no upstream status is changed.
