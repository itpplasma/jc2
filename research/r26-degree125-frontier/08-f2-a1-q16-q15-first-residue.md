# R26 — `a=1` Q16 closure and first depth-ten Q15 lift

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note consumes the highest-priority class in the global Q17/Q16 packet,
namely `a=1`. In this class the previous note gives

```text
r | U,
r | V,
r | W.
```

The remaining Q16 discriminant-zero cells are closure-compatible in the literal
source bands. At the next row, Q15, the first multiplicity condition forces a
new full-radical divisibility

```text
rad(r) | 3 h u-v.
```

The depth-ten homogeneous resonance does not weaken this conclusion. Its
literal band direction is exactly a target shear `Q -> Q+gamma P`, so it is a
legal gauge direction and enters only as a polynomial `r^3` term.

No fixed-degree exclusion, unrestricted proof, or counterexample is claimed.

## 1. Working packet

Retain

```text
r=d^2 tau,
sigma=d tau=rad(r),
gcd(d,tau)=1,
```

where `d` is the squarefree double-root divisor and `tau` the squarefree
simple-root divisor. In the class `a=1`, write

```text
U=r u,
W=r v.
```

Then

```text
s=(h^2+r u)/(3 lambda_P),
P12=(h^3+r(v+3hu))/(27 lambda_P^2).
```

Put

```text
X=81 lambda_P^3 P11,
E=h v-X,
R=3 h u-v.
```

The global Q17 quadratic specializes exactly to

```text
r | E^2.
```

Since every root multiplicity of `r` is one or two,

```text
sigma | E.
```

Write `E=d tau z`. This uses only `r|U,W`; it does not require
`gcd(d,h)=1`.

## 2. The final Q16 layer

Substitution into the literal depth-nine row gives, after the two automatic
powers of `r` are removed,

```text
M16
 = 9 h E^2
   + r[-R^3+E K]
   + r^2 C2,
```

up to the fixed harmless nonzero normalization used by the existing Q16
checker, where

```text
K = 4374 lambda_P^4 P10/w +18 u R.
```

After `r=d^2 tau` and `E=d tau z`, Q16 polynomiality is equivalent to

```text
d^2 tau | Phi,
```

with

```text
Phi = 9 h tau z^2 -R^3 +d tau z K.
```

Thus the discriminant-zero cells in `a=1` have no hidden extra Q16 equation:
they are exactly this finite Hermite packet.

At a simple root, `tau|Phi` gives

```text
tau | R.
```

At a double root `alpha`, the value condition is

```text
R(alpha)^3 = 9 h(alpha) tau(alpha) z(alpha)^2.
```

If `z(alpha)!=0`, the derivative equation has the nonzero `P10(alpha)`
coefficient

```text
4374 lambda_P^4 d'(alpha) tau(alpha) z(alpha)/alpha,
```

so it fixes one value of `P10`. If `z(alpha)=0`, the value equation gives
`R(alpha)=0` and the derivative equation is automatic.

There is no native interpolation obstruction here. The literal degree-75
source support gives

```text
p4 = w^3 P11,  deg P11<=11,
p5 = w^2 P10,  deg P10<=12.
```

Hence every class modulo the quartic `r` has a legal `P11` representative,
and the at-most-two double-root `P10` values can be interpolated inside the
literal `P10` band. This closes the `a=1` Q16 question as
**CLOSED-COMPATIBLE**, not as an exclusion.

An exact source-band witness exists for both root partitions. Set, after
rescaling `lambda_P=lambda_Q=1`,

```text
h=u=1,   v=3,   z=0,
s=(r+1)/3,
P12=(6r+1)/27,
P11=1/27,
P10=P9=...=0,
eta=0,
```

and take either

```text
r=((w-1)(w-2))^2
```

or

```text
r=(w-1)^2(w-2)(w-3).
```

The literal Q17, Q16 and Q15 bands are polynomial in both cases. These are
row-system witnesses, not Keller maps.

## 3. Depth ten: the new resonance is target-shear gauge

The exact transport variable from the preceding note is

```text
zeta = t^5/(c Ahat^(1/3)),
c=w r,
```

and the zero-row transport operator annihilates `zeta`. Thus at depth ten the
new homogeneous freedom is the `zeta^2` coefficient. Solving

```text
L=5 log Ahat-3 log Bhat
```

shows that, after absorbing the determined `eta^2` contribution into the new
free scalar, the depth-ten literal band may be written

```text
Q15 =
 lambda_Q w^2 r^5 (
   [T^10] Ahat^(5/3)
   - eta/(3 w r) [T^5] Ahat^(4/3)
   + xi/(w^2 r^2)
 ).
```

The new term is exactly

```text
delta Q15 = xi lambda_Q r^3.
```

On the raw series this is the depth-ten kernel `span((wr)^3)`. It is precisely
the effect of the legal target shear

```text
Q -> Q + gamma P,
gamma = xi lambda_Q/lambda_P
```

on the depth-ten band. Therefore this resonance can be gauged to zero and,
more importantly, it cannot cancel any pole or root residue.

## 4. First Q15 residue

Substitute the `a=1` variables into the exact Q15 expression. Its numerator
gains two powers of `r`; write the remaining factor as `M15`. Q15
polynomiality requires

```text
r^3 | M15.
```

Before using Q16, its first two `r` layers are

```text
[M15]_{r^0}
 = 45 lambda_Q w^2 h^2 E^2,
```

and

```text
[M15]_{r^1}
 = 5 lambda_Q w (
    -9 E^2 u w
    +4374 E P10 h lambda_P^4
    +3 E R^2 w
    +18 E R h u w
    -R^3 h w
   ).
```

Now set

```text
r=d^2 tau,
E=d tau z,
Phi=d^2 tau phi.
```

Use the Q16 quotient to eliminate

```text
R^3 = 9 h tau z^2 +d tau z K -d^2 tau phi.
```

Exact reduction gives

```text
M15 = -lambda_Q d^3 tau^2 H
```

and Q15 requires

```text
d^3 tau | H.
```

The first double-root residue is

```text
boxed:
H = -15 R^2 w^2 z  mod d.
```

Let `alpha` be a root of `d`. Since `alpha!=0`, if `R(alpha)!=0` then the Q15
residue forces `z(alpha)=0`. But the Q16 value equation then forces
`R(alpha)^3=0`, a contradiction. Hence

```text
d | R.
```

Together with the simple-root Q16 condition `tau|R` and `gcd(d,tau)=1`,

```text
boxed:
sigma=rad(r) | R=3 h u-v.
```

This is a strict new source divisibility produced by Q15. It is independent of
the depth-ten shear gauge.

## 5. The next two exact residues

Write

```text
R=d tau rho.
```

Then the `d^1` and `d^2` coefficients of `H` are respectively

```text
5(
 -531441 lambda_P^8 P10^2
 -h phi w^2
 +9 tau u w^2 z^2
),
```

and

```text
15 tau w(
 -1458 lambda_P^4 P10 rho u
 +4374 lambda_P^5 P9 z
 -rho^2 tau w z
 +12 u^3 w z
).
```

Because Q15 requires `d^3 tau|H`, these are the next Hermite obligations. The
second one has a `P9` pivot exactly on the `z!=0` branch, while the `z=0`
branch loses that pivot and should be separated before any larger elimination.

The next attack should therefore consume the `d^1` equation with the Q16
quotient `phi`, split `z=0` versus `z!=0`, use the explicit `P9` pivot on the
nonzero branch, and compute the remaining `d^2/d^3` condition on the zero
branch. Only after the `a=1` class is exhausted should the calculation return
to `deg a>0` Q16 cells.

The checker `check_f2_a1_q16_q15.py` verifies the literal depth-ten band, the
target-shear direction, the Q16 reduction, the first Q15 residue, the next two
reduced coefficients, native `P11/P10` supports, and exact polynomial row
witnesses for both quartic partitions.

JC2 remains **OPEN**.
