# R26 — second Q18 layer and the double-root Hermite divisor

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note continues from `03-f2-k6-deep-elimination-robust-normal-form.md`. The first `Q18` residue already forced the cusp congruences

```text
sigma | U,
sigma | V,
```

where

```text
U = 3 lambda_P s - h^2,
V = 27 lambda_P^2 P12 - h^3,
W = V - 3 h U,
```

and `sigma=rad(r)`. The present calculation consumes the **second** `Q18` layer. It does not use a carrier over-approximation or a second-edge endpoint.

The result is a new exact Hermite condition supported only at the double roots of the primitive quartic.

## 1. Exact second-layer extraction

After

```text
P14=r^2 h,
P13=r s,
```

the corrected literal `Q18` expression has denominator `r^2`. Write its numerator, ignoring the nonzero global scalar denominator and the harmless factor `-lambda_Q`, as `I7`. Direct expansion gives

```text
I7 = 5 w F7 + r G7,
```

with the first residue

```text
F7 = h F6 + 3 U^2 W,
F6 = W^2 - 3 U^3.
```

The only part of `G7` needed at the second layer is

```text
G7 mod r = -810 lambda_P^3 w P11 W.
```

Since first-layer polynomiality already gives `r | F7`, put

```text
H7 = F7/r.
```

Then `r^2 | I7` is equivalent to

```text
boxed:
r | H7 - 162 lambda_P^3 P11 W.
```

The factors of `w` can be cancelled because every root of `r` is nonzero.

This is the exact second `Q18` Hermite condition. It is stronger than the root-value cusp equations and is the first place where `P11` can enter the robust global system.

## 2. Separate simple and double roots canonically

All roots of `r` have multiplicity one or two. Let

```text
d = product of the double roots,
tau = product of the simple roots,
```

up to nonzero scalar units, so that

```text
sigma = d tau,
r = d^2 tau,
gcd(d,tau)=1.
```

Thus

```text
S22 : deg d=2, tau=1,
S211: deg d=1, deg tau=2.
```

From the cusp congruences write

```text
U = d tau u,
W = d tau v.
```

Since `V=W+3hU`, the same factor also divides `V`. Substitution into `F7` gives

```text
F7 = d^2 tau^2 B,
```

where

```text
B = h(v^2 - 3 d tau u^3) + 3 d tau u^2 v.
```

Therefore

```text
H7 = tau B.
```

The second-layer condition becomes

```text
r | tau(B - 162 lambda_P^3 d P11 v).
```

Using `r=d^2 tau` and `gcd(d,tau)=1`, this is exactly

```text
boxed:
d^2 | B - 162 lambda_P^3 d P11 v.
```

This is a useful structural simplification: **the second `Q18` layer is supported only on the double-root divisor `d`; all simple roots have disappeared from the obstruction.**

## 3. Zeroth and first Hermite consequences at a double root

Let `alpha` be a root of `d`. Since `d` is squarefree, `d'(alpha) != 0`, and `tau(alpha) != 0`.

Reducing the boxed divisibility modulo `d` gives

```text
h v^2 = 0  mod d.
```

Equivalently,

```text
boxed:
d/gcd(d,h) | v.
```

Thus every double root at which `h` is nonzero forces an additional zero of `v`.

There is a second gain. Suppose

```text
h(alpha) != 0.
```

Then `v(alpha)=0`. Differentiate

```text
X = B - 162 lambda_P^3 d P11 v.
```

and evaluate at `alpha`. All terms containing `v(alpha)` or `d(alpha)` disappear, leaving

```text
X'(alpha)
 = -3 h(alpha) d'(alpha) tau(alpha) u(alpha)^3.
```

The requirement `d^2 | X` gives `X'(alpha)=0`, hence

```text
boxed:
u(alpha)=v(alpha)=0.
```

Therefore, if

```text
e = d/gcd(d,h),
```

then globally

```text
boxed:
e | u,
e | v.
```

In particular, if `gcd(d,h)=1`, then `d|u,v`, and the radical cusp congruences upgrade to the full quartic:

```text
boxed:
r | U,
r | V,
r | W.
```

Equivalently,

```text
3 lambda_P s = h^2 mod r,
27 lambda_P^2 P12 = h^3 mod r.
```

This is a strict strengthening of note 03 on the generic `h`-nonvanishing double-root locus.

## 4. Exact jet on the h-contact locus

If instead

```text
h(alpha)=0,
```

the derivative condition does not disappear; it becomes a finite Hermite equation. Direct differentiation gives

```text
X'(alpha)
 = v(alpha) [
     h'(alpha) v(alpha)
     + 3 d'(alpha) tau(alpha) u(alpha)^2
     - 162 lambda_P^3 d'(alpha) P11(alpha)
   ].
```

Hence each `h`-contact double root obeys the exact dichotomy

```text
v(alpha)=0,
```

or, when `v(alpha) != 0`,

```text
boxed:
162 lambda_P^3 d'(alpha) P11(alpha)
 = h'(alpha)v(alpha)
   + 3 d'(alpha)tau(alpha)u(alpha)^2.
```

So the apparent escape `h(alpha)=0` is not a free branch: it transfers the second `Q18` obstruction into an explicit `P11` Hermite value.

## 5. Finite surviving contact classes

The old four decorated robust/deep strata are obsolete after note 03. The present step further organizes the two surviving root partitions by the contact divisor

```text
g = gcd(d,h).
```

Because `deg h<=3`, only the following finite cases remain:

```text
S22 : deg d=2, deg g=0,1,2,
S211: deg d=1, deg g=0,1.
```

On `d/g`, full-order cusp lifting is forced (`u=v=0` rootwise). On `g`, either the same lifting occurs through `v=0`, or the displayed exact `P11` jet is forced.

This is now the correct finite Hermite frontier. A generic full-band Groebner system is unnecessary at this stage.

## 6. Next producer

The next highest-value calculation is the **next literal residue after imposing the full second-Q18 condition**:

1. parameterize the five contact classes above;
2. substitute the forced `u,v` divisibilities and the `P11` Hermite values;
3. compute the first `Q17` residue (or, if algebraically smaller, the remaining derivative layer of `Q18`) using the literal band degree bounds;
4. eliminate each class by an exact resultant/cokernel, or reconstruct an exact survivor and continue only that survivor.

A particularly important branch is `gcd(d,h)=1`, where the cusp congruences already lift from `sigma` to the full quartic `r`. That branch should be attacked first.

The checker `check_f2_second_q18_hermite.py` verifies the numerator decomposition, the coefficient `162`, the `d^2` reduction, and the two local Hermite formulas exactly. It does not prove the imported complete-chain classification or unrestricted JC2.
