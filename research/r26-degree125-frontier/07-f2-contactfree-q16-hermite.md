# R26 — contact-free F2 Q16: complete double-root Hermite condition

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note completes the depth-nine `Q16` polynomiality condition started in note 06. The first residue is the cusp

```text
C := q^3 + 9 h tau z^2 = 0  mod d,
q := v-3hu,
```

with `r=d^2 tau`. Since the remaining denominator contains `d^2`, one more derivative condition is required at each double root. It has a simple exact form and introduces the first `P10` Hermite value.

## 1. Linear coefficient in the double-root divisor

After all contact-free substitutions and the Q17 quotient

```text
E=h v-81 lambda_P^3 P11=d tau z,
```

the reduced Q16 numerator `N16` satisfies

```text
N16 mod d = 5 w C.
```

Differentiate `N16` formally with respect to the divisor variable `d`, holding the coefficient functions fixed, and then put `d=0`. Exact simplification gives

```text
boxed:
[d^1]N16
 = -90 tau z
   (-243 lambda_P^4 P10 + q u w).
```

This is not a model approximation: it is the literal coefficient of the full corrected depth-nine row after the preceding exact congruences have been imposed.

## 2. Intrinsic derivative condition at a double root

Let `alpha` be a root of the squarefree double-root divisor `d`. Write primes for ordinary `w`-derivatives evaluated at `alpha`. Since `d'(alpha)!=0`, divisibility by `d^2` is equivalent to the value cusp plus

```text
0
 = 5 w C'
   -90 d' tau z
       (-243 lambda_P^4 P10+q u w).
```

Equivalently,

```text
boxed:
w C'
 +18 d' tau z
   (243 lambda_P^4 P10-q u w)=0,
```

where

```text
C'
 =3 q^2 q'
  +9(h' tau z^2+h tau' z^2+2h tau z z').
```

Together with `C=0`, this is the complete Q16 Hermite condition at a double root.

## 3. Nonvertex versus vertex cusp branches

Because the contact-free class has

```text
h(alpha) tau(alpha) != 0,
```

the cusp equation implies

```text
z(alpha)=0  <=>  q(alpha)=0.
```

There are therefore exactly two local Q16 types.

### NV — nonvertex cusp

If `z(alpha)!=0` (equivalently `q(alpha)!=0`), the derivative equation determines `P10(alpha)` uniquely:

```text
boxed:
243 lambda_P^4 P10
 = q u w
   - w C'/(18 d' tau z).
```

Thus the next lower P-band is not free at a nonvertex double root.

### V — cusp vertex

If

```text
q(alpha)=z(alpha)=0,
```

then `C'(alpha)=0` automatically and the entire Q16 derivative condition vanishes identically. Hence depth nine imposes no `P10` condition at that root.

This is a genuine surviving stratum, not a failure of the calculation. It must be carried to the next literal row.

## 4. Global finite classification after Q16

For each double root of `d`, mark it `NV` or `V`. The simple roots satisfy

```text
tau | q.
```

Therefore the contact-free branch has become a finite Hermite system:

```text
S22  : two double roots, each V or NV;
S211 : one double root, V or NV, plus tau|q at the two simple roots.
```

Up to relabeling the two double roots, `S22` has only three Q16 patterns:

```text
VV,
V-NV,
NV-NV.
```

`S211` has two:

```text
Vss,
NVss.
```

On every NV root, `P10` is fixed by the displayed Hermite value. On every V root, `q=z=0` is an extra pair of root conditions but `P10` remains free at this depth.

## 5. Next producer

The correct next calculation is now `Q15` (depth ten), where a new homogeneous resonance can appear because `(25-10)/5=3` is integral. Therefore do **not** extrapolate the unique depth-five resonance transport beyond depth nine.

Proceed separately on the five finite Q16 patterns:

1. introduce the genuine depth-ten resonance explicitly;
2. impose `tau|q` and all V/NV Hermite data before expanding;
3. compute the first Q15 residue and its dependence on the new resonance;
4. determine whether the new resonance can repair each local obstruction globally;
5. kill a pattern by an exact compatibility certificate, or reconstruct its exact source-band survivor.

The checker `check_f2_contactfree_q16_hermite.py` verifies the linear-in-`d` factorization and the intrinsic derivative formula algebraically. No unrestricted JC2 claim follows from this finite-degree computation.
