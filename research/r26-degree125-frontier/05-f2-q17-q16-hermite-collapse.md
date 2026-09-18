# R26 — Q17/Q16 Hermite collapse and the discriminant-zero frontier

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note continues from `04-f2-second-q18-hermite.md`.  The second `Q18`
layer left five classes indexed by contact of `h` with the double-root
divisor.  The next two literal rows sharpen that picture substantially.
The depth-nine row `Q16` first forces the cusp variable `W` to lift through
the full multiplicity of every root of the primitive quartic.  This makes the
old `P11` escape at an `h`-contact double root disappear.  After that lift,
the depth-eight row `Q17` reduces to one quadratic over `C[w]/(r)`, and the
first `Q16` Hermite residue is nontrivial only at double roots where `U` has
*exactly* order one.

No second-edge endpoint is used below.  In particular, the final `P10`
condition is retained as a native-support/interpolation obligation rather than
being declared globally solvable.

## 1. Working packet

The established robust source data are

```text
r=d^2 tau,                 sigma=d tau=rad(r),
gcd(d,tau)=1,
P14=r^2 h,                 deg h<=3,
P13=r s,                   deg s<=7,
```

and

```text
U=3 lambda_P s-h^2,
V=27 lambda_P^2 P12-h^3,
W=V-3hU,
sigma|U,
sigma|W.
```

Here `d` is squarefree and cuts out the double roots of `r`.  Note 04 proved
that at a double root `alpha` with `h(alpha)!=0`, both `U` and `W` already
have order at least two.  At an `h`-contact double root it left an alternative
in which `W` had only its radical zero and `P11(alpha)` was fixed by a Hermite
equation.

The first unsupported implication at the start of this note is whether that
`W`-simple alternative survives the next literal rows.

## 2. The literal Q16 leading layer kills W-simple h-contact roots

Before the second resonance at depth ten, the transported first resonance is

```text
B=A^(5/3) - eta/(3 w r) T^5 A^(4/3) + O(T^10).
```

Thus the literal depth-nine coefficient is obtained from

```text
Q16=lambda_Q w r^5 (
      [T^9] A^(5/3)
      -eta/(3wr) [T^4] A^(4/3)).
```

Its denominator is `r^4`.  Normalize its numerator by the harmless nonzero
factor `-5 lambda_Q w`.  The `r^0` term is

```text
F9 =
 81 U^4 h
-36 U^3 W
-27 U^3 h^3
+81 U^2 W h^2
-27 U W^2 h
+W^3
+9 W^2 h^3.
```

The next layer is

```text
-1458 lambda_P^3 P11 r
    (3U^2h-UW+Wh^2),
```

and every still later displayed layer carries at least `r^2`.

Let `alpha` be a double root with `h(alpha)=0`.  Put a local parameter `z`
with

```text
ord r=2,
ord h>=1,
ord U>=1.
```

If `ord W=1`, then the monomial `W^3` in `F9` has local order exactly three.
Every other monomial of `F9` has order at least four, the `r^1` layer starts
at order at least four, and all later layers start still higher.  Hence there
is a unique order-three term.  It cannot be cancelled, whereas polynomiality
of `Q16` requires the numerator to be divisible by `r^4`, i.e. to have local
order at least eight.

Therefore

```text
boxed:
ord_alpha W>=2
```

at every `h`-contact double root as well.

At the noncontact double roots this was already forced by note 04, and at a
simple root the radical congruence already gives the required single zero.
Consequently the local statements globalize to

```text
boxed:
r | W.
```

The same case split gives a second global divisibility.  At a noncontact
double root note 04 gives `ord U>=2`; at an `h`-contact double root the product
`hU` has order at least two; at a simple root `sigma|U` is enough.  Thus

```text
boxed:
r | hU.
```

Finally `sigma|U` and the fact that all root multiplicities of `r` are at most
two imply automatically

```text
boxed:
r | U^2.
```

Define the polynomial quotients

```text
A = U^2/r,
Y = hU/r,
Z = W/r.
```

They satisfy the exact syzygy

```text
h A = U Y.
```

After these lifts the second-Q18 condition of note 04 is automatically
satisfied: both `F7` and the `P11 W r` term are already divisible by `r^2`.
Thus the former `P11` contact jet is no longer a surviving branch condition.

## 3. Q17 is one quadratic over C[w]/(r)

Normalize the exact depth-eight numerator by `5 lambda_Q w`.  Its first three
`r` layers are

```text
N17 = F8
 -81 lambda_P^3 P11 r (3U^2+2Wh)
 +243 lambda_P^4 r^2/w
      (2 P10 W+27 lambda_P^2 w P11^2)
 +O(r^3),
```

where

```text
F8 =
 3U^4-3U^3h^2+6U^2Wh-UW^2+W^2h^2.
```

Using `U^2=rA`, `hU=rY`, `W=rZ`, one has exactly

```text
F8=r^2 L8,
```

with

```text
L8 =
 3A^2
-3hYA
+6hAZ
-UZ^2
+h^2 Z^2.
```

Put

```text
X=81 lambda_P^3 P11.
```

Since `Q17` has denominator `r^3`, its first residue is therefore the single
quadratic congruence

```text
boxed:
X^2-(3A+2hZ)X+L8 = 0 mod r.
```

Its discriminant is

```text
Delta =
-3A^2+12AhY-12AhZ+4UZ^2.
```

Using `hA=UY`, equivalently

```text
boxed:
Delta = -3A^2+12UY^2-12UYZ+4UZ^2.
```

This quadratic has no intrinsic local-Artin obstruction:

- at a simple root of `r`, `U=A=0` in the residue field, so `Delta=0`;
- at a double root with `ord U>=2`, `U=A=0` in the length-two local algebra,
  so again `Delta=0`;
- at a double root with `ord U=1`, `A(alpha)!=0` and the constant term is
  `-3A(alpha)^2!=0`, hence `Delta` is a unit and has a square root in
  `C[epsilon]/(epsilon^2)`.

By the Chinese remainder decomposition of `C[w]/(r)`, `Delta` is a square in
the abstract Artin quotient, so the displayed quadratic has a residue-class
solution for `X` there.  This is a **closure-compatible local statement**, not
a native-support theorem for `P11`: one must still respect the literal source
band when converting an abstract residue class into an actual coefficient.
Accordingly, `Q17` alone is not a contradiction and should not be attacked by
a large generic Groebner computation.

## 4. First Q16 Hermite residue

Continue with the same quotients and `X`.  Divide the exact `Q16` numerator by
`r^2` and reduce modulo `r`.  Up to a nonzero scalar, polynomiality forces

```text
boxed:
r | H16,
```

where

```text
H16 =
 9A^2 h
-4AUZ
-6AXh
+2UXZ
+X^2h
-2XZh^2
+Z^2h^3.
```

At a simple root this is automatic after the `Q17` quadratic: there
`A=U=0` and `Q17` gives `X=hZ`, so `H16=h(X-hZ)^2=0`.

At a double root with `ord U>=2` it is likewise automatic in the residue
field: `A=U=0` and again `X=hZ`.

The only nontrivial first residue occurs at a double root `alpha` with

```text
ord_alpha U=1.
```

Then `r|hU` forces `h(alpha)=0`, while `A(alpha)!=0`.  Put

```text
t = X(alpha)/A(alpha).
```

The `Q17` quadratic becomes

```text
t^2-3t+3=0.
```

In particular `t!=2`.  Taking the first local coefficient of `H16` and using
`hA=UY` gives

```text
-A(alpha) U_1 (t-2)
   (3Y(alpha)-2Z(alpha)),
```

where `U_1!=0` is the linear coefficient of `U`.  Therefore

```text
boxed:
3Y(alpha)=2Z(alpha)
```

at every double root where `U` has exactly order one.

This admits a clean global encoding.  Write

```text
U=sigma u,
```

and define the squarefree **U-simple double-root divisor**

```text
a = d/gcd(d,u).
```

Then every root of `a` is a double root with `ord U=1`, and conversely.  The
new conditions are

```text
boxed:
a | h,
a | (3Y-2Z).
```

The first divisibility is just `r|hU`; the second is the new `Q16` residue.
The old five `gcd(d,h)` contact classes can therefore be replaced by the more
intrinsic five possibilities

```text
S22 : deg a=0,1,2,
S211: deg a=0,1.
```

When `a=1`, `U` lifts to full order at every double root.  Together with
`r|W`, this gives

```text
r|U,
r|V,
r|W.
```

Thus the previous generic `gcd(d,h)=1` full-quartic lift is only one subcase of
a larger full-lift class.

## 5. The final Q16 layer and the P10 pivot

For the remaining Hermite layer define

```text
C = X-hZ-(3/2)A.
```

If

```text
Q8(X)=X^2-(3A+2hZ)X+L8,
```

then there is the exact identity

```text
boxed:
4 C^2-Delta = 4 Q8(X).
```

Hence on the `Q17` locus,

```text
4C^2=Delta mod r.
```

The coefficient of `P10` in the next `Q16` Hermite layer is, up to the
nonzero unit `-4374 lambda_P^4/w`, exactly

```text
C.
```

At a U-simple double root `Delta(alpha)=-3A(alpha)^2` is nonzero, so `C` is a
unit there.  Therefore the final local `Q16` equation does **not** create a
pointwise contradiction at such a root; it determines the required value of
`P10` uniquely.

This is deliberately not promoted to a global solvability statement.  The
far endpoint of the depth-five `P10` band has not been legally imported from
a second-edge carrier description.  The correct next question is whether the
native literal `P10` support can interpolate all values imposed by the
U-simple divisor simultaneously.

At simple roots and at double roots with `ord U>=2`, the discriminant vanishes
and `C` is not a unit.  These are the **discriminant-zero cells** where the
final Q16 Hermite layer cannot be solved by the same local pivot and must be
computed explicitly.

## 6. New sharp frontier

The former five `h`-contact classes are superseded by the U-simple divisor
`a=d/gcd(d,u)`.  The highest-value next calculation is finite and split by the
discriminant:

1. compute the final `Q16` Hermite layer on the discriminant-zero cells
   (simple roots and double roots with `ord U>=2`);
2. on U-simple double roots retain the exact `P10` values produced by the
   unit pivot and test them only against **proved literal source support**;
3. treat first the class `a=1`, where `r|U,V,W` globally and the formulas
   collapse the most;
4. if all Q16 cells are compatible, move to depth ten, where the second
   five-periodic resonance enters; do not continue a fake common-power series
   through that resonance;
5. reconstruct every exact survivor instead of treating compatibility as
   failure.

The checker `check_f2_q17_q16_hermite.py` verifies the exact Q17/Q16 low-layer
formulas, the unique `W^3` pole, the quotient identities, the Q17 discriminant,
the first Q16 residue, the U-simple factor `3Y-2Z`, and the final `P10` pivot.
It does not prove the imported complete-chain classification, the external
`(72,108)` exclusion, or unrestricted JC2.
