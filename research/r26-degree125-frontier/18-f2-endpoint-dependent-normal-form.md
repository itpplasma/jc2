# R26 — global dependent normal form and endpoint root passports

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

Notes 15--17 isolate the first nonzero Family-F2 Keller row and then deflate it at the double roots. This note gives a complementary **global** endpoint reduction. It packages every zero row below depth 36 into an exact dependent normal form before the nonzero endpoint is read. The resulting endpoint is a single rational first-order equation. Because the surviving quartic `r` has root partition `[2,2]` or `[2,1,1]`, rational solvability classifies the allowed root positions explicitly.

This does **not** exclude Family F2. Both root passports below have exact rational endpoint solutions. The gain is that the endpoint is no longer an arbitrary quartic problem: any surviving Keller pair in the current F2 class must lie on one of two explicit algebraic root configurations.

## 1. Exact dependent modes

Retain

```text
w=x y^5, t=y,
p=t^15 P, q=t^25 Q,
p0=lambda_P c^3, q0=lambda_Q c^5,
c=w r,
r(0)!=0.
```

In the rational coefficient field `C(w)[[t]]` choose the unique formal cube root

```text
h=(p/lambda_P)^(1/3),
h(0,w)=c,
```

so that

```text
p=lambda_P h^3.
```

For every integer `k`, the toric series

```text
q^(k)=t^(5k) h^(5-k)
```

has identically zero toric Jacobian numerator with `p`:

```text
-15 p q^(k)_w+25 p_w q^(k)
+t(p_t q^(k)_w-p_w q^(k)_t)=0.
```

Indeed, after undoing the toric normalization,

```text
t^-25 q^(k)=(t^-5 h)^(5-k),
P=lambda_P (t^-5 h)^3,
```

so the second component is a function of the same formal common root. Negative powers for `k=6,7` are legitimate in `C(w)[[t]]` because `h` has nonzero leading coefficient `c` in the field `C(w)`.

## 2. All zero rows through depth 35 are one dependent Laurent polynomial

There are constants `beta_0,...,beta_7 in C`, with `beta_0=lambda_Q`, such that

```text
q_dep=sum_(k=0)^7 beta_k t^(5k) h^(5-k)
```

satisfies

```text
q-q_dep = O(t^36).
```

### Proof

Start with `beta_0=lambda_Q`, which matches the leading coefficient. Suppose a residual

```text
R=q-q_dep
```

first appears at depth `m<36`:

```text
R=R_m(w)t^m+O(t^(m+1)).
```

Since the dependent part has zero toric Jacobian identically and the actual Keller rows vanish below 36, the first residual coefficient satisfies

```text
-15 p0 R_m' +(25-m)p0' R_m=0.
```

Using `p0=lambda_P c^3`, this is

```text
5 c R_m'-(25-m)c' R_m=0,
```

hence

```text
R_m=gamma c^((25-m)/5).
```

The coefficient is rational in `w`. Because `c=w r` has a simple zero at `w=0`, this is rational only if `5|m`. Thus `m=5k`. But the leading coefficient of

```text
t^(5k) h^(5-k)
```

at that depth is exactly `c^(5-k)=c^((25-m)/5)`. Choosing `beta_k` removes the residual. Induction through `m=35` proves the claim.

This is the exact global version of the five-step resonance ladder: before the Keller endpoint, every allowed resonance is a Laurent polynomial in the single formal common root `H=t^-5 h`.

## 3. The first nonzero endpoint reduces to one rational ODE

Write

```text
q-q_dep=t^36 rho(w)+O(t^37),
rho in C(w).
```

The residual cannot start later because the actual endpoint is `E36=-kappa` with `kappa!=0`. Since the toric numerator is linear in its second argument and every term of `q_dep` has zero numerator, only `p0` and `rho` contribute at depth 36:

```text
-15 p0 rho' -11 p0' rho=-kappa.
```

Therefore

```text
5 c rho'+11 c' rho = kappa/(3 lambda_P c^2).
```

Set

```text
A=c^2 rho,
K=kappa/(3 lambda_P).
```

Then the endpoint is exactly

```text
boxed:
5 c A'+c' A=K,
K!=0.                                      (EP)
```

The lower resonances have disappeared completely from `(EP)`: they were absorbed into the exact dependent normal form rather than treated as endpoint forcing.

## 4. General pole lemma for `(EP)`

In the surviving F2 class the quartic `r` has only simple and double roots, while `w=0` is a simple root of `c=w r`.

Let `alpha` be a root of `c` of multiplicity `e in {1,2}`. If `A` has local order `nu`, the first term of the left side of `(EP)` has coefficient proportional to

```text
5 nu+e
```

and order `e+nu-1`. Since `5 nu+e` cannot vanish for integral `nu` and the right side is a nonzero constant, necessarily

```text
ord_alpha A=1-e.
```

Thus:

```text
simple root of c -> A regular and nonzero;
double root of c -> A has exactly a simple pole.
```

There are no poles away from roots of `c`, because the derivative term would create an unmatched highest pole. There is no polynomial part: if `A` had polynomial degree `n>=0`, the leading term of `5cA'+c'A` would have degree `n+4` and coefficient `5(n+1)c_lead A_lead!=0`.

Hence `A` is a sum of simple partial fractions supported **only at the double roots of `r`**.

## 5. Partition `[2,2]`: golden double-root condition

Write

```text
r=gamma (w-a)^2 (w-b)^2,
a,b!=0,
a!=b,
```

so

```text
c=gamma w (w-a)^2 (w-b)^2.
```

The pole lemma gives

```text
A=A1/(w-a)+A2/(w-b).
```

Substitution into `(EP)` gives the two positive-degree equations

```text
(-3a+2b)A1 +(2a-3b)A2=0,
(4ab-2b^2)A1+(-2a^2+4ab)A2=0.
```

Their determinant is

```text
6(a-b)(a^2-3ab+b^2).
```

Since `a!=b` and the constant right side is nonzero, a nontrivial partial fraction is required. Therefore

```text
boxed:
a^2-3ab+b^2=0.                            (S22)
```

Equivalently, if `S=a+b` and `P=ab`, then

```text
S^2=5P.
```

Conversely `(S22)` is sufficient for rational endpoint transport. One exact solution is

```text
A1=-K/(3 gamma a^2 b),
A2=-K/(3 gamma a b^2).
```

Up to dilation of `w`, the double-root ratio is therefore

```text
a/b=(3+sqrt(5))/2  or  (3-sqrt(5))/2.
```

So the endpoint does not kill `[2,2]`; it collapses its two-root modulus to the golden-ratio orbit.

## 6. Partition `[2,1,1]`: cubic-equilateral passport

Write

```text
r=gamma (w-a)^2(w-b)(w-d),
```

where `a` is the unique double root and `a,b,d` are distinct and nonzero. The pole lemma gives

```text
A=A1/(w-a).
```

Substitution into `(EP)` yields

```text
b+d=3a,
bd=3a^2.                                  (S211)
```

Conversely these two equations are sufficient, with

```text
A1=-K/(3 gamma a^3).
```

After scaling `a=1`, the two simple roots are

```text
b,d=(3+i sqrt(3))/2, (3-i sqrt(3))/2.
```

Equivalently the only endpoint-compatible shape is

```text
r ~ (w-a)^2 (w^2-3aw+3a^2).
```

Thus `[2,1,1]` also survives the scalar endpoint transport, but only on one explicit similarity class.

## 7. Strategic consequence

The endpoint problem has acquired a finite algebraic passport **before** the detailed divided-Hermite calculation of notes 16--17:

```text
[2,2]   -> a^2-3ab+b^2=0;
[2,1,1] -> b+d=3a, bd=3a^2.
```

The principal scalar endpoint is therefore neither automatically contradictory nor freely interpolable. It forces the quartic edge root into one of two exact configurations.

The next highest-value calculation is now to insert these passports into the deflated depth-28 Hermite system of notes 16--17:

1. For `[2,2]`, work on the golden relation before quotienting `E33,E34,E35`; there are two double roots and no simple root of `r`.
2. For `[2,1,1]`, scale the double root to `a=1` and use the fixed quadratic `w^2-3w+3`; there is only one double-root Hermite cell but two fixed simple-root cells.
3. Determine whether the divided lower rows force a value of the unique rational endpoint solution `A` inconsistent with the native late bands. A free compatible jet closes the local endpoint mechanism; an incompatibility excludes that partition.
4. Do not claim Family-F2 exclusion until both passports are removed in the literal original-polynomial system.

A useful external consistency check is that published/public F2 terminal-residue computations contain a quadratic whose two roots satisfy the same symmetric relation `S^2=5P`; this is not used as evidence for the theorem above.

The adjacent checker verifies the dependent-mode annihilation, the endpoint transformation, both coefficient systems, and explicit converse solutions.

JC2 remains **OPEN**.
