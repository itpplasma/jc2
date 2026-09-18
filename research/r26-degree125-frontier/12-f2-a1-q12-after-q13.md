# R26 — `a=1` Q12 after the Q13 cusp: compatible, staircase stops

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note carries the Q13 zero-`z` lift of note 11 through the complete depth-thirteen coefficient `Q12`. The result is structurally useful but negative for the mechanical staircase: Q12 does not close `a=1`. It gives a clean `P8` pivot on the nonsingular non-contact cusp, upgrades the singular non-contact cusp to first-order double vanishing, and still admits exact contact and common-power controls. Therefore the zero-row descent is stopped here and the frontier returns to the finite `deg a>0` Q16 classes.

No row-system witness below is a Keller counterexample.

## 1. Literal depth thirteen and transport

The next resonance after depth ten is at depth fifteen. Hence through depth thirteen the transported series remains

```text
B
 = A^(5/3)
 - eta/(3c) T^5 A^(4/3)
 + xi/c^2 T^10 A,

c=w r.
```

At depth `d=13` the literal source weight lines still have minima

```text
p_13 = w P2(w),
q_13 = w^3 Q12(w),
```

so

```text
Q12 = lambda_Q w^2 r^5 [T^13] B.
```

No second-edge endpoint is used.

Retain the note-11 non-contact lifts

```text
r=d^2 tau,
U=r u,
R=r rhobar,
E=r z1,
F10=243 lambda_P^4 P10+w h z1=sigma b Kbar,
```

where at a chosen non-contact double root `alpha` the local factor `b` contains `d`. Thus `K10` has one further local zero there.

## 2. Exact non-contact local normal form

Work in the completed local ring at a non-contact double root. Since `d'(alpha)`, `tau(alpha)`, `alpha`, `lambda_P`, and `lambda_Q` are units, take the unit-normalized coordinate

```text
q=d,
tau=w=lambda_P=lambda_Q=1.
```

All conclusions below concern zero/nonzero pivots and vanishing orders and are therefore unchanged by restoring those units.

Use

```text
r=q^2,
R=r rh,
v=3 h u-R,
E=r z,
P11=(h v-E)/81,
s=(h^2+r u)/3,
P12=(h^3+r(v+3hu))/27,
F10=243 P10+h z=q^2 theta.
```

Define the regular local invariants

```text
C = z-h rh+3u^2,
Y = 3^7 P9-3h theta+3u(C-u^2),
F = Y^2+C^3.
```

The Q13 result of note 11 is exactly

```text
Q13_negative = 5/(3^16) * F/q^2.
```

The complete Q12 calculation collapses to

```text
Q12_negative
 = -5/(3^17) * (
       h F/q^4
       + H12/q^2
   ),
```

with

```text
H12 =
  3 C^2 (2 rh u+theta)
 +2 Y (C rh+3 rh u^2+3 theta u-3^8 P8).
```

There are no independent algebraic `q^-3` or `q^-1` terms; odd Laurent terms arise only after the regular coefficient functions are expanded in `q`.

The adjacent checker reconstructs `[T^12]B` and `[T^13]B` from binomial partitions and verifies these identities exactly, with symbolic `eta,xi` retained.

## 3. Nonsingular cusp: `P8` is a genuine Hermite pivot

Q13 polynomiality is

```text
q^2 | F.
```

At a nonsingular cusp value `C(0)!=0`, the equation `F(0)=0` implies `Y(0)!=0`. The `P8` coefficient in `H12` is

```text
-2*3^8 Y.
```

It is therefore a unit. After writing `F=q^2 L`, Q12 polynomiality is

```text
q^2 | h L+H12.
```

Its value and first-Hermite equations determine respectively the value and first derivative of `P8`. The literal depth-seven source band is

```text
p7=w^2 P8(w),
deg P8<=11,
```

so these one-jets at the at-most-two double roots lie well inside native interpolation capacity. Thus the nonsingular non-contact cusp is **CLOSED-COMPATIBLE at Q12**.

## 4. Singular cusp: Q12 forces first-order double vanishing

Now suppose

```text
C(0)=Y(0)=0.
```

Write

```text
C=c1 q+c2 q^2+...,
Y=y1 q+y2 q^2+...,
h=h0+h1 q+...,
h0!=0.
```

At a singular cusp the Q13 condition `q^2|F` is automatic to first order. Q12 requires

```text
q^4 | hF+q^2 H12.
```

The first two coefficients are exactly

```text
[q^2](hF+q^2H12)=h0 y1^2,
```

and, after `y1=0`,

```text
[q^3](hF+q^2H12)=h0 c1^3.
```

Hence

```text
boxed: Y'(alpha)=0,
boxed: C'(alpha)=0.
```

Once these hold, `C,Y=O(q^2)`, so `F=O(q^4)` and `H12=O(q^2)`; Q12 has no further negative Laurent obligation at this root. The singular cell is therefore sharpened, not eliminated.

Equivalently, on any subset of non-contact double roots that lands on the singular cusp, the corresponding local numerators acquire one extra root multiplicity. Because there are at most two double roots and the lower bands are not exhausted by these conditions, this is not by itself a degree contradiction.

## 5. Contact zero-`z` cells remain nonempty

The contact cells cannot be divided by `h` or by the non-contact quotient `R/r`. A direct exact control already shows Q12 cannot remove them universally. In the same normalized completed local ring take

```text
h=q H,
u=0,
R=0,
z1=0,
F10=q K,
P9=H K/729,
P8=P7=0.
```

Substitution into the complete transported `Q13` and `Q12` expressions kills every negative Laurent coefficient. The checker verifies all coefficients `q^-6,...,q^-1` vanish in both rows. Thus the contact zero-`z` locus has exact Q12-compatible points.

This does not claim every contact jet is compatible; it is enough to refute Q12 as a universal contact closer.

## 6. Exact global hostile control: the `a=1` staircase cannot close on zero rows

There is also an original-polynomial control, not merely a completed-local one. Let

```text
w=x y^5,
r(w)=(w-1)^2(w-2)^2,
H=x r(w)+(x y)/3,
P=H^3,
Q=H^5.
```

Then

```text
deg H=25,
deg P=75,
deg Q=125,
J(P,Q)=0.
```

In the toric chart,

```text
t^5 H = w r + (w/3)t,
```

so

```text
A=(1+T/(3r))^3,
B=(1+T/(3r))^5=A^(5/3).
```

Consequently

```text
P14=r^2,
h=1,
U=0,
W=0,
E=0,
F10=0,
C=Y=0
```

and every zero Keller row, including Q13 and Q12, is polynomial. The same construction works with any quartic `r` having `r(0)!=0`, including the `[2,1,1]` root partition.

This is exactly the standing simultaneous-polynomial common-power hostile control: it is not a Keller pair because its Jacobian is zero. Its role is strategic. Any proposed contradiction using only the pre-endpoint zero rows and support properties preserved by this control is invalid unless it visibly uses additional Keller information. Continuing mechanically from Q12 to Q11/Q10 cannot provide a universal `a=1` contradiction of that type.

## 7. Frontier move

The `a=1` staircase has now reached a proved structural dead end at Q12:

```text
nonsingular non-contact cusp -> P8 one-jet pivot;
singular non-contact cusp    -> C'=Y'=0, compatible;
contact zero-z cells          -> exact compatible controls;
common-power polynomial pair  -> survives all zero rows.
```

Therefore the next highest-value work is the finite `deg a>0` Q16 packet already isolated in note 05:

```text
S22:  deg a=1,2,
S211: deg a=1.
```

The first task there is to combine the U-simple `P10` unit pivots with the discriminant-zero local factors in one literal CRT/native-support calculation. Because `r` is quartic while the literal `P11` and `P10` bands have degree at least eleven and twelve respectively, any obstruction must come from the lower-data discriminant-zero equations themselves, not from inability to represent a residue class modulo `r`.

JC2 remains **OPEN**.
