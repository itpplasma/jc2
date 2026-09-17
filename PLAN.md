# JC2 — R25 native algebraization frontier

17 September 2026. **OPEN.** Work directly on `main` for this frontier. No polynomial inverse or genuine polynomial Keller counterexample has been obtained.

## Terminal contract

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, either construct `A,B in C[U,V]` with all four identities

```text
A(P,Q)=x,  B(P,Q)=y,  P(A,B)=U,  Q(A,B)=V,
```

or exhibit exact characteristic-zero polynomial `P,Q` with constant nonzero Jacobian and a rigorous noninvertibility certificate. Formal, Laurent, rational, local, or finite-degree substitutes are not terminal success.

## Canonical chain

```text
reviewed minimal-counterexample reduction to literal RNS
        -> R23 pre-parameter nonsplitting
        -> R24 polynomial common-prefix globalization
        -> R24 full terminal Newton equation
        -> R25 all-order formal saturation control
        -> R25_NATIVE_RESTRICTED_BEZOUT_COKERNEL     [PRIMARY OPEN]
        -> native algebraization / legal descent OR exact polynomial survivor
        -> ORIGINAL_DEGREE_ONE / COUNTEREXAMPLE
```

Read first:

- `research/r24-common-prefix/01-global-polynomial-prefix.md`;
- `research/r24-common-prefix/02-terminal-newton-and-controls.md`;
- `research/r25-terminal-algebraization/00-transverse-saturation.md`;
- `docs/route-ledger.md`, `docs/literature.md`, `docs/literature-statements.yaml`, `docs/proof-graph.yaml`.

The complete pre-R25 dashboard is archived by immutable-blob pointer in `docs/history/PLAN-before-r25-native-algebraization-20260917.md`.

## Standing normal form

The positive route still reduces a degree-minimal hypothetical nonautomorphism to

```text
H=x^u y^v,  u,v>0, u!=v, 1<r<s, gcd(r,s)=1,
P=H^r+U,
Q=beta H^s+V,
H^(r-1) J(H,rV-beta*s*H^(s-r)U)+J(U,V)=kappa,
```

with `U,V` in their literal closed native rectangles. Excluding every such polynomial solution closes the positive route; constructing one with certified noninvertibility closes the negative route.

Classical numerical constraints remain filters, not a proof: in a counterexample `u+v=gcd(deg P,deg Q)>=16`, with the additional published arithmetic restrictions recorded in `docs/literature-statements.yaml`. Low-parameter CAS remains a regression oracle only.

## What R24 actually achieved

Work first in the strongest sector: primitive normal `(1,2)`, `u` even, `v>u`, maximal-span squarefree face, simple nonzero root, and `delta=2v-u`.

The selected `r`-th root of the normalized `P`-series is Laurent-polynomial through every row `<2 delta`. Native support then pulls the coefficients through `j=delta+1` back to an **actual polynomial approximate root in C[x,y]**. The residual `P-H_+^r` loses the northeast corner and ordinary degree.

This is genuine original-ring progress, but not yet legal Keller descent: the approximate root need not be a coordinate or lie in `C[P,Q]`.

The first native support failure is sharp. At root row

```text
j=delta+2
```

the first newly allowed term pulls back as

```text
t^2 z = 1/y.
```

This is the first place where formal/Laurent root construction can leave the original polynomial ring.

R24 also derived the complete terminal equation after

```text
z=h(t)+t^delta W:
P=sum A_n(W)t^n,  Q=sum B_n(W)t^n,
deg A=r, deg B=s, C(A,B)=C(W),
J_(t,W)(P,Q)=kappa*t^(delta-2)/z.
```

The lower cross terms at the first nonzero row are essential. In `(r,s)=(2,3)` the strongest sector reduces to a nodal limiting target rather than a cusp. A fixed native nodal control is killed by the complete scalar-Faber/Laurent-cancellation equations, but that computation is not yet uniform in the lower coefficients of `P`.

## R25 route-changing control

For a general formal transverse deformation

```text
P=A+sum_(n>=1) a_n(W) eps^n,
Q=B+sum_(n>=1) b_n(W) eps^n,
```

the exact determinant recurrence is

```text
n(a_n B' - A' b_n) + F_n = c_(n-1).
```

R25 proves that once `gcd(A',B')=1`, even the degree-restricted Bezout maps

```text
T_k : C[W]_(<=r-2+k) x C[W]_(<=s-2+k)
      -> C[W]_(<=r+s-3+k),
T_k(u,v)=u B'-A'v
```

are surjective for every `k>=0`.

More strongly, the nodal terminal curve

```text
A=W^2-1,
B=W^3-W
```

has `C(A,B)=C(W)`, is immersed, and has the off-diagonal collision `W=1,-1`; nevertheless it admits an **all-order formal thickening satisfying the exact transformed Keller determinant** `kappa*t^(delta-2)/z` with uniformly tiny `W`-degrees.

Therefore the following are now parked as standalone producers:

- more unrestricted terminal rows;
- a bare Bezout or `gcd(A',B')=1` argument;
- pure `W`-degree counts;
- formal all-order solvability at the terminal scale.

They cannot distinguish a genuine polynomial Keller survivor from the formal nodal control. The missing information is precisely **native algebraization**.

## Primary producer — R25_NATIVE_RESTRICTED_BEZOUT_COKERNEL

Do not enlarge the formal category. At each terminal order `n`, derive the exact finite-dimensional coefficient spaces

```text
V_n^P, V_n^Q subset C[W]
```

that actually come from the original two-dimensional RNS rectangles after the already-proved common-prefix recentering. They are not to be replaced by mere degree intervals.

Then study the restricted map

```text
T_n : V_n^P x V_n^Q -> C[W],
T_n(u,v)=u B'-A'v,
```

and the exact endpoint class

```text
[c_(n-1)-F_n] in C[W] / im(T_n).
```

### Immediate tactics

1. **Start at the first native defect exposed by R24:** the row corresponding to root coefficient `j=delta+2`, where `1/y` first becomes support-allowed in the formal root.
2. Derive `V_n^P,V_n^Q` directly from the literal `(x,y)` exponent rectangles, including all lower-prefix substitutions and lower transverse terms.
3. Compute the rank/cokernel of `T_n` before inserting the Keller right-hand side. Preregister the expected codimension; no post-hoc row selection.
4. Insert the full inhomogeneous scalar-Faber/Laurent-cancellation constraints from R24, not their associated-graded shadows.
5. A nonzero cokernel functional on the Keller endpoint is a genuine sector exclusion. If the class vanishes, solve it and advance exactly one native boundary row.
6. Keep constructive symmetry: persistent solvability should be turned into an **algebraization algorithm** for an exact polynomial candidate, not another conditional reduction.

This mechanism passes the repository uniformity filter: the admissible spaces and the cokernel class depend on the actual prefix/support coefficients, not just the weights.

## Secondary producer — terminal collision / conductor

If the restricted native cokernel remains zero through the first algebraization boundary, stop row work. Use the global information that survived R25 instead.

An immersed degree-`r` terminal normalization cannot be closed merely by immersion; a nonproper component compatible with the existing Chau/Abhyankar-Moh interface must retain global nontriviality, concretely an off-diagonal collision in the nodal model. Feed that collision into the already-developed divided-difference/conductor machinery together with the native deformation.

Success must be one of:

- exclude the off-diagonal collision under the full original polynomial equations;
- lower the target field degree;
- prove the polynomial approximate root belongs to the legal descent/target ring;
- or obtain an exact polynomial Keller survivor whose collision certifies noninvertibility.

Do not revive generic self-intersection, boundary-tree, or conductor-only arguments that the ledger already falsifies.

## High-leverage literature check

Before attempting to prove target-ring membership directly, verify from the primary source the classical intersection theorem attributed to S. S. Wang: for a characteristic-zero polynomial Keller pair, `C(P,Q) intersect C[x,y]=C[P,Q]`. If the exact statement and hypotheses apply, the algebraization target can be weakened to proving the R24 polynomial approximate root lies in the **target fraction field** `C(P,Q)`; Wang would then upgrade it automatically to `C[P,Q]`. Until primary-source verification is recorded in `docs/literature-statements.yaml`, this is a literature lead, not a dependency.

## Counterexample symmetry

The formal nodal thickening is not a plane counterexample because its square-root/formal integration need not algebraize to the native polynomial lattice. But it supplies a constructive blueprint. Every time the restricted cokernel vanishes, retain the solution and test whether the recursion terminates/algebraizes inside the RNS rectangles. A negative result counts only after exact `P,Q in C[x,y]`, exact `J(P,Q)=kappa!=0`, and an independent collision or generic-degree certificate.

## Parked without a new producer

Raw high D-adic/Faber-channel vanishing; support-independent finite dual certificates; broad fixed-support CAS escalation; raw low-row continuation; pure terminal Bezout/immersion; unrestricted approximate-root Tschirnhausen changes mislabeled as legal source moves; target-eliminant polynomiality alone; generic H9/H10; conductor-only closure; generic boundary-tree/minimality arguments; and any route already retired in `docs/route-ledger.md`.

## Evidence

- R23 common-prefix/control audit: scoped exact checks retained in its packet.
- R24 global-prefix checker: `660/660` exact assertions PASS after the terminal reconciliation.
- R24 terminal-Newton checker: `78/78` exact assertions PASS.
- R25 terminal-saturation checker: `97/97` exact assertions PASS.

These computations verify named algebra and controls only. R24/R25 universal statements remain **AUTHOR-PROOF** until separately reviewed. No repository-wide formal proof is claimed.

## Exact next action

Compute the first **native restricted Bezout cokernel** at the `j=delta+2` algebraization boundary, first for the `(r,s)=(2,3)` nodal normal form with arbitrary allowed lower coefficients, using the complete scalar-Faber cancellation equations. Generalize only after that sector either closes or yields a reusable constructive algebraization step.

Terminal verdict: **OPEN**.
