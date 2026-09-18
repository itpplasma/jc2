# R26 — endpoint pole matching for the dependent normal form

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

Note 18 reduces the entire first nonzero Family-F2 Keller row, after all zero-row resonances are absorbed, to

```text
5 c A' + c' A = K,
c=w r,
K=kappa/(3 lambda_P) != 0,
```

with

```text
q-q_dep=t^36 rho+O(t^37),
A=c^2 rho,
q_dep=sum_(k=0)^7 beta_k t^(5k) h^(5-k),
h=(p/lambda_P)^(1/3).
```

This note converts that rational ODE into a direct polynomiality condition on the depth-36 coefficient of the dependent normal form. It is the cleanest bridge from the global endpoint passports back to the literal polynomial bands.

## 1. Polynomiality forces principal-part cancellation

Put

```text
D36(w)=[t^36] q_dep.
```

The actual raw coefficient `q36(w)` is a polynomial. Since

```text
rho=q36-D36=A/c^2,
```

one has

```text
boxed:
D36 = q36 - A/c^2.
```

Therefore at every finite zero of `c`, the complete negative principal part of `D36` is fixed by the endpoint ODE:

```text
boxed:
PP_alpha(D36) = -PP_alpha(A/c^2).       (PM)
```

No late `Q`-band interpolation can alter this condition: `q36` is regular. The theorem is a statement in `C(w)`, not a choice of local coordinate change.

## 2. Simple-root principal part

Let `alpha` be a simple root of `c`, put `s=w-alpha`, and write

```text
c=c1 s+c2 s^2+O(s^3),
c1!=0.
```

Write

```text
A=a0+a1 s+O(s^2).
```

Substitution in `5cA'+c'A=K` gives

```text
a0=K/c1,
a1=-K c2/(3 c1^2).
```

Hence

```text
A/c^2
 = K/c1^3 * s^-2
   -7 K c2/(3 c1^4) * s^-1
   +O(1).
```

Thus polynomiality of `q36` requires

```text
boxed:
D36
 = -K/c1^3 * s^-2
   +7 K c2/(3 c1^4) * s^-1
   +O(1).                                  (PM1)
```

For the `[2,1,1]` passport this applies at both nonzero simple roots of `r` in addition to the simple root `w=0` of `c`.

## 3. Double-root principal part

Let `alpha` be a double root of `c` and write

```text
c=C2 s^2+C3 s^3+O(s^4),
C2!=0.
```

The endpoint ODE forces

```text
A
 = -K/(3 C2) * s^-1
   -K C3/(3 C2^2)
   +O(s).
```

Therefore

```text
A/c^2
 = -K/(3 C2^3) * s^-5
   +K C3/(3 C2^4) * s^-4
   +O(s^-3),
```

and consequently

```text
boxed:
D36
 = K/(3 C2^3) * s^-5
   -K C3/(3 C2^4) * s^-4
   +O(s^-3).                               (PM2)
```

The fifth-order pole is unavoidable because `K!=0`. This is the endpoint information that the zero-Jacobian common-power control cannot satisfy.

## 4. The `[2,2]` golden passport

On the exact endpoint passport

```text
r=gamma (w-a)^2(w-b)^2,
a^2-3ab+b^2=0,
```

the quadratic relation implies

```text
(a-b)^2=ab.
```

At the double root `a`,

```text
C2(a)=gamma*a*(a-b)^2=gamma*a^2*b,
C3(a)=gamma*(a-b)*(3a-b).
```

Similarly

```text
C2(b)=gamma*a*b^2,
C3(b)=gamma*(b-a)*(3b-a).
```

In particular the leading required dependent-normal-form poles are

```text
boxed:
D36 = K/(3 gamma^3 a^6 b^3) (w-a)^-5 + O((w-a)^-4),

D36 = K/(3 gamma^3 a^3 b^6) (w-b)^-5 + O((w-b)^-4).
```

The two double-root cells must be satisfied by the **same** seven zero-row resonance constants `beta_1,...,beta_7` and the same polynomial `p`. This simultaneous pole matching is the live S22 compatibility problem.

## 5. The `[2,1,1]` passport has an extra cancellation

On the exact passport

```text
r=gamma (w-a)^2(w-b)(w-d),
b+d=3a,
bd=3a^2,
```

one has

```text
(a-b)(a-d)=a^2.
```

For the double root `a`, write

```text
c=gamma*w*(w-a)^2*(w-b)*(w-d).
```

Then

```text
boxed: C2=gamma*a^3,
boxed: C3=0.
```

The second equality is special to the endpoint passport: differentiating

```text
(w)*(w-b)*(w-d)
```

at `w=a` gives

```text
(a-b)(a-d)+a(2a-b-d)
 =a^2-a^2=0.
```

Therefore the required dependent-normal-form principal part has the sharper shape

```text
boxed:
D36
 = K/(3 gamma^3 a^9) (w-a)^-5
   +0*(w-a)^-4
   +O((w-a)^-3).                           (S211-double)
```

So the `s^-4` coefficient must vanish exactly at the unique double root.

At the two simple roots `b,d`, condition `(PM1)` simultaneously prescribes nonzero double-pole coefficients and their first subleading terms. After scaling `a=1`, these roots are fixed by

```text
z^2-3z+3=0.
```

Thus S211 supplies three independent local endpoint matching sites: one fifth-order double-root pole with a forced missing fourth-order term, and two simple-root double poles.

## 6. Relation to the local Q-jet elimination

The independent local endpoint packet `18-f2-endpoint-qjet-elimination.md` proves that every `Q`-side value/one-jet which can enter `E36` at a double root is already fixed by earlier zero-row Hermite data; the sole `j=25` free value cancels from the endpoint. Condition `(PM)` is the global rational counterpart of that fact.

The two descriptions should now be used together:

- the dependent normal form determines **what principal part must occur**;
- the divided zero rows determine **what principal part the literal native bands actually produce**.

A mismatch excludes the passport. A match must be reconstructed in the literal polynomial bands before it is counted as a survivor.

## 7. Exact next calculation

The next producer is finite.

### S22
Compute only the coefficients of `(w-a)^-5,(w-a)^-4` and `(w-b)^-5,(w-b)^-4` in `[t^36]q_dep`, reducing throughout by

```text
a^2-3ab+b^2=0.
```

Use the already-known `a=1` divisibilities and the zero-row Hermite eliminations to remove the `Q` jets. Compare with `(PM2)` simultaneously at both roots. There is no reason to expand the full polynomial `E36`.

### S211
Scale `a=1`. First test the sharp missing `(w-a)^-4` coefficient at the double root. Then test the prescribed double poles at the two roots of `w^2-3w+3`. This is potentially cheaper than the S22 calculation because the passport fixes every root position.

If both passports satisfy all principal parts, the endpoint local-pole mechanism is proved compatible and the next consumer must be a global native-support/degree condition. If either fails, that entire root partition is excluded.

The adjacent checker verifies `(PM1)`, `(PM2)`, the S22 local coefficients, and the S211 cancellation `C3=0`.

JC2 remains **OPEN**.
