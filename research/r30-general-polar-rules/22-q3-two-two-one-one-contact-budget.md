# R30 note 22 — q=3 `[2,2,1,1]` position-honest contact-budget filter

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED; independent
review pending.** The q=3 frontier and the unrestricted JC2 remain **OPEN**.
Companion checker:
`check_q3_two-two-one-one_budget_filter.py`.

This note records one bounded checkpoint for the literal packet-13 opposite
face

```text
A0=(u-a)^2*(u-a-h)^2*(u-c)*(u-d),
```

where `a,a+h,c,d` are pairwise distinct. It retains all four absolute
positions; no translation covariance or unrecorded normalization is used.
The hypotheses are the literal packet bands, `lambda=b1+d0 != 0`, the
submersion hypothesis, and the fixed 24-unit opposite-face polar budget. The
result filters every quadratic `B0` zero distribution relative to the two
double roots. It does not close the remaining two-double-zero contact system.

## 1. Literal packet and position-honest roots

Write

```text
Psi=A0+s*B0+s^2*C0+s^3*D0+s^4*E0,
P(x,y)=x^4*Psi(1/x,y),

B0=b0+b1*u+b2*u^2,
C0=c0+c1*u+c2*u^2-2*a4*u^3-2*a5*u^4-2*u^5,
D0=d0-b2*u,
E0=u^4+a5*u^3+a4*u^2-(c2+a3)*u-(c1+a2).
```

Here `a0,...,a5` are the coefficients of the actual factored `A0`; they are
not coefficients after translating a root to zero. The root-separation unit
is

```text
Delta=(-h)*(a-c)*(a-d)*(a+h-c)*(a+h-d)*(c-d) != 0.       (1)
```

The exact identities

```text
gcd(A0,A0')=(u-a)*(u-a-h),
A0'(c)=(c-a)^2*(c-a-h)^2*(c-d),
A0'(d)=(d-a)^2*(d-a-h)^2*(d-c)                         (2)
```

show that the only roots of `A0` which are also roots of `A0'` are the two
double roots. At any other finite root `xi` of `A0'`, `A0(xi) != 0`, so the
Euler polar equation `G=4*Psi-s*Psi_s` has `G(0,xi) != 0`. At `c,d`,
`Psi_u(0,c)=A0'(c) != 0` and similarly at `d`; there is no critical graph
there. Thus the positive origin-side polar contacts in this profile are
exactly the contacts at `a` and `a+h`.

At the double roots the Hensel unit is explicitly

```text
w_a^2     = A0''(a)/2   = h^2*(a-c)*(a-d),
w_{a+h}^2 = A0''(a+h)/2
                     = h^2*(a+h-c)*(a+h-d),             (3)
```

and is nonzero by (1). No division by a root separation is made below; (3)
is only the audit of the unit used by the local critical graph.

## 2. Local Euler contacts at a double root

Fix either `rho` in `{a,a+h}` and put `u=rho+t(s)`. Locally write

```text
A0=w^2*t^2+2*w*z*t^3+A4*t^4+...,
B0=p+q*t+r*t^2,
C0=C0l+C1l*t+C2l*t^2+...,
D0=D0l+D1l*t+...,
```

where `w^2=A0''(rho)/2` is the unit in (3), `p=B0(rho)`,
`q=B0'(rho)`, and `r=b2`. Solving `Psi_u=0` for the smooth critical graph
and expanding `G=4*Psi-s*Psi_s` gives the exact first coefficients

```text
g1 = 3*p,
g2 = 2*(C0l-q^2/(4*w^2)),
g3 = D0l-q*C1l/(2*w^2)+r*q^2/(4*w^4)-z*q^3/(4*w^5),
g4 = 0.                                                   (4)
```

Consequently the contact alternatives at either double root are

```text
p != 0                         => I=1,
p=0, g2 != 0                  => I=2,
p=0, g2=0, g3 != 0            => I=3,
p=g2=g3=0, g4=0               => I=5 or I>=6.              (5)
```

The last line means `I=5` when `g5 != 0` and `I>=6` when `g5=0`. The checker
derives (4) over the characteristic-zero rational function field. The only
local Hensel divisions are by powers of `w`; (3) records why they are legal.
Neither `lambda`, `p`, `q`, `r`, nor a root-separation factor is divided out.

## 3. Exhaustive quadratic `B0` zero distribution

### 3.1 `B0` identically zero

If `B0=0`, then at both double roots `p=q=r=0`. Equation (4) becomes
`g2=2*C0l` and `g3=D0l`. In the literal packet

```text
lambda=b1+d0=d0 != 0,
```

so each contact is at most three. Hence

```text
I_a+I_(a+h) <= 3+3 < 24,                             (6)
```

contradicting the assumed budget. This stratum is excluded without a
compactified-fiber division.

### 3.2 `B0` nonzero at both double roots

Both contacts are `1` by (4), regardless of whether the quadratic happens to
vanish at `c`, `d`, or elsewhere. Since the simple roots do not carry a
critical graph at `s=0`, the budget would give only `2`, not `24`; this
stratum is excluded.

### 3.3 Exactly one double root is a `B0` zero

The other double root has contact `1`, so the budget forces

```text
I_zero = 24-1 = 23.                                  (7)
```

The zero may be simple (`B0'(rho) != 0`) or double (`B0'(rho)=0`; then the
nonzero quadratic coefficient satisfies `b2 != 0`). A compactified-fiber
argument excludes both cases.

For a critical-value coefficient `K`, set

```text
f_K(s,u)=Psi(s,u)-K*s^4.
```

Its closure has bidegree `(4,6)`: the `s^4` coefficient `E0-K` is monic of
degree four in `u`, and the `u^6` coefficient is one. There are no boundary
lines, so its arithmetic genus is

```text
p_a=(4-1)*(6-1)=15.                                  (8)
```

At the unique point over `u=infinity`, with `X=1/x` and `V=1/u`, the literal
packet gives

```text
H(X,X^2)=X^12*(-K+lambda*X+(a1+c0)*X^2+b0*X^3+a0*X^4),
H_V(X,X^2) in X^8*C[X],
H_VV(0,0)=2.                                         (9)
```

Since `lambda != 0`, the corner has local Morse form `Y^2+X^12` for `K != 0`
and `Y^2+X^13` for `K=0`; in either case its delta invariant is `6` and it
has at most two local branches. No division by `lambda` is involved.

There is no horizontal component on either one-zero stratum. At `c,d`, the
nonzero `x^4` coefficients of `P_y` are the two expressions in (2). At a
double root where `B0` is nonzero, `P(x,rho)-K` has nonzero `x^3` coefficient
`B0(rho)`. At the zero root, the horizontal pivots are

```text
simple B0 zero: [x^3] P_y(x,rho) = B0'(rho) != 0,
double B0 zero: [x]   P_y(x,rho) = D0'(rho) = -b2 != 0.  (10)
```

Submersion makes `f_K` reduced. Every remaining component is nonconstant in
`u` and meets the unique point over `u=infinity`; distinct global components
give distinct local branches there, so their number is at most two. The
normalization exact sequence therefore gives the away-from-corner capacity

```text
sum_(p != infinity) delta_p <= 15+2-1-6 = 10.       (11)
```

Choose `K` as the `s^4` coefficient of the critical value at the contact-23
branch. Along its critical graph,
`G=4*phi-s*phi'`, and (7) makes the corresponding fiber vanishing order 23.
The local Morse equation is `Y^2+s^23*unit=0`, so this branch contributes

```text
delta_zero=floor(23/2)=11 > 10,                     (12)
```

contradicting (11). Thus both simple- and double-zero versions of this
one-double-root stratum are excluded under the stated hypotheses.

### 3.4 Both double roots are `B0` zeros

The only nonzero quadratic with zeros at both distinct double roots is

```text
B0=beta*(u-a)*(u-a-h),   beta != 0.                  (13)
```

It is nonzero at `c,d` by (1), and its double-root derivatives are
`B0'(a)=-beta*h` and `B0'(a+h)=beta*h`, both units. The leakage scalar is

```text
lambda=b1+d0=-beta*(2*a+h)+d0 != 0,                 (14)
```

and is retained, not divided out. The budget is now exactly

```text
I_a+I_(a+h)=24.                                      (15)
```

The same `(4,6)` compactified-fiber argument applies. The pivots at `c,d` are
(2), and the pivots at the two double roots are the nonzero derivatives in
(13), so there are no horizontal components. Thus (11) remains valid.

If one of the two contacts is below six, (5) leaves only the following
possibilities (the other contact is `24-I_low`):

```text
I_low  I_high  delta_low on the K_high fiber  delta_high  total
   2      22                 1                    11        12
   3      21                 1                    10        11
   5      19                 2                     9        11.              (16)
```

Here `K_high` is the `s^4` critical-value coefficient at the higher-contact
branch. For low contact 2 or 3, the lower critical value starts below order
four, so the same fiber has delta at least one. For low contact 5, its order
is four if its resonant coefficient differs from `K_high`, and at least five
if it agrees; either case has delta at least two. The high branch contributes
`floor(I_high/2)`. Every row in (16) exceeds the capacity (11), so

```text
I_a >= 6,   I_(a+h) >= 6,   I_a+I_(a+h)=24,           (17)
```

and in particular the two exact `g5=0` equations are necessary. The remaining
allocations are `6+18` through `12+12` (up to exchanging the roots), with the
later contacts still unresolved.

## Scope, failure criterion, and nonclaims

The companion checker reconstructs the literal packet with all four absolute
positions, checks the exact bidegree/corner identities, checks the simple-root
and double-root pivots, derives (4), and verifies the quadratic zero-distribution
and delta-capacity filters over characteristic zero. It does not use finite
fields, generic-dimension reasoning, or a translated normal form.

The first open step is the two-double-zero stratum (13), after imposing both
`g5=0` equations and the legal conditions
`beta*h*Delta*lambda != 0`. A legal solution of that coupled later-contact
system, or a failure of the fixed 24-unit budget or the compactified-fiber
reducedness/submersion bridge, is the explicit failure criterion for this
checkpoint. No claim is made for other multiplicity partitions, for other
passports, or for unrestricted JC2.

## Verification

```text
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_budget_filter.py
```
