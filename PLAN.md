# JC2 — R25 target-field descent frontier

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
 -> prove or falsify H_+ in C(P,Q)                              [PRIMARY OPEN]
 -> if YES: Wang intersection => H_+ in C[P,Q]
 -> legal target-algebra degree descent                         [CONDITIONAL]
 -> if NO: explicit off-diagonal H_+ collision/divided difference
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

The remainder `P-H_+^r` loses the northeast corner and ordinary degree. This is genuine original-ring information, but it is not yet a legal Keller descent because `H_+` has not been proved to belong to the target algebra `C[P,Q]`.

The first possible native failure of the formal root remains

```text
j=delta+2,   t^2 z = 1/y.
```

## R25 row-saturation result: stop the first-boundary staircase

R25 first proved that unrestricted one-variable transverse Bezout rows are saturated when `gcd(A',B')=1`; bare Bezout identities and formal all-order solvability therefore do not close JC2.

The first native calculation then exposed the terminal-origin trap. In the smallest sector

```text
(u,v;r,s)=(2,3;2,3),  delta=4,
V6^P=span(W,W^2),
V6^Q=span(1,W,W^2,W^3).
```

Centering the terminal quadratic at `W=0` creates an apparent one-dimensional constant cokernel, but retaining the raw displacement

```text
A0=(W-c)^2,
B0=beta(W-c)^3+b(W-c)
```

makes the restricted map

```text
T6,c(u,v)=u[3 beta(W-c)^2+b]-2(W-c)v
```

surjective for every `c!=0`. The preceding packet already found an exact maximal minor `16 b c^2`.

The new literal-polynomial control in `02-raw-shift-saturation-and-pivot.md` removes any remaining ambiguity. Set

```text
z=x^2y,
Z=y^2(z-1)-c,
P0=Z^2+x^3/3,
Q0=beta Z^3+bZ+(beta/2)x^3Z.
```

Then

```text
J(P0,Q0)=z(3z-2)(b+(beta/2)x^3),
```

so this is a negative control, not a Keller pair. Nevertheless its terminal leading pair is exactly the raw displaced pair above. Moreover

```text
u=W/(bc),

v=1/(2c) - (3beta/(2b))W + (3beta/(2bc))W^2
```

satisfies

```text
T6,c(u,v)=1.
```

The directions have literal original-polynomial row-6 witnesses. Explicit native corrections built from them cancel the complete former first-boundary constant mismatch. The corrected transformed Jacobian agrees with the Keller target through `t^5`; the next error begins at `4bW t^6`.

**Durable conclusion:** the raw first native boundary is generically saturated by actual original-polynomial directions. Do not continue the same row-by-row cokernel staircase as the primary strategy. The exceptional centered stratum `c=0` remains a special locus, but no theorem forces a hypothetical minimal Keller survivor onto it.

## Verified literature bridge

The previously pending field-intersection theorem is now pinned from the primary literature.

Miyanishi–Robbiano–Wang, *Proc. Amer. Math. Soc.* **109** (1990), 327–330, DOI `10.1090/S0002-9939-1990-1021901-3`, explicitly records under the characteristic-zero Jacobian hypothesis

```text
S intersect k(f1,...,fn) = R,
S=k[x1,...,xn],  R=k[f1,...,fn].
```

The paper cites S. S. Wang, *J. Algebra* **65** (1980), 453–494, pp. 479–481, DOI `10.1016/0021-8693(80)90233-1`, for this consequence. See `research/r25-terminal-algebraization/03-wang-field-intersection.md`.

Therefore for JC2

```text
C[x,y] intersect C(P,Q) = C[P,Q].                    (Wang intersection)
```

A nonzero constant Jacobian is reduced to determinant `1` by target scaling.

This theorem is now a legal dependency. It does **not** prove that `H_+` lies in `C(P,Q)`.

## Primary producer — approximate-root target-field membership

The highest-value target is now

```text
R25_APPROX_ROOT_TARGET_FIELD_MEMBERSHIP:
    prove or falsify H_+ in C(P,Q).
```

This is the smallest missing algebraization step between R24's genuine polynomial approximate root and a legal target-algebra operation.

### Positive branch

Prove that `H_+` is invariant on the generic conjugates of the finite extension

```text
C(P,Q) subset C(x,y).
```

Then `H_+ in C(P,Q)`. Since already `H_+ in C[x,y]`, Wang immediately gives

```text
H_+ in C[P,Q].
```

Write `H_+=Theta(P,Q)` and test whether the known lower-degree residual

```text
P-H_+^r
```

yields a strict degree/field descent in the minimal-counterexample setup. Do not stop at ring membership; exhibit the actual decreasing invariant or contradiction.

### Negative branch

If `H_+` is not target-field-valued, produce generic source conjugates

```text
(P,Q)(x1,y1)=(P,Q)(x2,y2),
H_+(x1,y1) != H_+(x2,y2).
```

The corresponding divided difference is concrete off-diagonal collision data. Feed that specific divisor/observable into `docs/conductor-companion-intersection.md`. This is a new producer and does not justify restarting generic conductor theory.

## Exact tactics

1. Express the R24 formula for `H_+` in the generic finite extension over `L=C(P,Q)`.
2. Work on the off-diagonal component of the generic fibre product `Spec K x_L Spec K`, `K=C(x,y)`.
3. Compute/characterize
   ```text
   Delta_H = H_+(x1,y1)-H_+(x2,y2).
   ```
4. Use the RNS support, common-prefix divisibility, target degree-`r` orbit, and scalar-Faber constraints to force `Delta_H=0` or isolate its first permitted nonzero term.
5. If `Delta_H=0` generically, invoke Wang immediately and attempt legal minimal-degree descent.
6. If not, retain the exact collision divisor and combine it with the existing different/conductor/companion identities; do not replace it with abstract conductor rhetoric.
7. Keep the counterexample lane symmetric: any globally consistent collision system must also be solved constructively for exact polynomial `P,Q`.

## Blocked inferences

Do not use any of the following:

- centered terminal-coordinate cokernels as native invariants without transporting the native spaces;
- approximate-root status as proof of `H_+ in C(P,Q)`;
- integrality as proof of target-field membership;
- Wang intersection before field membership is established;
- conductor specialization without a proved membership/annihilation bridge;
- `gcd(A',B')=1` as proof of injectivity or ring equality;
- target eliminant polynomiality alone to exclude Kummer monodromy;
- formal/rational/common-power controls as polynomial Keller examples.

## Counterexample symmetry

At every consistent generic-fibre collision system, pursue both outcomes. A negative result counts only after exact `P,Q in C[x,y]`, exact `J(P,Q)=kappa!=0`, and an independent noninvertibility certificate such as a verified collision or generic degree greater than one.

## Evidence

Existing scoped checks remain:

- R24 global-prefix checker: `660/660` PASS;
- R24 terminal-Newton checker: `78/78` PASS;
- R25 terminal-saturation checker: `97/97` PASS;
- R25 first-native/control checker: `28/28` PASS.

The new raw-shift checker independently verifies 11 exact identities: the literal family Jacobian, terminal leading pair, explicit constant preimage, four native witnesses, terminal coordinate determinant, cancellation through `t^5`, and the first remaining `4bW t^6` term. These are finite exact regressions, not a universal proof.

R24/R25 universal claims remain **AUTHOR-PROOF** unless separately reviewed. No repository-wide formal proof is claimed.

## Exact next action

Do not compute the next unrestricted terminal row. Compute the generic-fibre divided difference of the specific R24 polynomial approximate root `H_+` and determine whether it vanishes identically on the off-diagonal generic fibre. This single question now bifurcates into either a Wang-backed legal target-algebra descent or a concrete collision/conductor producer.

Terminal verdict: **OPEN**.