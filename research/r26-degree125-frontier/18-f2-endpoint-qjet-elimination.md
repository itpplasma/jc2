# R26 — every `Q`-side endpoint one-jet is fixed by zero-row Hermite data

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

The depth-28 deflation of notes 16--17 leaves an apparent danger: perhaps a late native `Q` band can simply tune the nonzero endpoint and make the local double-root calculation vacuous. This note removes that possibility.

At any double root of `r`, the value and first derivative of every `q_j` that can contribute to `E_36` are already determined by the fifth and sixth local Hermite coefficients of the earlier zero row `E_j`. There is one resonance exception at `j=25`: its **value** remains free, but the endpoint coefficient of that value is exactly zero, while its derivative is fixed. Hence no late `Q`-band value/one-jet is a free endpoint pivot.

This does not yet close Family F2. The determined jets are functions of earlier `P`-side data and lower `q` jets, so one scalar compatibility still has to be computed.

## 1. Universal local shape at a double root

Let `alpha` be any double root of `r`, and put

```text
s=w-alpha.
```

Since `alpha!=0`, the leading raw coefficient

```text
p0=lambda_P (w r)^3
```

has exact local order six:

```text
p0=c6 s^6+c7 s^7+O(s^8),
c6!=0.
```

Fix a depth `j<36`. In row `E_j`, the only terms containing the new coefficient `q_j` come from the pair `(i,j)=(0,j)`. Put

```text
beta=25-j
```

and write

```text
E_j
 = -15 p0 q_j' + beta p0' q_j + N_j,
```

where `N_j` is independent of `q_j`.

Because `p0` has order six and `p0'` order five, `q_j` first enters this row at Hermite order five.

Write

```text
q_j=Q0+Q1 s+O(s^2),
N_j=n5 s^5+n6 s^6+O(s^7).
```

The coefficients of `s^5,s^6` in the exact zero row are

```text
boxed:
6 beta c6 Q0+n5=0,

boxed:
(6 beta-15)c6 Q1+7 beta c7 Q0+n6=0.
```

Since `6 beta-15=3(2 beta-5)` never vanishes for integral `beta`, the derivative `Q1` is always determined.

## 2. Nonresonant depths `j!=25`

For `beta!=0`, both value and derivative are fixed:

```text
boxed:
Q0=-n5/(6 beta c6),

boxed:
Q1=-(7 beta c7 Q0+n6)/((6 beta-15)c6).
```

Thus no `q_j` with `j!=25` can supply a free value or first-derivative parameter to the endpoint after the actual zero row `E_j` is imposed through its first two nontrivial double-root Hermite layers.

## 3. The unique resonance `j=25` cancels out of the endpoint

At `j=25`,

```text
beta=0.
```

The two equations reduce to

```text
boxed: n5=0,
boxed: Q1=n6/(15 c6),
```

while `Q0=q_25(alpha)` is free. This is exactly the depth-25 homogeneous resonance.

Now inspect how `q_j` enters the endpoint row. There `i=36-j`, so its contribution is

```text
C_j
 =(21-j) p_(36-j) q_j'
 +(25-j) p_(36-j)' q_j.
```

In terms of `beta=25-j`,

```text
C_j
 =(beta-4) p_(36-j) q_j'
 + beta p_(36-j)' q_j.
```

At the resonance `j=25`, `beta=0`, hence

```text
boxed:
C_25=-4 p_11 q_25'.
```

The free value `q_25(alpha)` disappears identically, while `q_25'(alpha)` is already fixed by `n6/(15c6)`.

Therefore the only local `Q` resonance which leaves a free value is invisible to the endpoint in exactly that free direction.

## 4. This covers every `Q` coefficient in `E_36(alpha)`

At a double root, note 16 gives

```text
q_j(alpha)=q_j'(alpha)=0, 0<=j<5,
p_i(alpha)=p_i'(alpha)=0, 0<=i<3.
```

Hence in `E_36(alpha)`:

- `j<5` contributes nothing;
- `j>33` pairs with `i=36-j<3` and contributes nothing;
- the only possibly nonzero `Q`-side jets are exactly

```text
5<=j<=33.
```

Every one of these has just been covered by the preceding elimination, including the resonance `j=25`.

So:

```text
boxed:
there is no free Q-side value/one-jet endpoint pivot at a double root.
```

## 5. Explicit highest-depth example: `q33`

For `j=33`, `beta=-8`. Write

```text
N_33=n5 s^5+n6 s^6+...,
q33=Q0+Q1 s+....
```

Then

```text
Q0=n5/(48c6),
Q1=(n6-56c7 Q0)/(63c6).
```

If

```text
p3=A0+A1 s+...,
```

the `q33` contribution to `E_36(alpha)` is

```text
-12 A0 Q1-8 A1 Q0
```

and therefore equals

```text
boxed:
-4 A0 n6/(21c6)
 +(2 A0 c7/(9c6^2)-A1/(6c6)) n5.
```

Thus even the apparently latest endpoint band `q33` can be eliminated exactly using only the two first nontrivial Hermite coefficients of the earlier zero row `E33`.

## 6. Sharp remaining blocker

The endpoint problem is now one-sided in a precise sense. The next calculation should not search for a free late `Q` coefficient. Instead:

1. For each `5<=j<=33`, compute only the `s^5,s^6` residual coefficients `n5,n6` of `N_j`; use the closed formulas above to eliminate `q_j(alpha),q_j'(alpha)`.
2. Substitute those eliminated one-jets into `E_36(alpha)`.
3. Keep the `P` bands literal. They are forcing data for the linear Jacobian equation and are **not** eliminated by the argument above.
4. Use the already-established `a=1` divisibilities/Q13-Q12 Hermite relations to simplify the resulting scalar.
5. If the scalar is forced to zero, it contradicts `E_36(alpha)=-kappa`. If a native `P`-band jet survives with nonzero coefficient, reconstruct it as an exact endpoint-compatible control and close this endpoint mechanism as interpolation-compatible.

This is substantially smaller than expanding the full row `E_36` with all late `Q` bands at once.

The adjacent checker verifies the universal two-coefficient Hermite system, the `j=25` resonance cancellation, and the displayed `q33` elimination formula.

JC2 remains **OPEN**.
