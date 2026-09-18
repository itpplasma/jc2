# R26 — `a=1` Q13 kills contact/nonzero-`z` double roots

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note continues `09-f2-a1-q15-second-hermite.md`. The Q15 second-Hermite layer left three double-root strata. The only branch carrying the contact discriminant was

```text
h(alpha)=0,  z(alpha)!=0,
h'(alpha)^2=4 d'(alpha)^2 tau(alpha) u(alpha),
```

with pointwise `P10,P9` values. The next two literal rows have not yet been used. The depth-twelve row `Q13` contains an unavoidable pole on this branch, independent of every pointwise pivot. Therefore the contact/nonzero-`z` stratum is impossible, and every double root has `z=0`. Globally,

```text
d | z,
r=d^2 tau | E=d tau z.
```

No unrestricted JC2 conclusion is claimed.

## 1. Transport through depth twelve

Retain

```text
c=w r,
A=1+a1 T+a2 T^2+...,
zeta=T^5/(c A^(1/3)).
```

The established zero-row transport variable `zeta` is invariant. Before the next resonance at depth fifteen, the general transported `Q` series therefore has the form

```text
B
 = A^(5/3)
 - eta/(3c) T^5 A^(4/3)
 + xi/c^2 T^10 A
 + O(T^13).
```

The scalar at depth ten has been renamed `xi` after the harmless absorption already made in note 08.

For depths `11,12`, the literal source weight lines give

```text
p_d = w P_{15-d}(w),
q_d = w^3 Q_{25-d}(w),
```

because the smallest source powers are respectively `i=1` and `i=3`. Hence

```text
a11=P4/(lambda_P w^2 r^3),
a12=P3/(lambda_P w^2 r^3),
```

and

```text
Q14=lambda_Q w^2 r^5 [T^11]B,
Q13=lambda_Q w^2 r^5 [T^12]B.
```

Only polynomial numerators are used here; no far-end carrier support is imported.

## 2. Local pole table at a contact/nonzero-`z` root

Let `alpha` be a double root with

```text
h(alpha)=0,  z(alpha)=z0 !=0.
```

Put `q=w-alpha`, `d=d1 q+O(q^2)`, `tau=t0+O(q)`. Since `r=d^2 tau`,

```text
ord_q r=2.
```

From the already-established `a=1` normal form,

```text
U=r u,
R=d tau rho,
v=3 h u-R,
W=r v,
E=d tau z,
P11=(h v-E)/(81 lambda_P^3).
```

At the chosen root, `ord h>=1`, `ord R>=1`, hence `ord v>=1` and `ord(hv)>=2`. Because `z0!=0`,

```text
E=d1 t0 z0 q+O(q^2),
P11=-(d1 t0 z0)/(81 lambda_P^3) q+O(q^2).
```

Therefore

```text
ord a1 >= -1,
ord a2 >= -2,
ord a3 >= -3,
ord a4 =  -5,
ord ai >= -6  for 5<=i<=12.
```

The bounds for `a1,a2,a3` use respectively

```text
h,
s=(h^2+r u)/(3 lambda_P),
P12=(W+3hU+h^3)/(27 lambda_P^2),
```

while `a5,...,a12` have polynomial numerators over at most `r^3`.

## 3. Unique depth-twelve pole

For a monomial in `[T^12] A^(5/3)`, assign to each factor `ai` the pole bound above. Among all partitions of `12`, the unique maximal pole weight is

```text
15,
```

and it occurs only for

```text
12=4+4+4.
```

Thus the unique most singular common-power term is `a4^3`. Its coefficient is exactly

```text
[T^12] A^(5/3) :  -5/81 * a4^3.
```

Every other common-power monomial has pole order at most `14`.

The transported resonance terms are much less singular:

```text
[T^7] A^(4/3)/c      has pole order at most 10,
a2/c^2               has pole order at most 6.
```

Multiplication by the literal prefactor `lambda_Q w^2 r^5` contributes a zero of order `10`. Consequently `Q13` has a unique possible `q^-5` term, coming from `a4^3`.

Using

```text
a4
 = - z0/(81 lambda_P^4 d1^5 t0^2) q^-5 + O(q^-4),
```

one obtains

```text
boxed:
[ q^-5 ] Q13
 =
 5 lambda_Q alpha^2 z0^3
 /(81^4 lambda_P^12 d1^5 t0).
```

All factors are nonzero: `alpha!=0` because `r(0)!=0`, and `d1,t0,z0,lambda_P,lambda_Q` are units by definition. No other term has the same pole order, so cancellation is impossible.

Hence

```text
boxed:
z(alpha)!=0 at an h-contact double root is impossible.
```

This conclusion does not use the contact discriminant or the pointwise `P10,P9` pivots; it survives them automatically.

## 4. Global consequence

The Q15 second-Hermite packet already gave

```text
non-contact double root  => z(alpha)=0.
```

The present Q13 pole excludes the only remaining alternative at a contact double root. Therefore `z` vanishes at every root of the squarefree double-root divisor `d`:

```text
boxed: d | z.
```

Since `E=d tau z` and `r=d^2 tau`,

```text
boxed: r | E.
```

Write

```text
z=d z1,
E=r z1.
```

The rootwise Q15 `P10` values now globalize uniformly. At a double root the zero-`z` formula becomes

```text
P10(alpha)=-alpha h(alpha) z1(alpha)/(243 lambda_P^4),
```

and at a simple root of `tau` the earlier perfect-square formula gives the same value. Hence

```text
boxed:
sigma=rad(r)
 | (243 lambda_P^4 P10 + w h z1).
```

This is a compatibility congruence, not yet an obstruction.

## 5. New sharp frontier

The contact/nonzero-`z` branch is closed. The `a=1` row now enters Q13 with

```text
z=d z1,
E=r z1,
sigma | (243 lambda_P^4 P10+w h z1),
rho=b rho1,
b=d/gcd(d,h).
```

The only surviving double-root cells are zero-`z` cells. The next calculation should substitute these global lifts into the complete Q13 numerator, rather than continue root-by-root with the now-dead contact discriminant branch. In particular:

1. eliminate `P10` modulo `sigma` using the displayed congruence;
2. compute the remaining Q13 residue on contact and non-contact zero-`z` roots simultaneously;
3. test whether the free `P9`/later source bands provide a genuine Artin interpolation or whether a new full-radical divisor is forced;
4. only then descend to Q12/Q11 or return to `deg a>0`.

The adjacent checker `check_f2_a1_q13_contact_nonzero.py` verifies the literal depth-11/12 source minima, the unique pole partition, the coefficient `-5/81`, the resonance pole bounds, and the exact nonzero `q^-5` coefficient.

JC2 remains **OPEN**.
