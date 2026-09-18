# R26 — exact `(1,2)` RNS endpoint crosswalk: the apparent `d=2` shortcut is not available

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

Packet 23 proves a useful obstruction for a standard common-prefix chart `w=x t^d`: at a repeated root the endpoint transport resonates only at `(d,e)=(2,2)`, and that resonance has a nonzero logarithmic residue. The standing RNS fallback repeatedly uses a primitive `(1,2)` toric chart, so it is tempting to identify those two occurrences of `2` and declare every repeated RNS face root impossible.

That identification is false. The literal RNS normalization has an additional exponent

```text
delta = 2v-u,
```

and after an exact monomial-coordinate crosswalk the endpoint transport is governed by `delta`, not by the geometric exponent `2`. The resulting theorem is still useful: it gives the exact RNS resonance `e=delta`. But in the maximal-face sector used by R23, every nonzero face-root multiplicity is strictly smaller than `delta`, so packet 23 cannot close the fallback by notation alone.

## 1. Literal RNS chart and monomial crosswalk

Use the R23 primitive `(1,2)` chart

```text
x=t z,
y=t^-2 z^-1,
delta=2v-u,
```

with normalized common-prefix pair

```text
p_R=t^(r delta) P(tz,t^-2 z^-1),
q_R=t^(s delta) Q(tz,t^-2 z^-1),

(p_R)_0=C(z)^r,
(q_R)_0=lambda_Q C(z)^s.
```

Introduce the literal monomial coordinates

```text
tau=x,
w=x^2 y.
```

Then exactly

```text
w=z,
tau=t z,
t=tau/w,

x=tau,
y=w tau^-2.
```

Define instead

```text
p=tau^(r delta) P(tau,w tau^-2),
q=tau^(s delta) Q(tau,w tau^-2).
```

Because `t=tau/w`,

```text
p=w^(r delta) p_R(tau/w,w),
q=w^(s delta) q_R(tau/w,w).
```

Hence the leading common root in this chart is

```text
boxed:
c(w)=w^delta C(w),

p0=c^r,
q0=lambda_Q c^s.
```

At every nonzero root of `C`, multiplication by `w^delta` is a unit, so the multiplicity of the common root is unchanged.

## 2. Exact Keller numerator

The monomial chart has

```text
det d(x,y)/d(tau,w)=tau^-2.
```

Writing `lambda` for the leading scalar in `p0=lambda c^r` if one does not normalize it to one, direct differentiation gives

```text
F
 =-r delta p q_w
  +s delta p_w q
  +tau(p_tau q_w-p_w q_tau).
```

The Keller identity is therefore

```text
boxed:
F=kappa tau^N,
N=(r+s)delta-1.                            (1)
```

This is the point at which the naive `d=2` import fails: the normalization exponents are `r delta,s delta`, not `2r,2s`.

## 3. Common-prefix endpoint equation

Assume, exactly as in packet 23, that the zero rows below `N` are absorbed by one formal common root. If a residual first appears at depth `m<N`, its leading coefficient satisfies

```text
delta c R_m'-(s delta-m)c'R_m=0,
```

up to the harmless overall sign convention for `F`. Thus a simple root indexes the resonance ladder by multiples of `delta`, not by multiples of two.

At the first nonzero row write

```text
q-q_dep=tau^N rho(w)+O(tau^(N+1)).
```

Using `(1)` and setting

```text
A=c^(r-1) rho,
K=kappa/(r lambda),
```

gives the exact RNS endpoint transport

```text
boxed:
delta c A'+(delta-1)c'A=-K.                (RNS-EP)
```

The sign of `K` depends only on the numerator convention and is irrelevant below; `K!=0` is the load-bearing fact.

## 4. The genuine RNS resonance is `e=delta`

Let `alpha!=0` be a root of `C`, hence of `c`, of multiplicity `e`. To match a nonzero constant right side, the leading Laurent order is again

```text
A ~ a (w-alpha)^(1-e).
```

The leading multiplier in `(RNS-EP)` is

```text
boxed:
delta(1-e)+(delta-1)e=delta-e.             (2)
```

Thus the only endpoint resonance is

```text
boxed:e=delta.                              (3)
```

It is a genuine logarithmic obstruction. At such a root choose a formal unit root and write

```text
c=g^delta,
g=(w-alpha)v(w),
v(alpha)!=0.
```

Then `(RNS-EP)` becomes

```text
boxed:
(g^(delta-1)A)'=-K/(delta g).               (4)
```

The right side has nonzero residue `-K/(delta v(alpha))`, whereas the derivative of a Laurent series has zero residue. Hence a common-prefix RNS cell with a nonzero face root of multiplicity exactly `delta` cannot survive.

## 5. Why this does not close the R23/R25 fallback

For the maximal-span R23 face,

```text
C(z)=z^(u-v-d0) F_d0(z),
d0=floor(u/2),
F_d0(0)!=0.
```

Every nonzero root multiplicity satisfies

```text
e <= d0=floor(u/2).
```

But `v>u>0` gives

```text
delta=2v-u >= u+2 > floor(u/2).
```

Therefore

```text
boxed:e<delta for every nonzero maximal-face RNS root.}
```

So none of these roots is at the endpoint resonance. In particular, a repeated root in the primitive `(1,2)` chart is **not** excluded merely because the monomial invariant is `x^2 y`.

This is a useful negative audit: packet 23 remains valid, but its `d=2` theorem cannot be consumed by the current RNS fallback without a different literal normalization whose common-prefix exponent is actually two.

## 6. Strategic consequence

1. Keep the generalized RNS resonance `(3)` as a reusable exact theorem.
2. Mark the proposed “primitive `(1,2)` therefore packet-23 double-root contradiction” shortcut **closed-inapplicable** for the standing maximal-face RNS sector.
3. Do not spend another cycle trying to attach packet 23 to `g=42` by notation alone. The next RNS use would require an actual cell with common-prefix normalization exponent equal to its root multiplicity.
4. The primary effort should remain on the `(75,125)` F2 S211 endpoint, where the live obligation has already collapsed to the two simple-orbit scalars.

This packet proves neither Family F2 nor unrestricted JC2. It prevents a false fallback closure and identifies the exact resonance that a future RNS chart would have to hit.
