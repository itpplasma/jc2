# R30 note 42 — q=3 `[2,1,1,1,1]` fiber/delta closure candidate

19 September 2026. **AUTHOR-PROOF candidate; independent Luna review
required.** This note is a bounded target for the remaining lower
multiplicity-two profile. It does not alter PLAN or the proof graph.
Companion checker:
`check_q3_two-one-one-one-one_fiber_delta.py`.

## Statement and fixed scope

Work in the literal packet-13 q=3, `ell=0`, `r=2` source family with
opposite-face partition `[2,1,1,1,1]`. Retain all absolute root positions

```text
A0=(u-a)^2*(u-c1)*(u-c2)*(u-c3)*(u-c4),
```

with pairwise separation

```text
Delta = product(a-cj)*product_{i<j}(ci-cj) != 0,
```

the literal bands, leakage `lambda=b1+d0 != 0`, affine submersion
`(P_x,P_y)=1`, finite critical contacts, and the fixed opposite-face budget

```text
I_a + I_c1 + I_c2 + I_c3 + I_c4 = 24.
```

No translation of the five absolute positions and no division by `Delta` is
used. The claimed conclusion is only the exclusion of this fixed packet,
under these hypotheses.

## 1. Only the double root can carry origin-side contact

Write

```text
R(u)=product_j (u-cj),       A0=(u-a)^2 R(u).
```

The position-honest derivative factorization is

```text
A0'=(u-a)*(2*R+(u-a)*R').
```

The second factor has value `2*R(a)`, a unit under `Delta != 0`; at each
simple root `cj`,

```text
A0'(cj)=(cj-a)^2*product_{k!=j}(cj-ck) != 0.
```

Consequently `gcd(A0,A0')=u-a`. At every other root `xi` of `A0'`,
`A0(xi) != 0`, while the order-zero Euler polar equation is

```text
G(0,u)=4*A0(u),       F(0,u)=Psi_u(0,u)=A0'(u).
```

Thus the only origin-side critical graph is the smooth graph through `u=a`.
Its Hensel unit is

```text
Psi_uu(0,a)/2=A0''(a)/2=product_j (a-cj) != 0.
```

The fixed budget therefore forces

```text
I_a=24,       I_c1=I_c2=I_c3=I_c4=0.                 (1)
```

The four simple roots are still relevant as horizontal-component pivots
below; they are not polar contact branches at `s=0`.

## 2. Exhaustive `B0` strata at the double root

Use the literal packet bands

```text
Psi=A0+s*B0+s^2*C0+s^3*D0+s^4*E0,
B0=b0+b1*u+b2*u^2,       D0=d0-b2*u,
```

and `G=4*Psi-s*Psi_s`. On the smooth critical graph at `a`, the direct
series calculation gives

```text
g1=3*p,
g2=2*(C0(a)-q^2/(4*w^2)),
g3=D0(a)-q*C1(a)/(2*w^2)+b2*q^2/(4*w^4)-zeta*q^3/(4*w^5),
g4=0,
```

where `p=B0(a)`, `q=B0'(a)`, and `w^2=A0''(a)/2` is the unit above.

There are three cases:

1. If `B0=0`, then `b2=0`, `lambda=d0`, and after the possible `g2=0`
   condition the coefficient `g3=d0=lambda` is nonzero. Hence `I_a<=3`,
   contradicting (1).
2. If `B0(a)!=0`, then `g1` is nonzero and `I_a=1`, again contradicting
   (1).
3. The only remaining nonzero stratum has `B0(a)=0`. It is either a simple
   zero, `B0'(a)!=0`, or a double zero, `B0=b2*(u-a)^2` with `b2!=0`.

The checker derives the displayed coefficients and verifies this exhaustive
split without dividing by `lambda`, `B0'(a)`, or `b2`.

## 3. Compactified fiber and horizontal pivots

For the remaining high-contact stratum, let `t(s)` be the critical graph at
`a`, `phi(s)=Psi(s,a+t(s))`, and `K=[s^4]phi`. Set

```text
f_K(s,u)=Psi(s,u)-K*s^4.
```

Its closure has exact bidegree `(4,6)`: the `u^6` coefficient is one and the
`s^4` coefficient `E0-K` is monic of degree four. There are no boundary-line
components, so

```text
p_a=(4-1)*(6-1)=15.                                  (2)
```

At the unique point over `u=infinity`, use the `P`-chart coordinate
`x=1/s` near `x=0`, put `V=1/u`, and set
`H(x,V)=V^6*(P(x,1/V)-K)`. The literal packet identity is

```text
H(X,X^2)=X^12*(-K+lambda*X+(a1+c0)*X^2+b0*X^3+a0*X^4),
H_V(X,X^2) in X^8*C[X],
H_VV(0,0)=2.                                         (3)
```

Since `lambda!=0`, the corner has parameter-Morse form `Y^2+X^12` when
`K!=0` and `Y^2+X^13` when `K=0`. In either case

```text
delta_infinity=6,       number of local branches <=2.  (4)
```

There is no horizontal component on the remaining strata. The position-honest
pivots are

```text
[x^4]P_y(x,cj) = A0'(cj) != 0,
[x^3]P_y(x,a)  = B0'(a)   != 0       (simple B0 zero),
[x]P_y(x,a)    = D0'(a)   = -b2 != 0 (double B0 zero). (5)
```

Indeed a horizontal component would force `P(x,rho)-K` to be constant; if
`P_y(x,rho)` were nonconstant it would have an affine zero, contradicting
submersion, while (5) supplies a nonconstant coefficient at every possible
root `rho` of `A0`. Therefore every global component is nonconstant in `u`
and meets the unique corner. With `R<=2` global components, the normalization
sequence gives the away-corner bound

```text
sum_(p != infinity) delta_p <= p_a+R-1-delta_infinity
                         <= 15+2-1-6 = 10.           (6)
```

## 4. Contact-24 contradiction

The Euler identity along the critical graph is

```text
G(s,a+t(s))=4*phi(s)-s*phi'(s).
```

By (1), `ord_s G=24`. After subtracting the resonant term `K*s^4`, the
fiber restriction therefore has order exactly 24. Since the transverse
second derivative is a unit, parameter-Morse splitting gives the completed
local fiber equation

```text
Y^2+s^24*unit=0.
```

Its local delta invariant is

```text
delta_a=floor(24/2)=12>10,                            (7)
```

contradicting (6). Hence the literal `[2,1,1,1,1]` profile is excluded at the
stated fixed packet/submersion/budget scope, conditional on the displayed
compactification and Morse facts.

## Scope, failure criterion, and nonclaims

The companion checker verifies the literal packet reconstruction, root
factorization and contact split, both nontrivial `B0(a)=0` pivots, bidegree,
corner identities, and the exact arithmetic `12>10`. It does not perform
ideal saturation, norm elimination, finite-field inference, or a uniform
native theorem. The 24-unit budget and affine submersion are retained as
hypotheses; their derivation for a broader source family is not claimed.

A failure of the root-factor or corner identity, a legal horizontal component
not covered by (5), or failure of the fixed-budget premise is an exact OPEN
falsifier for this bounded closure. Other q=3 profiles, passports, source
cells, and unrestricted JC2 remain outside scope.

## Verification

```text
python3 research/r30-general-polar-rules/check_q3_two-one-one-one-one_fiber_delta.py
```
