# JC2 — R25 native algebraization frontier

17 September 2026. **OPEN.** Work directly on `main` for this frontier. No polynomial inverse or genuine polynomial Keller counterexample has been obtained.

## Terminal contract

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, either construct `A,B in C[U,V]` with
`A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`, or exhibit exact characteristic-zero polynomial `P,Q` with constant nonzero Jacobian and a rigorous noninvertibility certificate. Formal, Laurent, rational, local, or finite-degree substitutes are not terminal success.

## Canonical chain

```text
reviewed minimal-counterexample reduction to literal RNS
 -> R23 pre-parameter nonsplitting
 -> R24 polynomial common-prefix globalization
 -> R24 full terminal Newton equation
 -> R25 all-order formal saturation control
 -> R25 first native boundary stratification
 -> R25_NEXT_NATIVE_ROW / collision-conductor       [PRIMARY OPEN]
 -> native algebraization / legal descent OR exact polynomial survivor
 -> ORIGINAL_DEGREE_ONE / COUNTEREXAMPLE
```

Read first:

- `research/r24-common-prefix/01-global-polynomial-prefix.md`;
- `research/r24-common-prefix/02-terminal-newton-and-controls.md`;
- `research/r25-terminal-algebraization/00-transverse-saturation.md`;
- `research/r25-terminal-algebraization/01-first-native-cokernel.md`;
- `docs/route-ledger.md`, `docs/literature.md`, `docs/literature-statements.yaml`, `docs/proof-graph.yaml`.

The complete pre-R25 dashboard is archived by immutable-blob pointer in `docs/history/PLAN-before-r25-native-algebraization-20260917.md`.

## Standing normal form

The positive route reduces a degree-minimal hypothetical nonautomorphism to

```text
H=x^u y^v, u,v>0, u!=v, 1<r<s, gcd(r,s)=1,
P=H^r+U,
Q=beta H^s+V,
H^(r-1) J(H,rV-beta*s*H^(s-r)U)+J(U,V)=kappa,
```

with `U,V` in their literal closed native rectangles. Excluding every such polynomial solution closes the positive route; constructing one with certified noninvertibility closes the negative route. Published degree/arithmetic restrictions remain filters, not a proof.

## R24/R25 established frontier

Work first in the strongest sector: primitive normal `(1,2)`, `u` even, `v>u`, maximal-span squarefree face, simple nonzero root, `delta=2v-u`.

R24 proves that the selected `r`-th root of the normalized `P`-series is Laurent-polynomial for every row `<2 delta`. Native support pulls coefficients through `j=delta+1` back to an actual polynomial approximate root in `C[x,y]`. Its remainder loses the northeast corner and ordinary degree, but this is not yet legal Keller descent: the approximate root need not be a coordinate or lie in `C[P,Q]`.

At the first possible native failure,

```text
j=delta+2,   t^2 z = 1/y.
```

After `z=h(t)+t^delta W`,

```text
P=sum A_n(W)t^n, Q=sum B_n(W)t^n,
deg A=r, deg B=s, C(A,B)=C(W),
J_(t,W)(P,Q)=kappa*t^(delta-2)/z.
```

For formal transverse coefficients the exact recurrence is

```text
n(a_n B' - A' b_n) + F_n = c_(n-1).
```

R25 proves that ordinary degree-restricted Bezout maps are onto when `gcd(A',B')=1`; an explicit nodal terminal curve even has an all-order formal thickening with the exact transformed determinant. Therefore unrestricted terminal rows, bare Bezout, pure W-degree counts, and formal all-order solvability are parked. Native algebraization is the missing information.

## First native boundary — exact delta=4 stratification

The first restricted-support calculation is complete in

```text
(u,v;r,s)=(2,3;2,3), delta=4.
```

A legal determinant-one diagonal source scaling normalizes the chosen face root to `1`. R24 has `d1=0`, so the complete pre-splitting prefix is

```text
h(t)=1+A*t^2+B*t^3.
```

At terminal order `n=6`, let `V_6^P,V_6^Q` be the fresh coefficients coming from the literal P/Q rectangles and vanishing at every lower t-order.

For the constant prefix `A=B=0`,

```text
V_6^P=span(W,W^2),
V_6^Q=span(1,W,W^2,W^3).
```

With nodal limit `A0=W^2`, `B0=beta*W^3+bW`, `beta*b!=0`, the restricted map

```text
T_6(u,v)=u(3*beta*W^2+b)-2*W*v
```

has image `span(W,W^2,W^3,W^4)` in `C[W]_(<=4)`. The cokernel is the constant coefficient.

The complete R24 nodal jet has

```text
P=W^2+a_* t^3+O(t^4),
Q=beta W^3+bW+(3/2)beta a_* W t^3+O(t^4),
a_*!=0.
```

Thus `F_6=(9/2) beta a_*^2`. Since `kappa*t^2/(1+t^4 W)` has no `t^5` term, `c_5=0`. The required class is a nonzero constant, outside `im(T_6)`.

**Result: the constant-prefix delta=4 quadratic-cubic nodal survivor is excluded.**

The obstruction is not universal. If `B=0,A!=0`,

```text
V_6^P=span(W-2A^2,(W-2A^2)(W+A^2)),
```

and `V_6^Q` adds `1,(W-A^2)^3`; a maximal Bezout minor is `-32*A^2*b`, so `T_6` is onto. If `B!=0`, exact elimination gives a constant direction in `V_6^P` and `V_6^Q=C[W]_(<=3)`, again making `T_6` onto.

Therefore

```text
codim im(T_6)=1 iff A=B=0,
codim im(T_6)=0 iff (A,B)!=(0,0).
```

The checker reports `40/40` exact PASS and includes independent direct-substitution native witnesses. This is a scoped sector theorem/control, not unrestricted JC2.

## Primary producer — next native row

Do not recompute row six. Condition on `(A,B)!=(0,0)`, solve its native equation, then advance exactly one boundary row while retaining:

- literal two-dimensional RNS rectangles, not W-degree caps;
- every lower-prefix substitution term;
- the full inhomogeneous `F_n`;
- the scalar-Faber/Laurent-cancellation constraints from R24;
- all zero-coefficient strata separately.

Split `A!=0,B=0` and `B!=0` before rank computation. Pre-register the native rank/cokernel before inserting the Keller right-hand side. If the class is nonzero, exclude that stratum. If the map is onto, retain the constructive solution and advance one row.

This is an instance-varying support/rank mechanism and passes the repository uniformity filter.

## Stop rule / collision-conductor fallback

If the next native rows remain saturated on all surviving prefix strata, stop the row staircase. Use the global data that survived R25: the terminal normalization is immersed and a surviving nonproper component must retain an off-diagonal collision. Feed that collision into the existing divided-difference/conductor machinery together with the native deformation.

Success must exclude the collision under the full polynomial equations, lower the target field degree, prove legal target-ring/descent membership, or produce an exact polynomial Keller survivor with a noninvertibility certificate. Do not revive generic self-intersection, conductor-only, edge/row-only, high-channel, residue-rank, or broad fixed-support routes already killed in `docs/route-ledger.md`.

## Literature lead

Primary-source verification is still needed for the theorem attributed to S. S. Wang:

```text
C(P,Q) intersect C[x,y] = C[P,Q]
```

for a characteristic-zero polynomial Keller pair. Until its exact statement and hypotheses are verified and recorded in `docs/literature-statements.yaml`, it is not a dependency. If valid here, target-ring membership could be reduced to proving the R24 approximate root lies in `C(P,Q)`.

## Counterexample symmetry

Whenever a native restricted cokernel vanishes, retain the exact solution and test whether the recursion terminates/algebraizes inside the RNS rectangles. A negative result counts only after exact `P,Q in C[x,y]`, exact `J(P,Q)=kappa!=0`, and an independent collision or generic-degree certificate.

## Evidence

- R24 global-prefix checker: `660/660` PASS.
- R24 terminal-Newton checker: `78/78` PASS.
- R25 terminal-saturation checker: `97/97` PASS.
- R25 first-native-cokernel checker: `40/40` PASS.

These computations verify named algebra and controls only. R24/R25 universal statements remain **AUTHOR-PROOF** until separately reviewed. No repository-wide formal proof is claimed.

## Exact next action

In `(2,3;2,3), delta=4`, impose `(A,B)!=(0,0)`, solve the now-surjective native `n=6` equation, and compute the **next** exact native restricted Bezout cokernel with all scalar-Faber cancellation equations present. If both nonconstant-prefix strata remain saturated, pivot immediately to the terminal collision/conductor producer.

Terminal verdict: **OPEN**.
