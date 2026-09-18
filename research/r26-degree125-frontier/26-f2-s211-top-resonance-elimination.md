# R26 — exact elimination of the two top S211 resonance constants

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

Packet 25 shows that, at the native simple root `w=0`, the late P-bands `p_22,...,p_36` cannot directly change the endpoint principal part of `D36` once the resonance constants are fixed. Their only remaining late channels are `beta_6` and `beta_7`, fixed by the depth-30 and depth-35 polynomiality conditions. This note eliminates those two constants exactly.

The gain is a further compression of the S211 symmetry-core endpoint: the two remaining simple-orbit endpoint scalars are now an intrinsic Laurent residue of the lower dependent modes. No free high resonance parameter remains.

## 1. Separate the top two resonances

At `w=0`, write

```text
c(w)=c1*w+c2*w^2+O(w^3),
c1!=0.
```

Let

```text
R_m=[t^m] sum_(k=0)^5 beta_k t^(5k) h^(5-k).
```

The `k=5` summand is `beta_5 t^25` and contributes only at depth 25. Hence it does not affect the formulas below, but retaining it in the notation is harmless.

The full dependent coefficients at the three relevant depths are

```text
qdep_30 = R30 + beta_6/c,

qdep_35 = R35
          + beta_6 [t^5]h^-1
          + beta_7/c^2,

D36 = R36
      + beta_6 [t^6]h^-1
      + beta_7 [t^1]h^-2.                  (1)
```

Packet 25 gives the pole bounds

```text
ord_0 R30 >= -1,
ord_0 R35 >= -2,
ord_0 R36 >= -2,
ord_0 [t^5]h^-1 >= -2,
ord_0 [t^6]h^-1 >= -2,
ord_0 [t^1]h^-2 >= -2.
```

Thus only the displayed principal parts matter.

## 2. Depth 30 fixes `beta_6`

Write

```text
a = [w^-1] R30.
```

Since

```text
1/c = (1/c1)w^-1 + O(1),
```

polynomiality of the actual depth-30 coefficient gives

```text
boxed:
beta_6 = -c1 a.                            (2)
```

There is no additional depth-30 condition because `R30` has at most a simple pole.

## 3. Depth 35 fixes `beta_7` and leaves one compatibility identity

Substitute `(2)` and define

```text
T5=[t^5]h^-1,
S35=R35-c1*a*T5.
```

Write its principal part as

```text
S35 = b2 w^-2 + b1 w^-1 + O(1).
```

Also

```text
1/c^2
 = c1^-2 w^-2
   -2c2 c1^-3 w^-1
   +O(1).
```

The double-pole coefficient of

```text
qdep_35=S35+beta_7/c^2
```

therefore forces

```text
boxed:
beta_7=-c1^2 b2.                           (3)
```

The simple-pole coefficient then gives the exact depth-35 compatibility condition

```text
boxed:
b1+2(c2/c1)b2=0.                           (4)
```

Thus `beta_7` is not a free endpoint pivot. Once depth 35 is polynomial, it is fixed by the lower dependent modes, and the remaining simple pole is already an earlier zero-row constraint.

## 4. Endpoint principal part after elimination

Put

```text
T6=[t^6]h^-1,
U1=[t^1]h^-2.
```

Using `(2)`--`(3)` in `(1)` gives

```text
boxed:
PP_0(D36)
 = PP_0(R36-c1*a*T6-c1^2*b2*U1).            (5)
```

This is the desired resonance-free endpoint formula. Every quantity on the right is determined by the lower dependent modes and the depth-30/depth-35 zero-row polynomiality problem.

The two explicit high-mode shapes from packet 25 remain

```text
U1=-2h1/c^3,

PP_0(T6)
 =PP_0(-h6/c^2+2h1*h5/c^3).                (6)
```

Equations `(4)`--`(6)` are the complete top-resonance contribution to the S211 native simple-root endpoint.

## 5. Concrete S211 target at `w=0`

For the S211 passport scaled to the double root `w=1`, packet 22 gives the exact rational endpoint correction

```text
-rho
 = C0/(s^5(1+s^3)^2),
C0=K/(3 gamma^3),
s=w-1.
```

Its partial fraction at the native simple root is

```text
PP_(w=0)(-rho)
 = -K/(27 gamma^3) w^-2
   -7K/(27 gamma^3) w^-1.                  (7)
```

Since the actual endpoint coefficient is

```text
q36=D36+rho
```

and must be polynomial, the exact two-scalar target is

```text
boxed:
[w^-2] PP_0(R36-c1*a*T6-c1^2*b2*U1)
 = -K/(27 gamma^3),                         (8)

boxed:
[w^-1] PP_0(R36-c1*a*T6-c1^2*b2*U1)
 = -7K/(27 gamma^3).                        (9)
```

Together with the earlier zero-row compatibility `(4)`, these are the entire symmetry-core simple-orbit endpoint obligation after the high resonance constants have been consumed.

## 6. What remains and what does not

This removes an ambiguity in the live plan.

- `beta_6` and `beta_7` are **not** endpoint freedoms.
- `p_22,...,p_36` have no direct principal-part channel after packet 25.
- the endpoint is now a fixed two-scalar Laurent residual of the lower dependent modes, subject to the already-existing depth-35 compatibility `(4)`.

The next computation should therefore not introduce any new late-band variables. It should expand only enough of `R30,R35,R36,T5,T6,U1` to evaluate `a,b2` and the two coefficients in `(8)`--`(9)`, using the already-derived low-band divisibilities and Q-side one-jet elimination.

A mismatch in either `(8)` or `(9)` excludes the cubic-symmetric S211 core. If both identities hold identically after the lower zero rows are imposed, the endpoint-Hermite mechanism is structurally compatible on that core and must be retired there.

This is not a Family-F2 exclusion and not a proof of JC2.
