# R26 — passport pole matching as one global Hermite congruence

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

Note 19 states the endpoint condition root by root through principal parts of

```text
D36=[t^36] q_dep,
q36=D36+rho,
rho=A/c^2.
```

This note packages all of those local conditions into one exact low-degree polynomial congruence on each endpoint passport. The gain is computational: S211 no longer requires separate expansions at one double root, two simple roots, and the origin. It is one degree-11 Hermite remainder. S22 is one degree-12 remainder over the golden quadratic relation.

No Family-F2 exclusion is claimed here.

## 1. General denominator-clearing lemma

Let

```text
Delta(w)=product of the distinct double-root factors of r.
```

On either surviving endpoint passport, the rational endpoint solution has only simple poles at those double roots, so

```text
A=B/Delta
```

with `B in C[w]`. Since

```text
q36=D36+A/c^2,
```

and the literal coefficient `q36` is a polynomial, endpoint pole matching is exactly

```text
boxed:
Delta*c^2*D36 + B  in  Delta*c^2*C[w].       (HC)
```

This is stronger operationally than checking only the first one or two Laurent coefficients: `(HC)` simultaneously clears every finite pole and fixes every coefficient of every required principal part.

Conversely, `(HC)` implies that

```text
D36+A/c^2
```

is polynomial, hence it is equivalent to the complete finite principal-part condition of note 19.

When implementing `(HC)`, first simplify `Delta*c^2*D36+B` in the exact passport quotient. If a denominator remains, the passport already fails. If it is polynomial, reduce it modulo `Delta*c^2`.

## 2. S211 becomes a constant remainder modulo a degree-11 polynomial

Scale the double root to `a=1`. Put

```text
q(w)=w^2-3w+3,
r=gamma*(w-1)^2*q(w),
c=gamma*w*(w-1)^2*q(w).
```

The exact endpoint solution from note 18 is

```text
A=-K/(3*gamma*(w-1)).
```

Thus

```text
Delta=w-1,
B=Delta*A=-K/(3*gamma).
```

Write

```text
m211=w^2*(w-1)^5*q(w)^2,
```

so that

```text
Delta*c^2=gamma^2*m211,
deg m211=11.
```

Condition `(HC)` is therefore exactly

```text
boxed:
m211*D36 - K/(3*gamma^3)  in  m211*C[w].      (S211-HC)
```

Equivalently, once `m211*D36` has been proved polynomial,

```text
boxed:
rem(m211*D36,m211)=K/(3*gamma^3).             (S211-rem)
```

So all ten nonconstant coefficients of the degree-`<11` remainder must vanish, while its constant coefficient is fixed and nonzero.

This single congruence contains the double-root and both simple-root conditions simultaneously.

## 3. S211 has a stronger three-gap double-root principal part

The complete rational target is

```text
R211=-rho
    =K/(3*gamma^3*m211).
```

Exact partial fractions give

```text
R211 =
   K/(3*gamma^3*(w-1)^5)
 - 2*K/(3*gamma^3*(w-1)^2)
 - K/(27*gamma^3*w^2)
 - 7*K/(27*gamma^3*w)
 + K/(9*gamma^3*q(w)^2)
 + K*(7*w-2)/(27*gamma^3*q(w)).
```

Hence at the unique double root, with `s=w-1`, the **entire** negative principal part is

```text
boxed:
PP_1(D36)
 = K/(3*gamma^3)*s^-5
   -2*K/(3*gamma^3)*s^-2.                    (S211-PP)
```

In particular the coefficients of

```text
s^-4, s^-3, s^-1
```

all vanish exactly. Note 19 exposed only the first of these missing coefficients. The S211 endpoint target therefore has a three-gap pattern, not merely a missing fourth-order pole.

The two simple roots are already encoded by the two terms with denominators `q,q^2`, and the origin by the displayed `w^-2,w^-1` terms. No separate root parametrization is needed in the next CAS calculation.

## 4. S22 becomes an affine remainder modulo degree 12

For the golden passport retain

```text
r=gamma*(w-a)^2*(w-b)^2,
a^2-3*a*b+b^2=0,
c=gamma*w*(w-a)^2*(w-b)^2.
```

The rational endpoint solution is

```text
A=A1/(w-a)+A2/(w-b),
A1=-K/(3*gamma*a^2*b),
A2=-K/(3*gamma*a*b^2).
```

With

```text
Delta=(w-a)*(w-b)
```

one obtains, using `a^2+b^2=3ab`,

```text
B=Delta*A
 =-K*((a+b)*w-3*a*b)/(3*gamma*a^2*b^2).
```

Define

```text
m22=w^2*(w-a)^5*(w-b)^5,
deg m22=12,
```

so `Delta*c^2=gamma^2*m22`. Condition `(HC)` becomes

```text
boxed:
m22*D36
 -K*((a+b)*w-3*a*b)/(3*gamma^3*a^2*b^2)
 in m22*C[w],                                  (S22-HC)
```

in the quotient by

```text
a^2-3*a*b+b^2=0.
```

Equivalently the degree-`<12` remainder of `m22*D36` is the prescribed affine polynomial

```text
boxed:
K*((a+b)*w-3*a*b)/(3*gamma^3*a^2*b^2).        (S22-rem)
```

Thus the simultaneous two-double-root problem is not two unrelated Laurent calculations. It is one degree-12 Hermite remainder with only degrees zero and one allowed in the target.

## 5. Updated exact producer

The next computation should use these congruences directly.

### S211 first

1. Build `D36=[t^36]q_dep` from the literal `a=1` zero-row data.
2. Form and exactly cancel

```text
m211*D36.
```

3. If it is not polynomial, S211 is excluded immediately.
4. Otherwise reduce modulo `m211` and compare with the single constant `K/(3*gamma^3)`.
5. The first useful mismatch is now any one of the ten forbidden nonconstant remainder coefficients; the old `s^-4` test is only one CRT component.

### S22 second

Do the same with `m22`, reducing coefficients by the golden relation before polynomial division. The target remainder is affine and explicitly fixed by `(S22-rem)`.

This global remainder formulation is preferable to expanding the full `E36`: it consumes exactly the endpoint poles already proved necessary, keeps both roots coupled on S22, and automatically includes every subleading Hermite coefficient.

The adjacent checker verifies the two cleared denominators, the S211 partial fraction identity and three-gap pattern, and the S22 affine numerator modulo the golden relation.

JC2 remains **OPEN**.
