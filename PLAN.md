# JC2 — R25 off-diagonal étale collision frontier

17 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse or genuine polynomial Keller counterexample has been obtained.

## Terminal contract

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, either construct `A,B in C[U,V]` with

```text
A(P,Q)=x,  B(P,Q)=y,  P(A,B)=U,  Q(A,B)=V,
```

or exhibit exact characteristic-zero polynomial `P,Q` with constant nonzero Jacobian and a rigorous noninvertibility certificate. Formal, Laurent, rational, local, finite-degree, or jet substitutes are not terminal success.

## Canonical chain

```text
reviewed minimal-counterexample reduction to literal RNS
 -> R23 pre-parameter nonsplitting
 -> R24 polynomial common-prefix globalization
 -> R24 polynomial approximate root H_+ in C[x,y]
 -> R25 terminal saturation / raw-native controls
 -> raw first native boundary generically saturated             [CLOSED AS PRIMARY PRODUCER]
 -> Keller flatness + Wang intersection                         [LITERATURE-PROVED]
 -> A=C[P,Q] -> B=C[x,y] is etale                              [PROVED]
 -> doubled source splits diagonal/off-diagonal via e=D/kappa  [PROVED]
 -> decide Delta_H+ in C_off                                   [PRIMARY OPEN]
 -> if ZERO: H_+ in C[P,Q], then prove strict legal degree descent
 -> if NONZERO: exact etale collision observable at nonproper ends
 -> conductor/companion consumer                               [SECONDARY OPEN]
 -> ORIGINAL_DEGREE_ONE / COUNTEREXAMPLE
```

Read first:

- `research/r24-common-prefix/01-global-polynomial-prefix.md`;
- `research/r24-common-prefix/02-terminal-newton-and-controls.md`;
- `research/r25-terminal-algebraization/00-transverse-saturation.md`;
- `research/r25-terminal-algebraization/01-first-native-cokernel.md`;
- `research/r25-terminal-algebraization/02-raw-shift-saturation-and-pivot.md`;
- `research/r25-terminal-algebraization/03-wang-field-intersection.md`;
- `research/r25-terminal-algebraization/04-field-descent-certificate.md`;
- `research/r25-terminal-algebraization/05-flatness-equalizer-collapse.md`;
- `research/r25-terminal-algebraization/06-etale-diagonal-idempotent.md`;
- `docs/proof-graph-r25.yaml`;
- `docs/conductor-companion-intersection.md`, `docs/route-ledger.md`.

## Standing normal form

The positive route reduces a degree-minimal hypothetical nonautomorphism to

```text
H=x^u y^v, u,v>0, u!=v, 1<r<s, gcd(r,s)=1,
P=H^r+U,
Q=beta H^s+V,
H^(r-1) J(H,rV-beta*s*H^(s-r)U)+J(U,V)=kappa,
```

with `U,V` in their literal closed native rectangles. Excluding every such polynomial solution closes the positive route; constructing one with certified noninvertibility closes the negative route.

Work first in primitive normal `(1,2)`, `u` even, `v>u`, maximal-span squarefree face, simple nonzero root, `delta=2v-u`.

## R24 algebraization gain

R24 globalizes the selected `r`-th root of the normalized `P`-series far enough to obtain an actual polynomial approximate root

```text
H_+ in C[x,y].
```

Its remainder `P-H_+^r` loses the northeast corner and ordinary degree. This is genuine original-ring information, but not yet legal Keller descent because target-algebra membership of `H_+` is open.

## R25 first-boundary result: stop the row staircase

In the smallest sector `(u,v;r,s)=(2,3;2,3)`, `delta=4`, the raw row-6 spaces are

```text
V6^P=span(W,W^2),
V6^Q=span(1,W,W^2,W^3).
```

The formally centered terminal pair has an apparent constant cokernel, but retaining the raw displacement

```text
A0=(W-c)^2,
B0=beta(W-c)^3+b(W-c)
```

makes the restricted map surjective for every `c!=0`; an exact maximal minor is `16 b c^2`.

`02-raw-shift-saturation-and-pivot.md` realizes this displacement with literal source polynomials and gives the explicit constant preimage

```text
u=W/(bc),
v=1/(2c)-(3beta/(2b))W+(3beta/(2bc))W^2.
```

Literal native corrections cancel the complete former first-boundary constant mismatch. The control itself is not Keller; it proves only that the generic raw first native boundary is saturated. **Do not continue the same unrestricted terminal-row staircase as the primary strategy.**

## Verified flatness and Wang intersection

Miyanishi–Robbiano–Wang, *Proc. Amer. Math. Soc.* **109** (1990), 327–330, DOI `10.1090/S0002-9939-1990-1021901-3`, proves that under the Jacobian hypothesis

```text
B=C[x,y] is flat over A=C[P,Q].
```

The same paper records in characteristic zero

```text
C[x,y] intersect C(P,Q)=C[P,Q],
```

citing S. S. Wang, *J. Algebra* **65** (1980), 453–494, pp. 479–481. These are now legal dependencies.

## Denominator layer closed

On the doubled source set

```text
M=B tensor_A B
 = C[x1,y1,x2,y2]/(Delta_P,Delta_Q),
Delta_h=h1-h2.
```

`04-field-descent-certificate.md` gives

```text
h in C(P,Q)
iff some nonzero target a(P,Q) kills Delta_h in M.
```

Flatness makes `M` `A`-torsion-free, so every target denominator cancels. With Wang:

```text
h in C(P,Q)
iff h in C[P,Q]
iff Delta_h=0 in M.                                  (E)
```

**Do not search for target annihilators or target torsion. That subproblem is closed.**

## Explicit diagonal/off-diagonal splitting

Write sequential divided differences

```text
Delta_P=A_P Delta_x+B_P Delta_y,
Delta_Q=A_Q Delta_x+B_Q Delta_y,
D=A_P B_Q-A_Q B_P.
```

The adjugate identities give

```text
D Delta_x=D Delta_y=0 in M,
D|diagonal=kappa.
```

Since flat + finitely presented + `Omega_(B/A)=0` makes `A->B` étale, `M` is reduced and the diagonal is open and closed. `06-etale-diagonal-idempotent.md` proves

```text
D^2=kappa D in M,
e=D/kappa is the diagonal idempotent.
```

Thus the actual off-diagonal collision algebra is

```text
C_off=(1-e)M
     = C[x1,y1,x2,y2]/(Delta_P,Delta_Q,D).           (C)
```

It is an étale, quasi-finite `B`-algebra. It need not be finite; nonproperness remains the essential escape route, so do not infer a simply-connectedness contradiction.

Every `Delta_h` vanishes on the diagonal and therefore lives entirely in `C_off`. For the R24 root:

```text
H_+ in C[P,Q]
iff Delta_H+=0 in C_off.                              (H)
```

Equivalently, test `Delta_H+` modulo `(Delta_P,Delta_Q,D)`. For this diagonal-vanishing element, adding `D` does not weaken the original equalizer test.

## Primary producer — the H_+ class in C_off

Compute the explicit R24 difference

```text
Delta_H+=H_+(x1,y1)-H_+(x2,y2)
```

inside the concrete algebra (C), retaining the literal RNS/native support at both source copies.

### Positive branch

Prove `Delta_H+=0` in `C_off`. Then (H) gives `H_+=Theta(P,Q)`. Consume the known lower-degree residual `P-H_+^r` and prove a **strict** minimal-degree/target-field descent. Target-ring membership alone is not terminal success.

### Negative branch

Prove the class survives. It is then already a genuine element of the actual étale off-diagonal collision algebra, not an abstract or formal collision. Compute its valuations/support at the RNS nonproper ends and feed those exact data into `docs/conductor-companion-intersection.md`.

## Exact tactics

1. Expand `Delta_H+` from the R24 coefficient/support formula, not from an abstract placeholder.
2. Reduce directly modulo `Delta_P,Delta_Q,D` in the strongest primitive `(1,2)`, even-`u`, maximal-squarefree sector.
3. Use native support and the pre-parameter common-prefix divisibility to locate the first possible nonzero term of the class on each nonproper end.
4. If the class is zero, construct the explicit syzygy and immediately attempt legal degree descent.
5. If nonzero, compute its end valuations and combine only those concrete values with the existing conductor/companion identities.
6. Preserve constructive counterexample symmetry for every surviving off-diagonal system.

## Blocked inferences

Do not use:

- centered terminal-coordinate cokernels as native invariants without transporting native spaces;
- approximate-root status or integrality as target membership;
- target torsion/annihilator searches: flatness eliminates them;
- the source-dependent `D` as a target denominator—it is the diagonal idempotent `kappa e`;
- nonzero `C_off` as a finite étale cover contradiction without proving finiteness/properness;
- conductor specialization without concrete collision data;
- `gcd(A',B')=1` as injectivity or ring equality;
- formal/rational/common-power controls as polynomial Keller examples.

## Evidence

Scoped checks retained:

- R24 global-prefix checker: `660/660` PASS;
- R24 terminal-Newton checker: `78/78` PASS;
- R25 terminal-saturation checker: `97/97` PASS;
- R25 first-native/control checker: `28/28` PASS;
- new raw-shift exact replay: `11/11` identities PASS.

These verify named algebra and controls only. R24/R25 universal claims remain **AUTHOR-PROOF** unless separately reviewed. No repository-wide formal proof is claimed.

## Exact next action

Do not compute another unrestricted terminal row, do not search for target annihilators, and do not restart generic conductor theory. Compute the explicit class

```text
Delta_H+ mod (Delta_P,Delta_Q,D)
```

on the strongest RNS sector. Its vanishing gives a Wang/flatness-backed legal target-algebra route; its survival gives the concrete étale collision observable needed by the global nonproper/conductor route.

Terminal verdict: **OPEN**.