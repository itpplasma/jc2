# Four-double Hermite and residual A1 cross-check

24 September 2026.  This is an independent algebra packet for the
four-double R4 carrier.  It does not edit the current author's packet or
any authoritative file.

## Scope and claim

Use the same marked generic fibre coordinate `t` as the reviewed
three-polar adapter, with polar sections at `t=0,1,infinity`.  The ordered
pole triples considered here are

```
(m0,m1,minf) = (3,3,5), (2,3,6), (3,4,4).
```

Assume the surviving four-double normal form supplied by the current
marked-source calculation.  On the two missing A1 curves write

```
E:       u=w^4,       t=A*w*(w-r),
E':      u=U(z),      t=k(z),
```

The prompt's `h(w)=A*w*(w-1)` is the case `r=1`; retaining the nonzero
`r` records the harmless source-scale normalization and only weakens the
necessary equations.  After the E' affine normalization,

```
k(z) = (z^2-lambda^2)/(1-lambda^2),
U(z) = z^4-(4 lambda/3)z^3-2z^2+4 lambda z
       +6 lambda^2-(7/3)lambda^4.
```

The three critical points of `U` are `lambda,1,-1`; four distinct double
fibres imply `lambda != 0, +-1`.  The scalar class under audit has
`r^4=U(lambda)`.  This is the common fibre condition for the `t=0` marked
node in the current four-double incidence table.

The result below has two parts.  First, the exact degree-eleven mate is
uniquely specified by a finite Hermite remainder for each of the three
pole triples.  Second, the A1 normalization and the same-Z infinity
intersection budget force incompatible equations

```
lambda^2 = 81/29,       lambda^2 = 9/5.
```

Thus no member of these h-quadratic classes can satisfy the full
four-double marked carrier.  The coefficient contradiction is independent
of the pole triple; the pole triple only selects which Hermite numerator
is used.

## Exact degree-eleven Hermite mate

Put `s=t/A` and

```
R_E(u,t) = u^2-u*(r^4+4*r^2*s+2*s^2)+s^4.
```

This is the resultant of `u-w^4` and `s-w*(w-r)`.  It is degree four in
`t`, and its normalization is the A1 parameter `w`.  Let `K=C(u)`.
In the localization `K(t)[1/(2s+r^2)]`, define

```
d  = 2*s+r^2,
q0 = (u+s^2)/d,
Q  = q0 - R_E/(2*q0*d^2) - R_E^2/(8*q0^3*d^4).
```

The elementary identity

```
q0^2-u = R_E/d^2
```
shows directly that `Q^2 = u (mod R_E^3)`.  On the E normalization,
`q0=w^2`, so `u*Q` is the chosen cusp branch `w^6` to order two.
Changing `Q` to `-Q` changes only the sign of the mate.

For the three ordered triples,

```
D_335=t^3*(t-1)^3,  D_236=t^2*(t-1)^3,  D_344=t^3*(t-1)^4.
```

For `D_m=t^m0*(t-1)^m1`, define the exact polynomial remainder

```
N_m = rem_t( u*Q*D_m, R_E^3 ),       v_m=N_m/D_m.                 (H)
```

The remainder is taken in `K(t)` after inverting the displayed generic
units, and has degree at most eleven because `deg_t(R_E^3)=12`.  If a
mate with the selected pole triple exists, its numerator has degree eleven
and must equal `N_m`: index-three cusp ramification gives the value and
zero first and second derivatives along `R_E`; the unique square-root lift
`Q (mod R_E^3)` gives exactly those three jets.  Two numerators of degree
at most eleven with the same jets differ by a multiple of `R_E^3`, hence
vanish identically.

Set

```
H_m = N_m' D_m - N_m D_m',
G_m = H_m/(R_E^2*t^(m0-1)*(t-1)^(m1-1)).                         (C)
```

The Hermite construction makes the quotient in (C) exact.  The required
index-two residual critical divisor imposes the additional exact equation
`G_m = c(u)*R_E'(u,t)`, where `R_E'` is the quartic relation of the E'
curve and `c(u)` is nonzero.  A zero leading coefficient or a common
factor of `N_m,D_m` is already a failure of the advertised pole triple.
The checker `check_hermite.sage` evaluates (H)--(C) over `Q(u)` at
`A=r=1` for all three triples; the universal uniqueness argument is the
preceding algebra, not the specialization.

For comparison, the same remainder rule with the simpler control
`R=t^4-u` gives, for `(3,3,5)`,

```
N = (3t^11-3t^10+t^9+3ut^8-18ut^7+18ut^6-6ut^5
     +6u^2t^4-9u^2t^3+9u^2t^2-3u^2t-u^3)/8,
G = (3/8)(5t^4-12t^3+8t^2+2ut-2t-u).
```

For `(2,3,6)` the control remainder cancels `(t-1)^3` and has residual
factor `(t-1)^4`; this is a useful hostile check against silently counting
that control as three simple E' nodes.  These control formulas are not
used as the actual-source proof.

## Residual A1 image and its bidegree

Write `x=z^2=lambda^2+(1-lambda^2)t`.  Splitting `U` into even and odd
parts gives the exact E' image equation

```
F(u,t) = (u - (x^2-2*x+6*lambda^2-(7/3)*lambda^4))^2
         - (16*lambda^2/9)*x*(3-x)^2 = 0.                       (A1)
```

It has bidegree `(deg_t,deg_u)=(4,2)`.  The direct resultant of
`U(z)-u,k(z)-t` equals `F/(1-lambda^2)^4`, so (A1) is not a guessed
elimination.  Since `lambda !=0`, the generic inverse

```
z = (u-(x^2-2*x+6*lambda^2-(7/3)*lambda^4))
    / ((4*lambda/3)*(3-x))
```
shows `C(u,t)=C(z)`; the residual image is birational to the A1 curve.
Its unique projective point at infinity is `z=infinity`, where
`t~z^2/(1-lambda^2)` and `u~z^4`.  This is the residual A1 condition and
also records the infinity intersection multiplicity used next.

The same-Z marked strict-transform calculation gives the necessary
infinity budget

```
C(z) := R_E(U(z), k(z)) has degree at most four in z.                (I)
```

Here finite zeros are the allowed images of the four terminal attachments;
all remaining intersection multiplicity is at the single A1 infinity
place.  This is the source-specific input.  Dropping (I) would retain
only a rational generic mate and would not prove a four-double statement.

## Exact coefficient contradiction

Put `eta=(1/(1-lambda^2))/A`, so `k/A=eta*(z^2-lambda^2)`.  Expanding
`C(z)` in (I), only the first four coefficients needed for the degree
budget are

```
[z^8] C = (eta-1)^2*(eta+1)^2,
[z^7] C = (8 lambda/3)*(eta-1)*(eta+1),
[z^6] C = -(4/9)*(9 eta^4 lambda^2-9 eta^2 lambda^2
                  -9 eta^2+9 eta r^2-4 lambda^2+9),
[z^5] C = (8 lambda/3)*(-2 eta^2 lambda^2-3 eta^2
                  +2 eta r^2+5).
```

Because `lambda !=0`, (I) first gives `eta^2=1`; then `[z^6]C=0`
gives

```
eta*r^2 = 4 lambda^2/9.                                           (1)
```

Using (1) and `eta^2=1` in `[z^5]C=0` gives

```
lambda^2=9/5.                                                     (2)
```

On the other hand,

```
U(lambda)=(8/3)*lambda^2*(3-lambda^2),
```

while (1) and `eta^2=1` give `r^4=16 lambda^4/81`.  The common-fibre
condition `r^4=U(lambda)` therefore gives

```
lambda^2=81/29.                                                   (3)
```

Equations (2) and (3) are incompatible.  The exact checker independently
constructs the Sylvester resultant for (A1), verifies the four displayed
coefficient factors, and checks that the two linear equations in
`lambda^2` have gcd one.

## Scope and first missing bridge

This is a cross-check for the current four-double h-quadratic classes.  It
uses the marked A1 normal forms, the common-fibre incidence, and the
same-Z degree-four infinity budget (I).  It is not a proof for arbitrary
quartic E/E' embeddings or for the generic rational mate control.  The
latter has no polynomial residual A1 image and cannot serve as a
countermodel here.

If (I) or `r^4=U(lambda)` is removed from the reviewed source adapter, the
coefficient contradiction no longer applies; that is the first bridge to
re-audit.  Under the stated four-double adapter both conditions are
necessary, so the contradiction is uniform in the three pole partitions.
