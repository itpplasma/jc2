# R26 — S211 cubic symmetry core and the two-scalar invariant endpoint

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

The S211 passport has an exact order-three symmetry which is compatible with the literal source degree geometry.  This matters because the current degree-11 Hermite quotient splits into three cubic characters.  The two nontrivial character components are useful off the symmetric locus, but they cannot be a universal S211 closer: on a nonempty native common-power control they vanish identically, and the nonzero Keller endpoint itself preserves the same character.

The gain is a sharper bifurcation.  The symmetry-breaking part is still tested by the two nontrivial quotient characters.  The symmetry-preserving core collapses from the degree-11 remainder to a degree-4 congruence in `z=s^3`; after the already-known double-root principal part, only **two scalar conditions at the simple-root orbit** remain.

## 1. Cubic coordinates

For S211 scale the double root to `w=1` and put

```text
s = w-1,
z = s^3,
C = 1+z.
```

With

```text
q2(w)=w^2-3w+3,
r=gamma (w-1)^2 q2(w),
c=w r,
```

one has the exact identity

```text
boxed:
C = 1+s^3 = w q2(w),

boxed:
c = gamma s^2 C.
```

Let `zeta^3=1`, `zeta!=1`, and consider the formal action

```text
sigma:(s,t) -> (zeta s,zeta t).
```

The leading common root has character two:

```text
c(zeta s)=zeta^2 c(s).
```

## 2. Character propagation through the dependent normal form

Assume the normalized source series is invariant,

```text
p(zeta s,zeta t)=p(s,t).
```

The formal cube root from note 18 is uniquely characterized by

```text
p=lambda_P h^3,
h(0,s)=c(s).
```

Hence uniqueness gives

```text
boxed:
h(zeta s,zeta t)=zeta^2 h(s,t).
```

The dependent modes are

```text
q^(k)=t^(5k) h^(5-k).
```

Their character is independent of `k`:

```text
q^(k)(zeta s,zeta t)
 = zeta^(5k+2(5-k)) q^(k)(s,t)
 = zeta q^(k)(s,t).
```

Therefore the complete dependent normal form satisfies

```text
boxed:
q_dep(zeta s,zeta t)=zeta q_dep(s,t).
```

If

```text
D36(s)=[t^36] q_dep,
```

then coefficient comparison gives

```text
boxed:
D36(zeta s)=zeta D36(s).
```

So `D36` has cubic character one.

## 3. The degree-11 Hermite numerator becomes invariant

For S211 the global Hermite modulus is

```text
m211=s^5 C^2.
```

It has character two.  Thus

```text
N211=m211 D36
```

has character zero on the symmetric locus:

```text
boxed:
N211(zeta s)=N211(s).
```

Consequently, whenever denominator clearance has made `N211` a polynomial, there is a unique polynomial `Ntilde(z)` with

```text
N211(s)=Ntilde(s^3).
```

Write

```text
C0 = K/(3 gamma^3),
K=kappa/(3 lambda_P).
```

The S211 endpoint congruence from notes 20--21 is

```text
N211 == C0  (mod m211).
```

On character-zero polynomials this is equivalent to a degree-four invariant congruence:

```text
boxed:
Ntilde(z) == C0  (mod z^2(1+z)^2).          (INV-HC)
```

Indeed, `N211-C0` has character zero.  If it is divisible by the character-two polynomial `m211=s^5 C^2`, the quotient must have character one, hence is `s R(s^3)`.  Therefore

```text
N211-C0
 =s^5 C^2 * s R(z)
 =z^2(1+z)^2 R(z).
```

The converse is immediate after reversing the same identity.

Thus the 11-dimensional quotient test does not remain 11-dimensional on the symmetric core.  It is exactly the four Hermite conditions

```text
Ntilde(0)=C0,
Ntilde'(0)=0,
Ntilde(-1)=C0,
Ntilde'(-1)=0.
```

## 4. The double-root principal part already consumes the `z=0` pair

The exact S211 principal part found in note 20 is

```text
PP_(s=0)(D36)
 = C0 (s^-5 - 2 s^-2).
```

On the character-one locus the next possible Laurent exponent is `s^1`.  Multiplying by

```text
m211=s^5(1+2z+z^2)
```

gives

```text
N211=C0+O(z^2).
```

Hence the two double-root conditions in `(INV-HC)` are already exactly the known principal-part conditions:

```text
boxed:
Ntilde(0)=C0,
Ntilde'(0)=0.
```

The **new sharp invariant-core endpoint** is therefore only

```text
boxed:
Ntilde(-1)=C0,
Ntilde'(-1)=0.                              (SIMPLE-ORBIT)
```

The point `z=-1` is the full orbit `C=0`, namely `w=0` together with the two simple roots of `q2`.  The three simple-root cells are therefore one coupled scalar pair on the symmetric locus, not three independent local tests.

## 5. The endpoint correction itself has the same cubic symmetry

The rational correction from note 20 is not merely compatible with the character split.  It is exactly

```text
boxed:
-rho
 = C0 / (s^5 C^2)
 = C0 / m211.
```

Expanding this identity into partial fractions gives precisely

```text
 C0/s^5 - 2C0/s^2
 - K/(27 gamma^3 w^2) - 7K/(27 gamma^3 w)
 + K/(9 gamma^3 q2^2)
 + K(7w-2)/(27 gamma^3 q2).
```

Thus the nonzero endpoint does not break the cubic character.  A strategy which expects the inhomogeneous Keller row by itself to force a nontrivial character component cannot close S211.

## 6. The symmetric locus is compatible with native source geometry

This is not an empty formal symmetry.  There is an explicit original-polynomial common-power control on it.

For arbitrary `delta` put

```text
H = x r(w) + delta x y (w-1) q2(w),
w=x y^5.
```

Then `H` is a polynomial of degree 25.  In the toric chart,

```text
t^5 H
 = c + delta t s C.
```

Both summands have character two under `sigma`, so the normalized common root is exactly covariant.  Consequently

```text
P=H^3,
Q=H^5
```

are literal polynomials of degrees `(75,125)` lying on the cubic-symmetric source locus and satisfying every zero-row identity, although of course

```text
J(P,Q)=0.
```

This is a hostile control, not a Keller candidate.  Its role is decisive for strategy: **native degree/support geometry does not by itself remove the cubic-symmetric locus.**  Any S211 exclusion must use the first nonzero endpoint together with the remaining approximate-root defects; it cannot rely only on character breaking.

## 7. Revised S211 attack

The degree-11 remainder should now be split into two genuinely different problems.

1. **Symmetry-breaking cells.** Compute the character-one and character-two components of `N211 mod m211`.  A nonzero component still excludes that cell immediately.
2. **Symmetry-preserving core.** Work in `z=s^3` from the start.  The double-root pair is already fixed, so attack only `(SIMPLE-ORBIT)`.
3. Use the literal `w=0` axis support first.  Under symmetry it represents the entire `C=0` orbit and is the cheapest place to compute the remaining value/derivative of `Ntilde`.
4. If those two scalars can be freely interpolated by surviving source approximate-root defects, record an exact native control and retire the endpoint-Hermite mechanism for S211.  If they are forced and disagree with `(SIMPLE-ORBIT)`, S211 is excluded.
5. Only after S211 is settled should the golden S22 passport become primary.

This is a reduction of the actual live endpoint obligation, not an exclusion of Family F2.  JC2 remains **OPEN**.
