# R26 — universal common-prefix endpoint ODE and the unique `d=2` resonance obstruction

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

The F2 endpoint equation of note 18 is not special to `(r,s;d)=(3,5;5)`.  Whenever a toric common-prefix sector has a single formal common root and a simple zero which forces the usual resonance ladder, the first nonzero Keller row always reduces to the same normalized equation

```text
d c A' + c' A = K.
```

This exposes one exact universal obstruction which is invisible in F2: a **double root at toric step `d=2` is impossible**.  It is the unique integral root multiplicity for which the endpoint transport resonates, and the resonance has a nonzero Laurent residue.

This note does not claim that every live RNS sector satisfies the common-prefix hypotheses below.  The result is a reusable closer once those hypotheses are verified literally.

## 1. General toric normalization

Let

```text
w=x t^d,
t=y,
x=w t^-d,
```

and suppose the leading common-prefix pair has coprime positive exponents `r<s`:

```text
p=t^(rd) P,
q=t^(sd) Q,

p0=lambda c(w)^r,
q0=mu c(w)^s,
lambda,mu!=0.
```

Direct differentiation gives the normalized Jacobian numerator

```text
F
 = -rd p q_w + sd p_w q
   +t(p_t q_w-p_w q_t).
```

Since

```text
det d(x,y)/d(t,w)=-t^-d,
```

the Keller identity `J_xy(P,Q)=kappa` is exactly

```text
F=-kappa t^N,

boxed:
N=1+d(r+s-1).                              (1)
```

The F2 value is `1+5(3+5-1)=36`.

## 2. General dependent modes and resonance ladder

Let

```text
h=(p/lambda)^(1/r),
h(0,w)=c(w).
```

For every integer `k`, the normalized series

```text
q^(k)=t^(dk) h^(s-k)
```

has identically zero normalized Jacobian numerator with `p`, because after undoing the toric normalization it is the power `H^(s-k)` of the same formal common root

```text
H=t^-d h.
```

Assume `c` has at least one simple zero.  If a residual first appears at depth `m<N`, its coefficient `R_m` obeys

```text
d c R_m'-(sd-m)c'R_m=0,
```

hence

```text
R_m=constant*c^(s-m/d).
```

The simple zero makes this rational only when `d|m`.  Therefore all zero rows below `N` can be absorbed successively into

```text
q_dep=sum_k beta_k t^(dk) h^(s-k)
```

through depth `N-1`, exactly as in note 18.

## 3. The first nonzero row is always `d c A'+c'A=K`

Write

```text
q-q_dep=t^N rho(w)+O(t^(N+1)).
```

At depth `N` only `p0` and `rho` contribute.  The equation is

```text
-rd lambda c^r rho'
 +(sd-N) lambda r c^(r-1)c' rho
 =-kappa.
```

Equivalently,

```text
d c rho'+(N-sd)c' rho
 = kappa/(r lambda c^(r-1)).
```

Set

```text
A=c^(r-1) rho,
K=kappa/(r lambda).
```

Then

```text
d c A'
 +[N-d(r+s-1)]c'A
 =K.
```

Using `(1)` gives the universal endpoint equation

```text
boxed:
d c A'+c'A=K,
K!=0.                                      (UEP)
```

For F2 this is exactly `5cA'+c'A=K`.

## 4. Root multiplicity and the unique integral resonance

Let `alpha` be a root of `c` of multiplicity `e>=1`, write `u=w-alpha`, and suppose a Laurent solution exists.  To match the constant right side, its leading order must be

```text
A ~ a u^(1-e).
```

The leading coefficient in `(UEP)` is proportional to

```text
d(1-e)+e = d-(d-1)e.                      (2)
```

Thus the only possible resonance is

```text
e=d/(d-1).
```

For integers `d>=2`, `e>=2`, this has the unique solution

```text
boxed:
(d,e)=(2,2).                               (3)
```

All other integral multiplicities are nonresonant at this first endpoint layer.

## 5. The `(d,e)=(2,2)` resonance is impossible

At a double root for `d=2`, `(UEP)` is

```text
2cA'+c'A=K.
```

Write locally

```text
c=u^2 v(u)^2,
v(0)!=0,
```

which is possible over the formal Laurent field after choosing the unit square root.  Then

```text
boxed:
(u v A)' = K/(2 u v).                      (4)
```

The right side has residue

```text
K/(2v(0)) != 0
```

at `u=0`.  The derivative of a Laurent series has zero residue.  Equation `(4)` therefore has **no Laurent solution**.

Hence:

```text
boxed:
under the common-prefix hypotheses above,
a toric step d=2 cannot carry a double root of c in a Keller survivor.
```

This is stronger than a pole-order mismatch: the obstruction is the exact logarithmic residue at the first nonzero Keller row.

## 6. Scope and next use

The theorem is immediately applicable only after a route proves all of the following in the literal source system:

1. a toric chart with integer step `d` and common-prefix powers `r,s`;
2. the zero rows through `N-1` are absorbed by the single formal common root as above;
3. `c` has a simple zero somewhere, so the resonance ladder is genuinely indexed by multiples of `d`;
4. the root under attack is a double root of that same `c`.

No current RNS fallback is declared closed merely because its notation contains an exponent `2`; its chart must first be cross-walked to these hypotheses.  The next repository-wide audit should search the surviving historical standard-pair/RNS sectors for an actual `d=2` repeated-root cell.  Any such cell closes immediately by `(4)`; if none exists, the result remains a reusable exact theorem rather than a terminal step.

JC2 remains **OPEN**.
