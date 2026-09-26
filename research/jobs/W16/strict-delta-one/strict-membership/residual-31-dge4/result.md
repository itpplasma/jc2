# W16 residual attack: [3,1] profile, even d >= 4

25 September 2026. Exact low-row reduction for the still-live strict
`delta=1` branch. This is a narrowed subsystem, not an all-d obstruction or a
full pair.

## Frozen scope

Use the reviewed selected carrier
`I=C[t,st,s^2*t,c]`, `c=s^3*t+s`, and the complete same-array system in
`../result.md`. Assume its source-profile adapter with

```text
S(s)=sigma*(s-a)^3*(s-b),  a != b,
rho(s)=gamma*S(s)^(d/2),  d even, d >= 4,
gcd(h,k)=1, h,k >= 2.
```

All powers are polynomial because `d` is even. The carrier and source-profile
assumptions are conditional; this calculation does not establish their
admission for an actual Keller pair. Scale the two outputs to set their top
coefficients to one, and write the resulting nonzero Jacobian as `kappa`.
This is an invertible scalar change and preserves `kappa != 0`.

Put `L=hk-h-k`, `p=dh`, `q=dk`, `w=dL+2`, and `D=d(h+k)-2`. Since
`h+k >= 5` and `d >= 4`, `D >= 18`. Thus the order-two coefficient of the
power identity is strictly below its first allowed order, and must vanish.

## First [3,1]-specific next-row system

Write normalized arrays as in the parent exact system. Define

```text
a_i=A_i/A_0,  b_i=B_i/B_0,  g_i=G_i/G_0,
A_0=rho^h, B_0=rho^k, G_0=delta*rho^L*S, delta != 0.
```

The forced ODE specializes to an explicit double pole. With `x=s-a` and
`Delta=b-a`, direct substitution gives

```text
Z := g_1-(w/p)*a_1 = -eta/(sigma*Delta*x^2),
2*S*Z' + S'*Z = eta != 0.                         (ODE-31)
```

This rational solution is unique in `C(s)`: the homogeneous solutions of
`2S Z'+S'Z=0` are constant multiples of `S^(-1/2)`, which is not rational
when the multiplicity pattern is (3,1). Equivalently, the general ODE
classification in the frozen input forces the displayed particular solution.

Two exact equations are now the first unresolved coupled subsystem. From
`[z^2](B^h-A^k)=0` one gets

```text
h*b_2 + binom(h,2)*b_1^2
  = k*a_2 + binom(k,2)*a_1^2.                      (R2-31)
```

The full Jacobian coefficient `J_2` is

```text
(w-2)*A_0'*G_2 - p*A_0*G_2'
+ (w-1)*A_1'*G_1 - (p-1)*A_1*G_1'
+ w*A_2'*G_0 - (p-2)*A_2*G_0'
  = h*kappa*(h-1)*B_0^(h-2)*B_1.                  (J2-31)
```

Here `A_1/G_0` etc. are not ratios: all symbols in this displayed equation
are the polynomial array entries. In normalized ratios, the already-forced
relation is `G_1/G_0=(w/p)(A_1/A_0)-eta/(sigma*Delta*(s-a)^2)`.
The same `A_i,B_i,G_i` must also obey all remaining power rows, every `J_m`,
and every literal `H^P_j,H^Q_j` membership row. Equations (R2-31) and
(J2-31) are necessary, not sufficient.

This is the first new exact test after the ODE row that simultaneously
exposes the [3,1] double pole and uses the high-degree fact `D>=18`. It is a
linear differential equation in the new `G_2,A_2` terms once first-row data
are fixed, coupled to the independent power relation (R2-31) and the
membership constraints. I do not obtain an incompatibility: the remaining
coefficient functions are not determined by ODE-31 alone, and no endpoint
or membership consequence eliminating them is proved here.

## Why existing controls do not settle it

The ODE survivor `S=s^3(s-1)`, `Z=eta/s^2` verifies ODE-31 for the special
normalization `a=0,b=1`; it supplies no `A_2,B_2,G_2` satisfying (R2-31),
(J2-31), or the remaining rows. The exact profile control previously
recorded at `d=2,h=2,k=3` is outside the live range `d>=4`; its zero Jacobian
also violates `kappa!=0`. The general strict-membership result defines all
rows but does not solve this specialized subsystem. Finite jets or truncated
arrays cannot give an extension to polynomial `P,Q`, and zero-J solutions
cannot furnish the required nonzero right side in (J2-31).

## Conclusion and scope boundary

No all-d contradiction or exact nonzero-`kappa` control is established. The
first [3,1]-specific bridge still open is elimination (or construction) from
(ODE-31), (R2-31), (J2-31), and all `H` rows for the same arrays. This remains
conditional on the `q_chart=1` carrier and reviewed source-profile
hypotheses; it says nothing about other charts, `q_chart>1`, arbitrary chart
fields, source admission, or unrestricted JC2. No proof-state files were
edited, and this result makes no promotion claim.
