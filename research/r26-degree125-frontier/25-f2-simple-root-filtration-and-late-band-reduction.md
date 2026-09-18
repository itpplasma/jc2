# R26 — F2 simple-root filtration and late-band endpoint reduction

18 September 2026. **AUTHOR-PROOF + exact combinatorial checker.** Terminal verdict: **OPEN**.

The S211 cubic-symmetry packet reduces the invariant endpoint to two scalar conditions on the simple-root orbit. This note attacks those two conditions at the cheapest representative, `w=0`, directly from literal source support.

The result is not yet a mismatch. It is a sharp dependency reduction: at fixed resonance constants, the direct contribution of every P-band `p_n` with `22<=n<=36` to the simple-root principal part of `D36` is regular. Thus those fifteen late P-bands cannot directly tune either endpoint scalar. The only late channels which can still carry their influence are the two negative-power resonance constants `beta_6,beta_7`, fixed at depths `30,35` by the earlier polynomiality problem. This reduces the next calculation from all late native bands to a low-band principal-part computation plus two already-identified resonance channels.

## 1. Literal simple-root support

Recall

```text
w=x t^5,
p=t^15 P(w t^-5,t)=sum_n p_n(w)t^n.
```

An original monomial `x^i t^j` contributes to `p_n` only when

```text
n=15+j-5i,
j>=0.
```

Therefore at the native simple root `w=0`,

```text
boxed:
ord_0 p_n >= max(0,3-floor(n/5)).           (P-filtration)
```

This is exact support information; no Keller row is used.

## 2. The formal cube root inherits a five-step pole filtration

Let

```text
p=lambda_P h^3,
h=sum_(n>=0) h_n(w)t^n,
h_0=c=w r,
r(0)!=0.
```

Since `ord_0 c=1`, the coefficient identity at depth `n` is

```text
p_n/lambda_P = 3c^2 h_n + S_n,
```

where every term of `S_n` uses only `h_j` with `j<n`.

Inductively,

```text
boxed:
ord_0 h_n >= 1-floor(n/5).                  (H-filtration)
```

Indeed, if `n=a+b+d`, then

```text
floor(a/5)+floor(b/5)+floor(d/5) <= floor(n/5),
```

so every nonlinear cubic term has order at least `3-floor(n/5)`. The literal bound on `p_n` is at least that value while it is positive, and is regular afterwards. Dividing the resulting numerator by `c^2` gives `(H-filtration)` in every case.

It is useful to divide by the simple zero once:

```text
h=c U,
U=1+sum_(n>=1) u_n t^n,
u_n=h_n/c.
```

Then

```text
ord_0 u_n >= -floor(n/5).
```

Consequently, for **every integer power** `m` (positive, zero or negative), formal binomial expansion gives

```text
boxed:
ord_0 [t^N] h^m >= m-floor(N/5).            (integer-power filtration)
```

The negative powers are important because the dependent normal form contains `h^-1,h^-2`.

## 3. Endpoint pole order is automatically at most two

The dependent endpoint coefficient is

```text
D36=[t^36] sum_(k=0)^7 beta_k t^(5k) h^(5-k).
```

For the `k`th mode put

```text
m=5-k,
N=36-5k.
```

The integer-power filtration gives

```text
ord_0 [t^N]h^m
 >= (5-k)-floor((36-5k)/5)
 =-2.
```

Thus

```text
boxed:ord_0 D36 >= -2.}
```

This recovers, directly from literal support and formal-root algebra, exactly the double-pole size demanded by the S211 endpoint correction at the native simple root. No higher pole can appear.

## 4. Direct sensitivity to a late P-band

Fix the resonance constants `beta_k` and all lower P-bands, and vary one coefficient `p_n`, `n<=36`. From `p=lambda_P h^3`, the first variation at that depth is

```text
delta h_n = delta p_n/(3 lambda_P c^2).
```

Its contribution to `D36` is

```text
delta D36
 =delta h_n * sum_k beta_k(5-k)
    [t^(36-5k-n)] h^(4-k),                 (5)
```

where only terms with nonnegative displayed t-degree occur.

Set

```text
Q=floor((36-n)/5).
```

For every contributing `k`,

```text
ord_0 [t^(36-5k-n)]h^(4-k)
 >= (4-k)-floor((36-n-5k)/5)
 =4-Q.
```

After the `c^-2` in `delta h_n`, equation `(5)` therefore gives

```text
boxed:
ord_0(delta D36) >= 2-floor((36-n)/5)+ord_0(delta p_n).  (6)
```

In particular, for

```text
22<=n<=36
```

one has `floor((36-n)/5)<=2`, and every literal `delta p_n` is regular. Hence

```text
boxed:
22<=n<=36
=> the direct variation of D36 is regular at w=0.       (7)
```

So none of the fifteen latest P-bands can directly change either the `w^-2` or `w^-1` coefficient which forms the S211 simple-orbit endpoint pair.

## 5. What late dependence remains

There is one important qualification. The constants `beta_k` are themselves fixed successively by the resonance rows `5k`. Varying a late P-band can therefore affect `D36` indirectly by changing a later `beta_k`.

But the endpoint structure makes this very small:

- `beta_0,...,beta_4` are fixed at depths at most `20`, so bands `p_22,...` cannot affect them;
- the `k=5` mode is `beta_5 t^25 h^0=beta_5 t^25`, so it contributes **nothing** to `D36`;
- only `beta_6` and `beta_7`, fixed at depths `30` and `35`, can transmit late-band dependence into the endpoint principal part.

Therefore the complete late-band uncertainty is reduced to

```text
boxed:
late P bands p_22,...,p_36
can affect the S211 simple-root endpoint pair only through beta_6,beta_7.  (8)
```

This does not say that `beta_6,beta_7` are free. On the contrary, the depth-30 and depth-35 polynomiality conditions determine their pole-cancelling values. The next calculation should consume those two earlier resonance equations rather than reopen fifteen independent endpoint bands.

## 6. Explicit top-resonance shapes

The two surviving channels enter `D36` as

```text
beta_6 [t^6]h^-1,
beta_7 [t^1]h^-2.
```

The second one is especially simple:

```text
boxed:
[t^1]h^-2 = -2 h_1/c^3.                    (9)
```

For the first, writing `h=c(1+sum u_n t^n)`, only the singular part of `[t^6](1+...)^-1` can involve `u_5,u_6`; hence

```text
boxed:
PP_0([t^6]h^-1)
 =PP_0(-h_6/c^2 + 2 h_1 h_5/c^3).          (10)
```

All other terms are at worst simple after the outer `c^-1`, and are determined by the lower local jets. Equations `(9)`--`(10)` identify the exact two high-resonance channels which must be carried into the remaining two-scalar test.

## 7. Strategic consequence

The symmetry-core computation should no longer treat the whole depth-36 source rectangle as an undifferentiated interpolation problem.

1. Work at `w=0` and compute the principal part of `D36` using the filtration above.
2. Eliminate `beta_6` from the **depth-30 polynomiality condition** and `beta_7` from the **depth-35 polynomiality condition** before evaluating the endpoint.
3. After that elimination, only P-bands through `21` can enter directly. Use the already-fixed Q-side one-jet data rather than introducing new Q pivots.
4. If the resulting two scalars equal the required S211 pair identically, the simple-orbit Hermite producer is structurally compatible and should be retired. If either scalar has a nonzero residual, S211 is excluded.

This is a dependency theorem, not a Family-F2 exclusion. It narrows the live endpoint algebra to the exact two resonance eliminations which should be computed next.
