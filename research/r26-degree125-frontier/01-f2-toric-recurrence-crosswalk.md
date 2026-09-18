# R26 — corrected F2 toric recurrence and first-resonance crosswalk

18 September 2026. **AUTHOR-PROOF.** Terminal verdict: **OPEN**.

This note records the literal Family-F2 source recurrence for degree `(75,125)` and corrects one normalization error in the first R26 version of this file. The primitive first-edge polynomial is

```text
R0 = x r(w),              w=x y^5,
deg r=4,                  r(0)!=0,
```

so the raw toric leading coefficients are powers of

```text
c(w)=w r(w),
```

not powers of `r(w)` alone. The earlier file dropped the unavoidable `w^3` and `w^5` factors in the raw `p0,q0`. The literal band formulas K1--K4 survive the correction because the same powers of `w` cancel in the normalized ratios. At depth five the first admissible lattice points shift, which converts the raw kernel `span(c^4)` into the literal quotient `span(r^4)`.

The correction is load-bearing for provenance and for all later resonance arguments. It does **not** change the previously displayed K2/K3/K4 divisibility formulas.

## 1. Literal toric chart

Put

```text
w=x y^5,
t=y,
x=w t^-5,
y=t,
p=t^15 P,
q=t^25 Q.
```

The coordinate determinant is

```text
det d(x,y)/d(t,w)=-t^-5.
```

Hence `J_xy(P,Q)=kappa` becomes `J_tw(P,Q)=-kappa t^-5`. Writing

```text
p=sum_{i>=0} p_i(w)t^i,
q=sum_{j>=0} q_j(w)t^j,
```

direct differentiation gives

```text
E_k=sum_{i+j=k}[(i-15)p_i q_j'+(25-j)p_i' q_j],
E_k=0      for k<36,
E_36=-kappa.
```

The first nonzero Keller row is therefore 36.

## 2. Correct first-edge factor

For the F2 `j=1` starting corner `(A0,A0')=((5,20),(1,0))`, with `(m,n)=(3,5)`, the first-edge common power is

```text
ell(P)=lambda_P R0^3,
ell(Q)=lambda_Q R0^5,
R0=x r(w),
deg r=4,
r(0)!=0.
```

After the toric substitution,

```text
p_0=lambda_P c^3,
q_0=lambda_Q c^5,
c=w r.
```

For depths `d=1,2,3,4`, nonnegative exponents on the weight lines `5i-j=15-d` and `5i-j=25-d` imply the literal factorizations

```text
p_d=w^3 P_{15-d}(w),
q_d=w^5 Q_{25-d}(w),
```

for polynomial band functions `P_{15-d},Q_{25-d}`. No second-edge or carrier-support hypothesis is needed for these common factors. Consequently

```text
a_1=P14/(lambda_P r^3),
a_2=P13/(lambda_P r^3),
a_3=P12/(lambda_P r^3),
a_4=P11/(lambda_P r^3),
```

and similarly `b_d=Q_{25-d}/(lambda_Q r^5)`. This is why the literal K1--K4 formulas below were numerically correct even though the old raw `p0,q0` statement was not.

## 3. Common-power particulars and rational uniqueness through depth four

Let

```text
PH=1+a_1 T+a_2 T^2+...,
QH=1+b_1 T+b_2 T^2+... .
```

The common-power branch is

```text
PH^5=QH^3,
QH=PH^(5/3).
```

Its first coefficients are

```text
b_1=5 a_1/3,

b_2=5(a_1^2+3a_2)/9,

b_3=-5(a_1^3-18a_1a_2-27a_3)/81,

b_4=5(a_1^4-9a_1^2a_2+54a_1a_3+27a_2^2+81a_4)/243.
```

Suppose rows below depth `d` agree with this particular solution, and change only the raw coefficient `q_d` by `h(w)`. The row-`d` change is

```text
-15 p_0 h' + (25-d)p_0' h
=-3 lambda_P c^2 [5c h'-(25-d)c' h].
```

Thus a homogeneous residual satisfies

```text
5c h'-(25-d)c' h=0,
```

so algebraically

```text
h=constant * c^((25-d)/5).
```

For `d=1,2,3,4` the exponent has denominator five. Since `c=w r` has a simple zero at `w=0` (`r(0)!=0`), no nonzero rational `h in C(w)` exists. Therefore the actual rows 1--4 equal the rational common-power particulars.

Dividing out the common literal factors `w^5` gives

```text
Q24 = 5 lambda_Q r^2 P14/(3 lambda_P),

Q23 = 5 lambda_Q(3 lambda_P r^3 P13+P14^2)
      /(9 lambda_P^2 r),

Q22 = 5 lambda_Q(
          27 lambda_P^2 r^6 P12
         +18 lambda_P r^3 P13 P14
         -P14^3)
      /(81 lambda_P^3 r^4),

Q21 = 5 lambda_Q(
          81 lambda_P^3 r^9 P11
         +54 lambda_P^2 r^6 P12 P14
         +27 lambda_P^2 r^6 P13^2
         -9 lambda_P r^3 P13 P14^2
         +P14^4)
      /(243 lambda_P^4 r^7).
```

Because the literal `Q` bands are polynomials, the following original-ring divisibilities are forced:

```text
K2: r | P14^2,
```

```text
K3: r^4 |
    27 lambda_P^2 r^6 P12
  + 18 lambda_P r^3 P13 P14
  - P14^3,
```

```text
K4: r^7 |
    81 lambda_P^3 r^9 P11
  + 54 lambda_P^2 r^6 P12 P14
  + 27 lambda_P^2 r^6 P13^2
  - 9 lambda_P r^3 P13 P14^2
  + P14^4.
```

## 4. Depth five: raw kernel versus literal quotient

At `d=5`, the raw homogeneous kernel is

```text
span(c^4)=span(w^4 r^4).
```

Already from the first-edge weight and nonnegative source exponents, the depth-five bands begin at

```text
P10: (2,0), then (3,5), ...
Q20: (4,0), then (5,5), ...
```

so there are polynomial band functions `P10,Q20` with

```text
p_5=w^2 P10,
q_5=w^4 Q20,
a_5=P10/(lambda_P w r^3),
b_5=Q20/(lambda_Q w r^5).
```

No claim about the far endpoint of either band is needed here; those endpoints depend on later support data and must not be silently imported. Dividing the raw kernel by the literal factor `w^4` shows that the genuine literal freedom is exactly

```text
Q20 modulo span(r^4).
```

If the resonance scalar is denoted `tau_1`, its change in the literal band is

```text
Q20(tau_1)-Q20(0)
=-tau_1 lambda_Q^2 r^4/(3 lambda_P^2),
```

which is polynomial. Literal polynomiality therefore does **not** force `tau_1=0`.

## 5. What is now attached, and what is still open

Once the published Family-F2 standard-pair/first-edge data are legally reached, the literal Keller equation itself forces:

```text
correct raw toric factor c=w r
 -> row-36 endpoint
 -> rational uniqueness at depths 1..4
 -> K1--K4 literal divisibilities
 -> first resonance at depth 5
 -> literal quotient modulo span(r^4).
```

The next note `02-f2-primary-attachment-k5-k7.md` consumes the actual F2 type-II.b root from the published complete chain, derives the global K5 numerator directly from this corrected literal recurrence, and pushes the selected double-root classification through the first K7 pole.

The scoped checkers are evidence for the displayed algebra only. They do not prove the published complete-chain classification or unrestricted JC2.
