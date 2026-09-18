# JC2 — R26 audited degree-125 frontier
18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained.

## Evidence contract
Terminal success means a polynomial inverse with all four identities, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` distinct. Fixed-degree exclusions are not unrestricted JC2.

Primary graph: `docs/proof-graph-r26-q13.yaml` (delta over `docs/proof-graph-r26.yaml`).

## Conditional degree reset
The published GGHV complete-chain/census work leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`; Proposition 4.3 reduces its surviving row to two Laurent/Newton systems. Public 2026 certificate projects exclude both transcribed systems, but the degree conclusion remains conditional on the correctness/exhaustiveness of the GGHV reduction.

```text
GGHV reduction / Prop. 4.3             QUOTED-CHECKED external input
both transcribed systems impossible    EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
(72,108) impossible                    CONDITIONAL on GGHV exhaustiveness
```

A fresh literature check on 18 September 2026 found no published unconditional JC2 closure beyond this interface. Conditional on those interfaces, the first fixed-degree frontier is `(75,125)` Family F2, ratio `(3,5)`. GGHV Theorem 2.20 item (8) gives `m_lambda=6,k0=3`; the selected nonzero root of the quartic `r` has multiplicity exactly two.

## Literal F2 system and established reductions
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

The robust residues force `sigma|U,W`.

Write `r=d^2 tau`, `sigma=d tau`, with `d` the squarefree double-root divisor and `tau` the simple-root divisor. The global Q17/Q16 packet gives, at AUTHOR-PROOF scope,

```text
r|W, r|hU, r|U^2.
```

For `A=U^2/r`, `Y=hU/r`, `Z=W/r`, one has `hA=UY`; Q17 becomes a quadratic modulo `r`. At a double root with `ord U=1`, Q16 forces `3Y=2Z`. With `a=d/gcd(d,u)`, the finite classes are `S22: deg a=0,1,2` and `S211: deg a=0,1`.

## `a=1` through Q15/Q13
In `a=1`, write

```text
U=r u, W=r v,
E=h v-81 lambda_P^3 P11,
R=3 h u-v.
```

Q17 gives `sigma|E`; the Q16/Q15 packets then force

```text
E=d tau z,
R=d tau rho,
b=d/gcd(d,h),
b|rho.
```

The corrected second Q15 Hermite layer gives

```text
non-contact double root:
    z(alpha)=0, rho(alpha)=0;

h-contact, z(alpha)=0:
    P10(alpha)=0, no second-order Q15 obstruction;

h-contact, z(alpha)!=0:
    contact discriminant + P10/P9 pivots.
```

The depth-twelve Q13 pole calculation kills the entire last contact/nonzero-`z` branch. Hence globally

```text
boxed: d|z,
boxed: r|E.
```

Write `z=d z1`, `E=r z1`. The Q15 root values unify to

```text
boxed:
sigma | F10,
F10 := 243 lambda_P^4 P10+w h z1.
```

## New: Q13 zero-`z` lift
Exact packet:

```text
research/r26-degree125-frontier/11-f2-a1-q13-zeroz-lift.md
research/r26-degree125-frontier/check_f2_a1_q13_zeroz_lift.py
```

Write `F10=sigma K10`. At every **non-contact** double root `alpha` (equivalently a root of `b=d/gcd(d,h)`), the first remaining Q13 Laurent coefficient is

```text
[q^-4] Q13
 = 5 lambda_Q h(alpha)^2 K10(alpha)^2
   /(3^14 d'(alpha)^4 lambda_P^12 tau(alpha)).
```

Thus

```text
boxed: b | K10,
boxed: sigma b | F10.
```

This is the strongest new global divisor. It is genuinely non-contact: at an `h`-contact root the square vanishes identically.

After this lift, at a non-contact root put

```text
theta=(K10/d)(alpha),
rhobar=(R/r)(alpha),
C=z1(alpha)-h(alpha)rhobar+3u(alpha)^2,
X=3^7 lambda_P^5 P9(alpha)/alpha,
Y=X-3h(alpha)theta/alpha+3u(alpha)(C-u(alpha)^2).
```

The next Q13 pole is a unit multiple of

```text
boxed: Y^2+C^3.
```

Hence Q13 imposes the exact local cusp

```text
boxed: Y^2+C^3=0,
```

with discriminant `-4 C^3` as a quadratic in `X`. This is not a contradiction over `C`. For `C!=0` the `P9` root is simple and provides the expected Hermite pivot. The singular cell `C=Y=0` and the contact zero-`z` cells must be carried without illegal division.

## Primary open producer
The live producer is now **Q12 after the Q13 lift/cusp quotient**, not the already-consumed Q13 value equation.

Status (controller, 18 Sep 04:58): deriving the complete Q12 non-contact/contact Hermite packet after the Q13 lift; in progress.

Exact next action:

1. Carry `sigma b | (243 lambda_P^4 P10+w h z1)` into the complete Q12 coefficient.
2. At non-contact roots first quotient by the Q13 cusp `Y^2+C^3`; treat `C!=0` and the singular `C=Y=0` cell separately.
3. At contact roots keep the free `K10` value and compute the coupled Q13/Q12 Hermite packet without dividing by `h`.
4. Determine whether the literal `P8` band is a genuine interpolation pivot or whether Q12 forces another global divisor.
5. If Q12 is closure-compatible, stop the mechanical `a=1` staircase and return to the finite `deg a>0` Q16 classes.
6. Reconstruct every exact survivor; row-system witnesses are not Keller maps.

Do not replace this by a raw full `St(75,125)` Groebner computation.

## Branch audit
Fresh comparison at the pre-update main head found:

```text
worker/r22-coupled-repair-luna-20260917   ahead 0, behind 170
worker/r22-low-digits-luna-20260917       ahead 0, behind 164
worker/r22-split-cluster-sol-20260917     ahead 0, behind 168
worker/r22-zero-root-sol-20260917         ahead 0, behind 175
```

The four R22 heads are strict ancestors and contain no mergeable mathematical delta. `worker/r16-c0-terminal-referee-20260916` has one old pre-R24 controller commit ahead and was 176 commits behind; its mathematical evidence has already been consumed, so merging its stale dashboards would be destructive.

## Fallback and ranked tactics
If F2 reaches a proved structural dead end, the standing `(2,3)` fallback is `g=42`, with narrow packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; the `mu=116` infinity packet is `(116,1,117,118)`.

1. **Primary:** complete Q12 after the new non-contact `P10` lift and Q13 cusp quotient.
2. **Then:** close `deg a>0` Q16 cells and global native interpolation if Q12 shows only interpolation-compatible pivots.
3. **Review:** hostile-review the global Q17/Q16 collapse, Q15 second-Hermite argument, Q13 contact pole, and Q13 zero-`z` lift before promotion beyond `AUTHOR-PROOF`.
4. **External dependency:** audit `(72,108)` internally only if promotion becomes strategically necessary.
5. **Fallback:** use `g=42` only after a proved F2 structural dead end.
6. **Constructive symmetry:** reconstruct every exact survivor; finite row systems are not counterexamples.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
