# JC2 — R25 doubled-source equalizer frontier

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
 -> decide Delta_H+ in (Delta_P,Delta_Q) on doubled source      [PRIMARY OPEN]
 -> if YES: H_+ in C[P,Q] and test strict legal degree descent
 -> if NO: exact off-diagonal H_+ collision observable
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
- `docs/proof-graph-r25.yaml`;
- `docs/conductor-companion-intersection.md` and `docs/route-ledger.md`.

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

## Established R24 algebraization gain

R24 proves in this strongest sector that the selected `r`-th root of the normalized `P`-series is Laurent-polynomial for every row `<2 delta`. Native support pulls coefficients through `j=delta+1` back to an actual polynomial approximate root

```text
H_+ in C[x,y].
```

The remainder `P-H_+^r` loses the northeast corner and ordinary degree. This is genuine original-ring information, but is not yet a legal Keller descent because `H_+` has not been proved to belong to `C[P,Q]`.

The first possible native failure of the formal root remains

```text
j=delta+2,   t^2 z = 1/y.
```

## R25 row-saturation result: stop the first-boundary staircase

In the smallest sector

```text
(u,v;r,s)=(2,3;2,3), delta=4,
V6^P=span(W,W^2),
V6^Q=span(1,W,W^2,W^3),
```

the formally centered terminal pair has an apparent constant cokernel. Retaining the raw displacement

```text
A0=(W-c)^2,
B0=beta(W-c)^3+b(W-c)
```

makes the restricted map

```text
T6,c(u,v)=u[3 beta(W-c)^2+b]-2(W-c)v
```

surjective for every `c!=0`; an exact maximal minor is `16 b c^2`.

The literal-polynomial control in `02-raw-shift-saturation-and-pivot.md` realizes this displacement with

```text
z=x^2y,
Z=y^2(z-1)-c,
P0=Z^2+x^3/3,
Q0=beta Z^3+bZ+(beta/2)x^3Z.
```

It is deliberately not Keller:

```text
J(P0,Q0)=z(3z-2)(b+(beta/2)x^3).
```

But its terminal leading pair is the exact raw displaced pair, and

```text
u=W/(bc),
v=1/(2c)-(3beta/(2b))W+(3beta/(2bc))W^2
```

satisfies `T6,c(u,v)=1`. These directions have literal original-polynomial row-6 witnesses. Explicit native corrections cancel the complete former first-boundary constant mismatch; the next transformed-Jacobian error begins at `4bW t^6`.

**Durable conclusion:** the raw first native boundary is generically saturated by actual original-polynomial directions. Do not continue the same row-by-row cokernel staircase as the primary strategy. The exceptional centered stratum `c=0` remains special, but no theorem forces a hypothetical minimal Keller survivor onto it.

## Verified flatness and intersection inputs

Miyanishi–Robbiano–Wang, *Proc. Amer. Math. Soc.* **109** (1990), 327–330, DOI `10.1090/S0002-9939-1990-1021901-3`, proves under the Jacobian hypothesis that

```text
B=C[x,y]
is flat over
A=C[P,Q].
```

The same paper explicitly records in characteristic zero

```text
C[x,y] intersect C(P,Q)=C[P,Q],
```

citing S. S. Wang, *J. Algebra* **65** (1980), 453–494, pp. 479–481, DOI `10.1016/0021-8693(80)90233-1`. A nonzero constant Jacobian is reduced to determinant `1` by target scaling.

These are now legal dependencies; see `03-wang-field-intersection.md` and `05-flatness-equalizer-collapse.md`.

## Exact doubled-source reduction

Put

```text
R=C[x1,y1,x2,y2],
I=(P1-P2,Q1-Q2),
Delta_h=h(x1,y1)-h(x2,y2).
```

For any polynomial `h in C[x,y]`, `04-field-descent-certificate.md` proves

```text
h in C(P,Q)
iff
there exists 0!=a(P,Q) with a(P1,Q1) Delta_h in I.
```

Keller flatness sharpens this. Since

```text
R/I = B tensor_A B
```

is `A`-flat and hence `A`-torsion-free, every nonzero target denominator cancels. Combining with Wang gives the exact equivalence

```text
h in C(P,Q)
iff h in C[P,Q]
iff Delta_h in I.                                   (E)
```

Thus there is **no target-annihilator subproblem left**. Searching for target torsion is wasted effort.

For the R24 root the primary question is exactly

```text
Delta_H+ = H_+(x1,y1)-H_+(x2,y2)
        ?in
I=(P1-P2,Q1-Q2).                                    (PRIMARY)
```

A positive answer must exhibit a finite polynomial identity

```text
Delta_H+ = G(P1-P2)+K(Q1-Q2).                       (1)
```

It immediately proves `H_+ in C[P,Q]`. A negative answer simultaneously proves `H_+ notin C(P,Q)` and supplies a genuine generic collision observable.

## Universal divided-difference control

Sequential divided differences give

```text
P1-P2=A_P(x1-x2)+B_P(y1-y2),
Q1-Q2=A_Q(x1-x2)+B_Q(y1-y2),
D=A_P B_Q-A_Q B_P.
```

The adjugate identities imply

```text
D(x1-x2), D(y1-y2) in I,
D Delta_h in I for every polynomial h,
D|diagonal=kappa.
```

This does **not** solve (PRIMARY): `D` depends on the two source points and is not a target coefficient. The live problem is exact membership of `Delta_H+` itself, not source-dependent annihilation.

## Primary producer — exact equalizer membership of H_+

Use the explicit R24 formula for `H_+` on both source copies and reduce `Delta_H+` directly modulo `(Delta_P,Delta_Q)`, without saturation by target polynomials.

### Positive branch

Construct `G,K` in (1). Then write

```text
H_+=Theta(P,Q)
```

and consume the known lower-degree residual `P-H_+^r`. Success still requires an actual strict decreasing invariant in the minimal-counterexample setup; target-ring membership alone is not the final theorem.

### Negative branch

Prove exact nonmembership of `Delta_H+` in `I` on a surviving universal RNS stratum. Then retain its nonzero class on the off-diagonal doubled source and feed its support/valuations into `docs/conductor-companion-intersection.md`. This is concrete collision data; do not replace it with generic conductor rhetoric.

## Exact tactics

1. Expand `Delta_H+` from the R24 native coefficient formula, not an abstract new variable.
2. Reduce modulo `Delta_P,Delta_Q` while preserving both literal RNS rectangles.
3. Use the divided-difference determinant only to separate/remove diagonal factors; do not count it as a target denominator.
4. Search directly for a syzygy (1), first in the strongest `(1,2)`, even-`u`, maximal-squarefree sector.
5. If no syzygy exists, isolate the first support/valuation class surviving on an off-diagonal component and combine it with the existing conductor/companion identities.
6. If a syzygy exists, invoke Wang/flatness immediately and prove legal degree descent from `P-H_+^r`.
7. Keep the counterexample lane symmetric: every globally consistent off-diagonal system should also be solved constructively for exact polynomial `P,Q`.

## Blocked inferences

Do not use:

- centered terminal-coordinate cokernels as native invariants without transporting native spaces;
- approximate-root status or integrality as target-field membership;
- target torsion/annihilator searches: flatness eliminates them;
- the source-dependent determinant `D` as if it were a target coefficient;
- conductor specialization without a concrete equalizer/collision bridge;
- `gcd(A',B')=1` as injectivity or ring equality;
- target eliminant polynomiality alone to exclude Kummer monodromy;
- formal/rational/common-power controls as polynomial Keller examples.

## Counterexample symmetry

At every consistent doubled-source collision system, pursue both outcomes. A negative result counts only after exact `P,Q in C[x,y]`, exact `J(P,Q)=kappa!=0`, and an independent noninvertibility certificate such as a verified collision or generic degree greater than one.

## Evidence

Scoped checks retained:

- R24 global-prefix checker: `660/660` PASS;
- R24 terminal-Newton checker: `78/78` PASS;
- R25 terminal-saturation checker: `97/97` PASS;
- R25 first-native/control checker: `28/28` PASS;
- new raw-shift exact replay: `11/11` identities PASS.

These verify named algebra and controls only. R24/R25 universal claims remain **AUTHOR-PROOF** unless separately reviewed. No repository-wide formal proof is claimed.

## Exact next action

Do not compute the next unrestricted terminal row and do not search for target annihilators. Compute whether the explicit R24 difference `Delta_H+` lies in `(Delta_P,Delta_Q)` on the doubled source. This one exact ideal-membership problem now bifurcates directly into either a legal target-algebra descent or a concrete collision/conductor producer.

Terminal verdict: **OPEN**.