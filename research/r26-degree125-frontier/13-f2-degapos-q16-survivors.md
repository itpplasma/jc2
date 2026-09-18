# R26 — all `deg a>0` Q16 classes have exact native survivors

18 September 2026. **AUTHOR-PROOF + exact scoped controls.** Terminal verdict: **OPEN**.

This note returns to the finite `deg a>0` packet isolated by the global Q17/Q16 collapse. It derives the missing discriminant-zero local residues and gives an explicit exact native row-system survivor in each remaining combinatorial class:

```text
S22 : deg a=2,
S22 : deg a=1,
S211: deg a=1.
```

Therefore Q16 does not exclude any `deg a>0` class. Together with note 12, this exhausts Q16 as a producer for Family F2. The next useful mechanism must cross to Q15 with the new local factors retained, or use genuinely nonzero Keller/end-point information; repeating abstract native-interpolation tests at Q16 is now closed.

The witnesses below are row-system controls, not Keller maps.

## 1. Standing Q17/Q16 quotient

Retain

```text
r=d^2 tau,
A=U^2/r,
Y=hU/r,
Z=W/r,
hA=UY,
X=81 lambda_P^3 P11.
```

At `lambda_P=1` the reduced Q17 equation is

```text
Q8(X)=X^2-(3A+2hZ)X+L8,

L8=3A^2-3hYA+6hAZ-UZ^2+h^2Z^2,

r | Q8(X).
```

The exact normalized Q16 numerator through the last nonregular layer is

```text
N16 = F9
 -1458 P11 r (3U^2h-UW+Wh^2)
 +2187 r^2/w (3P10 U^2+2P10 Wh+27P11^2 h w)
 -13122 r^3/w (27P10P11+P9W),
```

with

```text
F9=
81U^4h-36U^3W-27U^3h^3+81U^2Wh^2
-27UW^2h+W^3+9W^2h^3.
```

Since `r(0)!=0`, `w` is a unit along `r=0`; Q16 polynomiality is equivalently

```text
r^4 | w N16.
```

## 2. The missing discriminant-zero local residues

Two local formulas complete the earlier U-simple analysis.

### Simple root of `r`

Normalize locally

```text
r=e,
U=e u,
W=e z,
h=h0,
X=h0 z+x1 e+... .
```

The Q17 value equation gives the displayed value of `X`. Direct expansion of the complete `N16` gives

```text
[e^3]N16=(z-3h0u)^3.
```

Since `Y=hU/r=h0u` and `Z=W/r=z`, Q16 forces

```text
boxed: Z=3Y
```

at every simple root. Globally,

```text
boxed: tau | (Z-3Y).
```

This is distinct from the U-simple double-root condition

```text
boxed: a | (2Z-3Y).
```

There is no contradiction between them: they live on disjoint squarefree factors.

### Full-U-order double root

Normalize

```text
r=e^2,
U=e^2 u,
W=e^2 z,
h=h0,
X=h0 z+delta e+... .
```

Then the first remaining Q16 coefficient is

```text
boxed:
[e^6]N16=(z-3h0u)^3+9h0 delta^2.
```

Thus the discriminant-zero double-root cell is itself a local cusp. If `h0!=0`, it is soluble over `C`; if `h0=0`, it forces `z=0`. At the next order,

```text
boxed:
[e^7]N16=
18 delta/w0 *(-3h0u^2 w0-243P10+u w0 z).
```

Off the singular subcell `delta=0`, this is the expected `P10` pivot. The adjacent checker verifies both identities directly from the complete normalized numerator.

## 3. Exact survivor: `S22`, `deg a=2`

Let

```text
d=(w-1)(w-2),
r=d^2,
h=d,
U=d,
W=(3/2)r.
```

Then

```text
A=Y=1,
Z=3/2,
a=d,
deg a=2.
```

Choose

```text
t=(3+i sqrt(3))/2,
```

so `t^2-3t+3=0`, and set

```text
X=
(3/2-i sqrt(3)/4)w^2
+(-9/2+3i sqrt(3)/4)w
+9/2,

P10=-i sqrt(3) w/1944,
P9=0.
```

Exact polynomial division gives

```text
r | Q8(X),
r^4 | w N16.
```

The native degrees are far below their literal limits.

## 4. Exact survivor: `S22`, `deg a=1`

Take

```text
r=(w-1)^2(w-2)^2,
h=w-1,
U=(w-1)(w-2)^2,
W=(3/2)r.
```

Here `w=1` is U-simple and `w=2` has full U-order, so `a=w-1`. The full-U local cusp is solved with

```text
delta=sqrt(6)/4.
```

An exact Hermite interpolation for the Q17 class is

```text
X=
 (sqrt(6)/4-i sqrt(3)/4) w^3
+(-sqrt(6)+3/2+7i sqrt(3)/4) w^2
+(-9/2+5sqrt(6)/4-4i sqrt(3)) w
-sqrt(6)/2+9/2+3i sqrt(3).
```

Take

```text
P10=
 (sqrt(6)/243+i sqrt(3)/486) w^2
+(-sqrt(6)/108-7i sqrt(3)/1944) w
+5sqrt(6)/972+i sqrt(3)/972,

P9=0.
```

Again, exactly,

```text
r | Q8(X),
r^4 | w N16.
```

This supplies an explicit native survivor of the previously unresolved full-U discriminant-zero double-root cell.

## 5. Exact survivor: `S211`, `deg a=1`

Take

```text
r=(w-1)^2(w-2)(w-3),
h=w-1,
U=(w-1)(w-2)(w-3),
A=(w-2)(w-3),
Y=1.
```

Choose

```text
Z=3-(3/4)(w-2)(w-3),
W=rZ.
```

Then

```text
Z(1)=3/2,
Z(2)=Z(3)=3,
```

so the U-simple condition `2Z=3Y` holds at the double root while the new simple-root condition `Z=3Y` holds at both simple roots.

With the same `t=(3+i sqrt(3))/2`, take

```text
X=
(-3/4-i sqrt(3)/8)w^3
+(6+5i sqrt(3)/4)w^2
+(-51/4-31i sqrt(3)/8)w
+21/2+15i sqrt(3)/4,

P10=
(1/162+7i sqrt(3)/3888)w
+1/324+i sqrt(3)/972,

P9=0.
```

Exact division gives

```text
r | Q8(X),
r^4 | w N16.
```

Thus the `[2,1,1]`, `deg a=1` class also survives Q16 natively.

## 6. Native support check

For each witness reconstruct

```text
s=(U+h^2)/3,
P12=(W+3hU+h^3)/27,
P11=X/81.
```

The exact checker verifies

```text
deg h <=3,
deg s <=7,
deg P11 <=11,
deg P10 <=12,
deg P12 <=12.
```

Hence these are not abstract Artin classes outside the source support; they have literal polynomial representatives in every band used by Q17/Q16.

## 7. Strategic consequence

The complete Q16 class table is now closure-compatible:

```text
a=1                 closed-compatible (notes 08--12),
S22, deg a=2         explicit exact survivor,
S22, deg a=1         explicit exact survivor,
S211, deg a=1        explicit exact survivor.
```

The new universal information retained for the next row is

```text
a | (2Z-3Y),
tau | (Z-3Y),
```

plus the full-U double-root cusp

```text
(Z-3Y)^3+9h delta^2=0.
```

Q16 itself is no longer a plausible terminal producer. The next mathematically justified attack is Q15 on the `deg a>0` packet, with these factors imposed from the start. If Q15 again gives only native pivots, the zero-row mechanism should be stopped rather than extended mechanically: note 12's simultaneous-polynomial common-power control already shows that a universal contradiction from zero rows alone cannot distinguish Keller from Jacobian-zero common powers. At that point the attack must incorporate the first nonzero Keller row `E_36=-kappa` or another instance-varying endpoint invariant.

JC2 remains **OPEN**.
