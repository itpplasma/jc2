# R26 — `a=1` Q13 zero-`z` lift and local cusp

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note consumes the zero-`z` frontier left by `10-f2-a1-q13-contact-nonzero.md`. It does not close Family F2, but it produces one further global divisibility and reduces the remaining non-contact Q13 condition to an explicit cusp equation.

## 1. Standing global lifts

Retain

```text
r=d^2 tau,        sigma=d tau,
gcd(d,tau)=1,
U=r u,
R=3hu-v=d tau rho,
z=d z1,
E=r z1,
b=d/gcd(d,h),
b|rho.
```

The previous Q15/Q13 work also gives

```text
sigma | F10,
F10 := 243 lambda_P^4 P10 + w h z1.
```

Write

```text
F10 = sigma K10.
```

No conclusion below treats a row-system witness as a Keller map.

## 2. Non-contact double roots force one more `P10` order

Let `alpha` be a root of `b`. Then `alpha` is a double root of `r` and

```text
h(alpha) != 0.
```

Put `q=w-alpha`, `d=d1 q+O(q^2)`, `tau=t0+O(q)`, with `d1,t0!=0`. Since `b|rho`, the quotient

```text
rhobar := R/r
```

is regular at `alpha`. The full lift gives `E=r z1`.

Insert these data into the exact transported depth-twelve coefficient

```text
Q13 = lambda_Q w^2 r^5 [T^12](
        A^(5/3)
       -eta/(3wr) T^5 A^(4/3)
       +xi/(w^2r^2) T^10 A).
```

The first possible Laurent pole is `q^-4`. Direct expansion gives

```text
boxed:
[q^-4] Q13
 = 5 lambda_Q h(alpha)^2 K10(alpha)^2
   /(3^14 d1^4 lambda_P^12 t0).
```

All displayed denominator factors are units. Therefore Q13 polynomiality forces

```text
K10(alpha)=0
```

at every root of `b`. Since `b` is squarefree,

```text
boxed: b | K10.
```

Equivalently, the old congruence lifts to

```text
boxed:
sigma b | 243 lambda_P^4 P10 + w h z1.
```

This is a genuine new global divisor. At a contact root (`h(alpha)=0`) the `q^-4` coefficient vanishes identically, so this extra order is specifically a non-contact statement.

## 3. The remaining non-contact Q13 value is a cusp

At a non-contact root, after `K10(alpha)=0`, put

```text
theta = (K10/d)(alpha),
rhobar = (R/r)(alpha),
C = z1(alpha) - h(alpha) rhobar + 3 u(alpha)^2,
X = 3^7 lambda_P^5 P9(alpha)/alpha.
```

The `q^-3` layer vanishes after the preceding lift. The next pole is `q^-2`, with coefficient

```text
boxed:
[q^-2] Q13
 = 5 lambda_Q alpha^2
   /(3^16 d1^2 lambda_P^12 t0)
   * (Y^2 + C^3),
```

where

```text
Y = X - 3 h(alpha) theta/alpha
      + 3 u(alpha) (C-u(alpha)^2).
```

Thus every non-contact double root satisfies the exact local cusp equation

```text
boxed: Y^2 + C^3 = 0.
```

As a quadratic equation for `X`, its discriminant is

```text
boxed: -4 C^3.
```

This is not a contradiction over `C`. If `C!=0`, the two `P9(alpha)` values are simple and the next Hermite equation has a `P9'` pivot. If `C=0`, the value equation has the unique cusp value `Y=0`; that singular Hermite cell must be kept rather than divided away.

The literal `P9` band has ample finite interpolation room, so the non-singular cusp values are closure-compatible at Q13. This is a local/native interpolation statement only; it does not reconstruct an exact Keller pair.

## 4. Contact zero-`z` cells are different

At a contact double root, `h(alpha)=0` and the new `q^-4` square gives no information on `K10`. The leading zero-`z` Q13 value equation is still quadratic in `P9(alpha)` with nonzero quadratic coefficient, so there is no universal pointwise contradiction at that layer. Its degenerate Hermite subcells remain open.

Consequently Q13 does **not** close `a=1`; it sharpens the global data to

```text
r|E,
b|rho,
sigma b | 243 lambda_P^4 P10 + w h z1,
```

plus the non-contact local cusp `Y^2+C^3=0`.

## 5. Strategic consequence

The highest-value continuation is no longer the already-consumed Q13 value equation. It is the first layer that can distinguish the singular cusp/contact cells from ordinary interpolation:

1. carry the lifted `P10` congruence into the complete Q12 coefficient;
2. on non-contact roots, quotient by the Q13 cusp before using any `P8` pivot;
3. on contact roots, keep the free `K10` value and analyze the degenerate Q13/Q12 Hermite pair without dividing by `h`;
4. if Q12 is closure-compatible, return immediately to the finite `deg a>0` Q16 classes rather than marching blindly down the F2 staircase.

The adjacent checker reconstructs the normalized depth-twelve series and verifies the `q^-4` square, the absence of a `q^-3` pole after its lift, the normalized cusp form, and its discriminant. Universal claims remain AUTHOR-PROOF.
