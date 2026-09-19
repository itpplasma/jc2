# Fresh Luna review — q=3 opposite-face full Keller coupling

19 September 2026. **PASS WITH SCOPE.** The opposite-chart Laurent
calculation in note 79 is correct for the literal support rectangles, the
nonzero northeast coefficients, and the full identity
`J(P,Q)=P_x Q_y-P_y Q_x=1`. It gives a genuine conditional odd-scale
obstruction and an exact even-scale face coupling. It does not establish the
source-to-chart bridge, nonvanishing of the Q corner, or parity of the mate
scale. No `PLAN.md` or proof-graph edit was made.

## Frozen inputs and replay

The reviewed base is

```text
6ce473947ca4b7a1f9073e5e299e63562fa0725d
```

The reviewed working-tree inputs were uncommitted at this base; their SHA256
digests are:

```text
665f22c1042f72024984b198541b14880b20f942e4012473ce61ea7118c1623a  79-q3-opposite-face-full-keller-coupling.md
af5c1dfcf3bbf39655747061b2c1e4b7f21d7af56fa3df7b70eb7b1df6f0e39f  check_q3_opposite_face_full_keller_coupling.py
```

The companion checker was run with

```text
python3 research/r30-general-polar-rules/check_q3_opposite_face_full_keller_coupling.py
```

and exited 0:

```text
PASS q=3 opposite-face full Keller leading coupling
odd m=1,3,5: [3,3] and [3,2,1] impossible at nonzero Q corner
even m=2,4: H0=beta*A0^(m/2) survives the leading row
lower Keller rows, degree drops, and source bridge: OPEN
```

I also replayed the leading coefficient with arbitrary exact polynomial
coefficients in every allowed lower x-band of both rectangles, for
`m=1,2,3,5`; all four runs returned the displayed coefficient and no lower
band contribution (`OK`, with exponents `-7,-9,-11,-15`).

## Independent Laurent calculation

Write the complete x-band expansions in the opposite chart as

```text
P = tau^(-4) A0(u) + tau^(-3) P1(u) + tau^(-2) P2(u) + ...,
Q = tau^(-2m) H0(u) + tau^(-(2m-1)) Q1(u) + ... .
```

For a P-band at relative index `r` and a Q-band at relative index `s`, either
term in `P_tau*Q_u-P_u*Q_tau` has exponent `-2*m-5+r+s`. Thus only
`r=s=0` reaches the first exponent. Direct differentiation gives

```text
P_tau Q_u - P_u Q_tau
 = 2*tau^(-2*m-5)*(m*A0'*H0 - 2*A0*H0')
   + O(tau^(-2*m-4)).
```

The sign is also consistent with the chart chain rule. For
`x=tau^(-1), y=u`,

```text
det(partial(x,y)/partial(tau,u)) = -tau^(-2),
```

so the original orientation `P_x Q_y-P_y Q_x=1` gives
`J_(tau,u)(P,Q)=-tau^(-2)`. Since `m>=1`, the source exponent
`-2*m-5` is strictly below `-2`; equality therefore forces

```text
m*A0'(u)*H0(u) - 2*A0(u)*H0'(u) = 0.
```

This is a full source-level coefficient identity under the displayed support
and corner hypotheses, not a generic-rank statement. The lower x-bands cannot
contaminate it.

## Integration and collisions

In `C(u)`, the preceding identity gives

```text
(A0^m/H0^2)' = 0,
 A0^m = kappa*H0^2,       kappa != 0.
```

The nonzero northeast coefficients make `A0` monic of degree six and `H0` of
degree `3*m`, with leading coefficient `beta`; in fact the leading terms give
`kappa=beta^(-2)`. If `rho` has multiplicities
`e=ord_rho(A0)` and `f=ord_rho(H0)`, the first local coefficient is

```text
(m*e-2*f)*Abar(rho)*Hbar(rho)*(u-rho)^(e+f-1),
```

where `A0=(u-rho)^e Abar` and `H0=(u-rho)^f Hbar`. Hence `m*e=2*f`.
If one polynomial vanishes at `rho` and the other does not, the same leading
term is nonzero, so their root supports coincide. This valuation argument is
valid at collisions and does not divide by a discriminant or a derivative.

For odd `m`, every `e` is even. Therefore distinct-root profiles `[3,3]`
and `[3,2,1]` are excluded on the stated nonzero-corner stratum. A collision
can change the profile: `[6]`, `[4,2]`, and `[2,2,2]` are allowed by this row,
exactly as note 79 records; this is not an exclusion of those profiles.
For even `m=2k`, the multiplicity equation and the leading coefficient force

```text
H0 = beta*A0^k.
```

This is a positive-dimensional compatible leading-face locus, not a full
Keller-pair construction.

## Scope at beta=0 and degree drops

The `beta!=0` hypothesis is load-bearing for the stated degree comparison and
for the factorization `H0=beta*A0^(m/2)` in the even case. If `beta=0` but the
coefficient of `x^(2*m)` remains a nonzero lower-degree polynomial `H0`, the
same first-row computation still applies, and its integrated identity would
immediately conflict with `deg(A0^m)=6*m` versus `2*deg(H0)<6*m`; note 79
does not claim this optional subcase. If `H0` vanishes identically, the true
Q x-degree is below `2*m`, so the first tau exponent and the coefficient ODE
must be recomputed using that actual band. The note correctly leaves this
degree-drop branch open rather than silently promoting the nonzero-corner
argument.

The fixed P corner is equally load-bearing for the monic degree-six
statement. No assertion here transfers to a source cell where that corner
vanishes.

## First bad bridge and verdict

No algebraic bridge inside the conditional leading-face argument failed. The
first unsupported application is the passage from an arbitrary q=3 RNS
passport/source to all of the displayed hypotheses: in particular, the
passport has not been shown here to force the Q northeast coefficient
`beta!=0`, the x-leading Q band of degree `2*m`, or odd parity of the mate
scale. The source-to-opposite-chart applicability and all lower Keller rows,
including affine submersion and the even-scale continuation, remain open.

Accordingly this is **PASS WITH SCOPE**: note 79 proves the exact conditional
odd-scale `[3,3]`/`[3,2,1]` obstruction and the even-scale relation, with
collisions and lower x-bands handled correctly, but it is not a closure of
`R27_Q3_SUBMERSION_COUPLED`.
