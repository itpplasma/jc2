# JC2 — R26 audited degree-125 frontier
18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained.

## Evidence contract
Terminal success means a polynomial inverse with all four identities, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` distinct. Fixed-degree exclusions are not unrestricted JC2.
Primary graph: `docs/proof-graph-r26.yaml`.

## Conditional degree reset
The published GGHV complete-chain/census work leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`; Proposition 4.3 reduces its surviving row to two Laurent/Newton systems. Public 2026 certificate projects exclude both transcribed systems, but the degree conclusion remains conditional on the correctness/exhaustiveness of the GGHV reduction.

```text
GGHV reduction / Prop. 4.3             QUOTED-CHECKED external input
both transcribed systems impossible    EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
(72,108) impossible                    CONDITIONAL on GGHV exhaustiveness
```

A fresh literature check on 18 September 2026 found no published unconditional JC2 closure beyond this interface. Public F2 work also treats `(75,125)` as the next conditional frontier rather than as a solved case.

Conditional on those interfaces, the first fixed-degree frontier is `(75,125)` Family F2, ratio `(3,5)`. GGHV Theorem 2.20 item (8) gives `m_lambda=6,k0=3`; the selected nonzero root of the quartic `r` has multiplicity exactly two.

## Literal F2 system
Use

```text
w=x y^5, t=y, x=w t^-5,
p=t^15 P, q=t^25 Q,
E_k=sum_{i+j=k}[(i-15)p_i q_j'+(25-j)p_i' q_j],
E_k=0 for k<36, E_36=-kappa.
```

The first edge is

```text
R0=x r(w), deg r=4, r(0)!=0,
p0=lambda_P (w r)^3, q0=lambda_Q (w r)^5.
```

The corrected K1--K7/K6 chain gives

```text
tuned double-root channel impossible at Q18;
deep double-root channel impossible at Q19;
every double root robust;
P14=r^2 h, deg h<=3;
P13=r s,   deg s<=7;
root partition only [2,2] or [2,1,1].
```

Define

```text
U=3 lambda_P s-h^2,
V=27 lambda_P^2 P12-h^3,
W=V-3hU,
sigma=rad(r).
```

The robust residues `F6=W^2-3U^3`, `F7=hF6+3U^2W` force `sigma|U,W`.

## Global Q17/Q16 collapse
Write `r=d^2 tau`, `sigma=d tau`, with `d` the squarefree double-root divisor and `tau` the simple-root divisor. The packet `research/r26-degree125-frontier/05-f2-q17-q16-hermite-collapse.md` proves at AUTHOR-PROOF scope

```text
r|W, r|hU, r|U^2.
```

Define

```text
A=U^2/r, Y=hU/r, Z=W/r, hA=UY,
X=81 lambda_P^3 P11.
```

Q17 is

```text
Q8(X)=X^2-(3A+2hZ)X+L8=0 mod r,
L8=3A^2-3hYA+6hAZ-UZ^2+h^2Z^2,
Delta=-3A^2+12UY^2-12UYZ+4UZ^2.
```

At a double root with `ord U=1`, Q16 forces `3Y=2Z`. With `a=d/gcd(d,u)` in the preceding normalization, `a|h` and `a|(3Y-2Z)`. The finite classes are `S22: deg a=0,1,2` and `S211: deg a=0,1`. At U-simple roots the final Q16 equation determines `P10` locally. Pointwise pivots are not global interpolation theorems.

## `a=1` closure through the first Q15 lift
In `a=1`, `r|U,V,W`. Write

```text
U=r u, W=r v,
E=h v-81 lambda_P^3 P11,
R=3hu-v.
```

Q17 gives `sigma|E`; put `E=d tau z`. The complete remaining Q16 condition is

```text
d^2 tau | Phi,
Phi=9h tau z^2-R^3+d tau z(
      4374 lambda_P^4 P10/w+18uR).
```

This is CLOSED-COMPATIBLE in the literal source bands. Q16 gives `tau|R`; at a double root,

```text
R^3=9h tau z^2.
```

The depth-ten homogeneous kernel is `span((wr)^3)`. In the literal band it is exactly the legal target shear `Q -> Q+gamma P`, so it is gauge and cannot repair a pole/root residue.

After the Q16 quotient is imposed, Q15 requires `d^3 tau|H`. Its first double-root residue forces

```text
sigma=rad(r) | R=3hu-v.
```

Write

```text
R=d tau rho.
```

## New: correct second Q15 Hermite layer
Exact packet:

```text
research/r26-degree125-frontier/09-f2-a1-q15-second-hermite.md
research/r26-degree125-frontier/check_f2_a1_q15_second_hermite.py
```

A bookkeeping correction is essential. If

```text
H=d g1+d^2 g2+...,
```

then `d^3|H` requires

```text
g1(alpha)=0,
g1'(alpha)+d'(alpha)g2(alpha)=0
```

at a root `alpha` of `d`; it does **not** require `g1(alpha)=g2(alpha)=0` separately.

The corrected local Hermite calculation gives three exact strata.

### Simple roots of `r`
At every root of `tau`, Q16 and Q15 combine to the perfect square

```text
(729 lambda_P^4 P10 + 3 h w z/d)^2=0,
```

so

```text
P10=-h w z/(243 d lambda_P^4).
```

This is a finite interpolation value, not an obstruction.

### Double root with `z(alpha)=0`
Writing `q=w-alpha`, `d=d1 q+...`, `z=z1 q+...`, the first Hermite coefficient is

```text
-45/d1 * (alpha h(alpha) z1
           +243 d1 lambda_P^4 P10(alpha))^2.
```

Thus

```text
P10(alpha)=-alpha h(alpha) z1/(243 d1 lambda_P^4).
```

After imposing this value, the **complete coupled second Hermite coefficient** collapses to

```text
5 alpha^2 d1^2 h(alpha) rho(alpha)^3 tau(alpha)^2.
```

Hence

```text
h(alpha) rho(alpha)^3=0.
```

Define

```text
b=d/gcd(d,h).
```

Then every non-contact double root forces `rho(alpha)=0`, so globally

```text
boxed: b|rho,
boxed: d b tau | R.
```

This is the strongest new source divisibility of the run.

### Double root with `z(alpha)!=0`
Q16 forces `h(alpha)=0` and fixes

```text
P10(alpha)
 =-alpha h'(alpha) z(alpha)/(486 lambda_P^4 d'(alpha)).
```

Q15 then forces the contact discriminant

```text
boxed:
h'(alpha)^2
 =4 d'(alpha)^2 tau(alpha)u(alpha).
```

At the next Hermite order the coefficient of `P9(alpha)` is

```text
65610 alpha d'(alpha)^2 lambda_P^5 tau(alpha) z(alpha) !=0,
```

so `P9(alpha)` is uniquely determined. Since there are at most two double roots and the literal `P9` band is wide, these values alone do not obstruct native interpolation.

## Primary open producer
The old raw `d^2`-coefficient strategy is retired. The live producer is the **contact residual after the new lift `b|rho`**.

Exact next action:

1. Substitute `rho=b rho1` into the full remaining Q15 quotient, not only its formal `d` layers.
2. Split double roots into `h`-contact / non-contact and `z=0` / `z!=0` cells.
3. Non-contact cells already have the extra `R` multiplicity and should be eliminated from the active local unknown list.
4. On contact/nonzero-`z` cells consume the discriminant and the uniquely fixed `P10,P9` values simultaneously with the global degree bounds `deg h<=3`, `deg u<=3` and the two quartic root partitions.
5. On contact/zero-`z` cells retain the exact `P10=0` condition and compute the remaining Q15 quotient after `b|rho`; do not invent a generic pivot.
6. Test literal global interpolation only after all rootwise conditions are assembled.
7. Cross to Q14 only if these contact cells remain compatible, and identify/quotient any new legal homogeneous gauge before using it.
8. Then return to `deg a>0` Q16 cells.

The objective is either a further global divisor, a literal-support contradiction, or an exact surviving row packet suitable for constructive continuation. Do not replace this by a raw full `St(75,125)` Groebner computation.

## Fallback and branch audit
If F2 reaches a proved structural dead end, the standing `(2,3)` fallback is `g=42`, with narrow packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; the `mu=116` infinity packet is `(116,1,117,118)`.

Fresh branch audit after the Q15 second-Hermite commit:

```text
worker/r22-coupled-repair-luna-20260917   ahead 0, behind 165
worker/r22-low-digits-luna-20260917       ahead 0, behind 159
worker/r22-split-cluster-sol-20260917     ahead 0, behind 163
worker/r22-zero-root-sol-20260917         ahead 0, behind 170
worker/r16-c0-terminal-referee-20260916    ahead 1, behind 171
```

The R16 ahead commit is the already-consumed stale pre-R24 controller checkpoint; merging its obsolete dashboards would regress the canonical frontier. No merge is justified.

## Ranked tactics
1. **Primary:** consume the Q15 contact residual after `b|rho`.
2. **Then:** close `deg a>0` discriminant-zero Q16 cells and global native interpolation.
3. **Only then:** continue to deeper F2 rows with each resonance identified and quotiented by legal target/source gauges.
4. **Review:** hostile-review the global Q17/Q16 collapse and Q15 second-Hermite argument before promotion beyond `AUTHOR-PROOF`.
5. **External dependency:** audit `(72,108)` internally only if promotion becomes strategically necessary.
6. **Fallback:** use `g=42` only after a proved F2 structural dead end.
7. **Constructive symmetry:** reconstruct every exact survivor; row-system witnesses are not Keller maps.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
