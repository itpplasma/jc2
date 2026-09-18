# R26 — contact-free F2 class: exact resonance transport and Q17 residue

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note attacks the highest-priority class from note 04:

```text
gcd(d,h)=1.
```

The second `Q18` Hermite theorem then upgrades the cusp congruences from the squarefree radical to the full quartic:

```text
r | U,
r | V,
r | W.
```

The next literal row, `Q17`, has a remarkably small residue. It determines `P11` modulo the squarefree radical of `r`.

## 1. Exact transport of the depth-five resonance through depth nine

Let

```text
Ahat=1+a1 t+a2 t^2+...,
Bhat=1+b1 t+b2 t^2+...,
Ulog=log Ahat,
L=5 log Ahat-3 log Bhat,
c=w r.
```

The zero Keller rows obey the exact transport equation

```text
(5/t-Ulog_t/3)L_w + (c'/c+Ulog_w/3)L_t = 0.
```

The depth-five resonance starts with

```text
L5=eta/c.
```

There is an exact homogeneous solution

```text
boxed:
L = eta t^5 /(c Ahat^(1/3)).
```

Indeed

```text
L_t/L = 5/t-Ulog_t/3,
L_w/L = -c'/c-Ulog_w/3,
```

so the two terms in the transport equation cancel identically.

No new resonance occurs before depth ten. Therefore, through depth nine,

```text
boxed:
Bhat
 = Ahat^(5/3)
   - eta/(3c) t^5 Ahat^(4/3)
   + O(t^10).
```

This extends and conceptualizes the depth-six/depth-seven transport used in notes 02--03.

## 2. Contact-free full-quartic parametrization

Recall

```text
U = 3 lambda_P s-h^2,
V = 27 lambda_P^2 P12-h^3,
W = V-3hU.
```

In the contact-free class, note 04 proves `r|U,V,W`. Write

```text
U=r u,
W=r v.
```

Then

```text
s = (h^2+r u)/(3 lambda_P),
```

and, because `V=W+3hU`,

```text
P12
 = [h^3+r(v+3hu)]/(27 lambda_P^2).
```

The literal degree bounds remain compatible:

```text
deg u<=3,
deg v<=7,
```

so this is a genuine source-band parametrization, not a formal enlargement.

## 3. Exact Q17 residue

Depth eight is the literal `Q17` row. The resonance correction is the `t^3` coefficient of `Ahat^(4/3)`:

```text
b8
 = [t^8] Ahat^(5/3)
   - eta/(3wr) [t^3] Ahat^(4/3).
```

Use the literal dictionary

```text
a1=P14/(lambda_P r^3),
a2=P13/(lambda_P r^3),
a3=P12/(lambda_P r^3),
a4=P11/(lambda_P r^3),
a5=P10/(lambda_P w r^3),
a6=P9 /(lambda_P w r^3),
a7=P8 /(lambda_P w r^3),
a8=P7 /(lambda_P w r^3),
```

with `P14=r^2 h`, `P13=r s`, and substitute the contact-free formulas above.

After exact cancellation, `Q17` has denominator only one power of `r`:

```text
Q17 = N17 /(59049 lambda_P^8 r).
```

The numerator has the exact decomposition

```text
boxed:
N17
 = 5 lambda_Q w (h v-81 lambda_P^3 P11)^2
   + r R17,
```

for an explicit polynomial `R17` whose detailed form is irrelevant to the residue.

Since every root of `r` is nonzero, polynomiality of the actual literal `Q17` is equivalent to

```text
r | (h v-81 lambda_P^3 P11)^2.
```

All multiplicities of `r` are at most two. Therefore

```text
r | E^2  <=>  rad(r) | E.
```

Hence the contact-free class satisfies the new exact original-source congruence

```text
boxed:
sigma | h v - 81 lambda_P^3 P11.
```

Equivalently, at every root `alpha` of `r`,

```text
81 lambda_P^3 P11(alpha)=h(alpha)v(alpha).
```

The depth-five resonance parameter `eta` does not enter this root residue; it is confined to the `r R17` part and therefore cannot repair or alter the congruence.

## 4. What this gains

The contact-free class is now parametrized by

```text
P14=r^2 h,
P13=r s,
U=r u,
W=r v,
sigma | h v-81 lambda_P^3 P11,
```

with

```text
deg h<=3,
deg u<=3,
deg v<=7,
deg P11<=11.
```

Thus `P11` is no longer an unconstrained band polynomial: its values at all distinct roots of `r` are fixed by the lower source data. This is exactly the Hermite information the previous frontier sought.

There is no contradiction yet. The ordinary degree bounds are large enough to interpolate these values, so counting alone would be invalid.

## 5. Next producer

Continue only this reduced contact-free system to `Q16` (depth nine). The same exact resonance transport remains valid. Before expansion, write

```text
h v-81 lambda_P^3 P11 = sigma z
```

and keep the quotient polynomial `z` explicit. The `Q16` denominator is `r^2`; its first raw residue is proportional to

```text
h (h v-81 lambda_P^3 P11)^2,
```

so after the `sigma` factor is inserted the decisive information lies at the double-root derivative layer. Compute that layer in the variables `d,tau,h,u,v,z` rather than returning to the unreduced bands.

If this layer forces `d|z`, then the Q17 congruence upgrades from `sigma` to `r`, which is the natural next common-power lift. If not, the exact surviving derivative relation is the next finite Hermite datum.

The checker `check_f2_contactfree_q17.py` verifies the exact resonance solution, the Q17 denominator reduction, the square residue, and the equivalence `r|E^2 <=> sigma|E` for the two allowed multiplicity patterns.
