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
 -> R25 raw-native terminal-origin control
 -> R25_NATIVE_RESTRICTED_BEZOUT_COKERNEL             [PRIMARY OPEN]
 -> native algebraization / legal descent OR exact polynomial survivor
 -> ORIGINAL_DEGREE_ONE / COUNTEREXAMPLE
```

Read first:

- `research/r24-common-prefix/01-global-polynomial-prefix.md`;
- `research/r24-common-prefix/02-terminal-newton-and-controls.md`;
- `research/r25-terminal-algebraization/00-transverse-saturation.md`;
- `research/r25-terminal-algebraization/01-first-native-cokernel.md`;
- `docs/route-ledger.md`, `docs/literature.md`, `docs/literature-statements.yaml`, `docs/proof-graph.yaml`.

## Standing normal form

The positive route reduces a degree-minimal hypothetical nonautomorphism to

```text
H=x^u y^v, u,v>0, u!=v, 1<r<s, gcd(r,s)=1,
P=H^r+U,
Q=beta H^s+V,
H^(r-1) J(H,rV-beta*s*H^(s-r)U)+J(U,V)=kappa,
```

with `U,V` in their literal closed native rectangles. Excluding every such polynomial solution closes the positive route; constructing one with certified noninvertibility closes the negative route.

## R24/R25 established frontier

Work first in primitive normal `(1,2)`, `u` even, `v>u`, maximal-span squarefree face, simple nonzero root, `delta=2v-u`.

R24 proves that the selected `r`-th root of the normalized `P`-series is Laurent-polynomial for every row `<2 delta`. Native support pulls coefficients through `j=delta+1` back to an actual polynomial approximate root in `C[x,y]`. Its remainder loses the northeast corner and ordinary degree, but this is not yet legal Keller descent.

The first possible native failure is

```text
j=delta+2,   t^2 z = 1/y.
```

After `z=h(t)+t^delta W`,

```text
P=sum A_n(W)t^n, Q=sum B_n(W)t^n,
deg A=r, deg B=s, C(A,B)=C(W),
J_(t,W)(P,Q)=kappa*t^(delta-2)/z.
```

The transverse recurrence is

```text
n(a_n B' - A' b_n) + F_n = c_(n-1).
```

R25 proves that ordinary degree-restricted Bezout maps are onto when `gcd(A',B')=1`; an explicit nodal terminal curve has an all-order formal thickening with the exact transformed determinant. Therefore unrestricted terminal rows, bare Bezout, pure W-degree counts, and formal all-order solvability are parked. Native algebraization is the missing information.

## New control — do not quotient the terminal W-origin first

The first exact native calculation has exposed a necessary correction to the R25 tactic.

In the smallest sector

```text
(u,v;r,s)=(2,3;2,3), delta=4,
```

normalize the nonzero face root to `1` by a determinant-one diagonal source scaling and keep the **raw** R24 terminal coordinate

```text
h(t)=1+A*t^2+B*t^3,
z=h(t)+t^4 W.
```

At native order `n=6`, for `A=B=0`, literal rectangle elimination gives

```text
V_6^P=span(W,W^2),
V_6^Q=span(1,W,W^2,W^3).
```

These spaces have explicit original-polynomial witnesses and are not formal degree guesses.

If one then formally centers the nodal terminal quadratic,

```text
A0=W^2,
B0=beta*W^3+bW,
```

the restricted map has only `span(W,W^2,W^3,W^4)` as image and appears to have a one-dimensional constant cokernel. The centered R24 jet also gives a nonzero constant inhomogeneous class.

**That is not a native obstruction.** The affine centering of `W` changes the relation between the terminal derivatives and the raw native spaces.

Retain the raw native `W`-origin and displace the terminal nodal critical point by `c`:

```text
A0=(W-c)^2,
B0=beta*(W-c)^3+b*(W-c).
```

With the same raw native spaces, the restricted map has rank 5 for every `c!=0`; an exact maximal minor is

```text
16*b*c^2.
```

Thus the centered codimension-one calculation is coordinate-dependent and cannot be promoted unless `c=0` is first forced by original native algebra, or the native spaces are transported through the recentering.

Prefix dependence gives the same warning. For `B=0,A!=0`,

```text
V_6^P=span(W-2A^2,(W-2A^2)(W+A^2)),
```

and the restricted map is surjective; a maximal minor is `-32*A^2*b`. For `B!=0`, the native spaces again make the first boundary surjective.

**Durable conclusion:** the first native boundary has not yet excluded a genuine RNS stratum. It has instead falsified the shortcut “center the terminal nodal pair, then compute the native cokernel.”

The exact checker now reports `28/28` PASS, including the terminal-origin translation control and direct native witnesses.

## Primary producer — raw native restricted cokernel

Do not advance to a later row yet. First derive the raw terminal pair and admissible spaces simultaneously, retaining:

- the order-`delta` terminal-origin/mean parameter;
- lower `t`-dependent affine tangent terms used in the R24 quadratic normalization;
- the exact transformation of `V_n^P,V_n^Q` under any recentering;
- every lower-prefix substitution term;
- the full inhomogeneous `F_n`;
- the scalar-Faber/Laurent-cancellation constraints;
- all zero-coefficient strata.

The acceptance test is coordinate-invariant: a cokernel functional must be defined on the raw native coefficient spaces and remain nonzero after every terminal affine change induced by the same original polynomial data.

Compute rank/cokernel before inserting the Keller right-hand side. If the corrected first-boundary map is generically onto, stop the row staircase and move to the collision/conductor producer.

## Collision-conductor fallback

If raw native algebraization remains saturated, use the global data that survived R25: the terminal normalization is immersed and a surviving nonproper component must retain an off-diagonal collision. Feed that collision into the existing divided-difference/conductor machinery together with the native deformation.

Success must exclude the collision under the full polynomial equations, lower the target field degree, prove legal target-ring/descent membership, or produce an exact polynomial Keller survivor with a noninvertibility certificate. Do not revive generic self-intersection, conductor-only, edge/row-only, high-channel, residue-rank, or broad fixed-support routes already killed in `docs/route-ledger.md`.

## Literature lead

Primary-source verification is still needed for the theorem attributed to S. S. Wang:

```text
C(P,Q) intersect C[x,y] = C[P,Q]
```

for a characteristic-zero polynomial Keller pair. Until its exact statement and hypotheses are verified and recorded in `docs/literature-statements.yaml`, it is not a dependency.

## Counterexample symmetry

Whenever a corrected native cokernel vanishes, retain the exact solution and test whether the recursion algebraizes inside the RNS rectangles. A negative result counts only after exact `P,Q in C[x,y]`, exact `J(P,Q)=kappa!=0`, and an independent collision or generic-degree certificate.

## Evidence

- R24 global-prefix checker: `660/660` PASS.
- R24 terminal-Newton checker: `78/78` PASS.
- R25 terminal-saturation checker: `97/97` PASS.
- R25 raw first-native/control checker: `28/28` PASS.

These computations verify named algebra and controls only. R24/R25 universal statements remain **AUTHOR-PROOF** until separately reviewed. No repository-wide formal proof is claimed.

## Exact next action

In `(2,3;2,3), delta=4`, compute the first native restricted Bezout map **in the raw terminal coordinate**, with the order-4 terminal mean/critical-point offset and lower affine tangent coefficients retained as variables. Determine whether the exact original equations force the exceptional centered locus or instead make the map generically surjective. If generically surjective, pivot immediately to the terminal collision/conductor producer.

Terminal verdict: **OPEN**.
