# JC2 — R26 audited degree-125 frontier
18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained.

## Evidence contract
Terminal success means a polynomial inverse with all four identities, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` distinct. Fixed-degree exclusions are not unrestricted JC2.

Primary R26 delta graph: `docs/proof-graph-r26-q13.yaml`. The older `docs/proof-graph.yaml` remains the inherited global graph and is not evidence of R26 promotion.

## Conditional degree reset
The published GGHV complete-chain/census work leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`; Proposition 4.3 reduces its surviving row to two Laurent/Newton systems. Public 2026 certificate projects exclude both transcribed systems, but the degree conclusion remains conditional on the correctness/exhaustiveness of the GGHV reduction.

```text
GGHV reduction / Prop. 4.3             QUOTED-CHECKED external input
both transcribed systems impossible    EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
(72,108) impossible                    CONDITIONAL on GGHV exhaustiveness
```

Conditional on those interfaces, the first fixed-degree frontier is `(75,125)` Family F2, ratio `(3,5)`. This remains only a fixed-degree route inside unrestricted JC2.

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
every double root robust;
P14=r^2 h, deg h<=3;
P13=r s,   deg s<=7;
root partition only [2,2] or [2,1,1].
```

Write `r=d^2 tau`, `sigma=d tau`, and define

```text
U=3 lambda_P s-h^2,
V=27 lambda_P^2 P12-h^3,
W=V-3hU.
```

The global Q17/Q16 packet gives, at AUTHOR-PROOF scope,

```text
r|W, r|hU, r|U^2.
```

## Zero-row frontier is exhausted at current scope
### `a=1`
With `a=d/gcd(d,u)`, the full-lift class `a=1` has been carried through Q15, Q13 and Q12. The strongest global lifts are

```text
U=r u,
W=r v,
r | E,
sigma | F10,
sigma*b | F10 at non-contact double roots,
F10=243 lambda_P^4 P10+w h z1,
b=d/gcd(d,h).
```

The Q13 non-contact residual is the exact cusp

```text
Y^2+C^3=0.
```

Q12 does not close it:

```text
nonsingular cusp     -> P8 Hermite pivot;
singular cusp        -> C'=Y'=0, compatible;
contact zero-z cells -> exact compatible controls.
```

Most importantly, note 12 gives an original-polynomial common-power control

```text
P=H^3, Q=H^5, J(P,Q)=0
```

which survives every zero row. Therefore another blind descent Q11/Q10 cannot be a universal Keller closer unless it uses information absent from this control.

### `deg a>0`
The complete Q16 class table had exact native survivors in all remaining classes:

```text
S22 : deg a=2,
S22 : deg a=1,
S211: deg a=1.
```

Note 14 then kills every one at Q15. At any U-simple double root the literal Q15 row has the unavoidable pole

```text
[q^-5] Q15
 = - U1 lambda_Q alpha^2
     /(3^12 R0^5 lambda_P^10)
   * (5 R0^2 X0^2-20 R0 U1^2 X0+21 U1^4).
```

Using the Q17 equation `t^2-3t+3=0`, the bracket reduces to `6-5t`; the resultant is `21`, hence the pole cannot vanish. Therefore

```text
boxed: deg a>0 impossible,
boxed: a=1 is the only F2 class left.
```

Packets:

```text
research/r26-degree125-frontier/12-f2-a1-q12-after-q13.md
research/r26-degree125-frontier/13-f2-degapos-q16-survivors.md
research/r26-degree125-frontier/14-f2-degapos-q15-pole.md
```

## Primary open producer: first nonzero Keller row
The zero rows no longer distinguish the surviving `a=1` class from the common-power Jacobian-zero control. The live producer is now the first nonzero row `E_36=-kappa`.

Note 15 compresses it to one scalar ratio defect. Put

```text
L=log(q^3/p^5).
```

Then exactly

```text
F=-15 p q_w+25 p_w q+t(p_t q_w-p_w q_t)
 =p q[-5L_w+(t/3)((log p)_t L_w-(log p)_w L_t)],
F=-kappa t^36.
```

If `L_m t^m` is the first nonzero ratio defect in a zero row, then

```text
5 c L_m'+m c' L_m=0,
c=w r,
```

hence `L_m=gamma c^(-m/5)`. Since `c` has a simple zero at `w=0`, rationality forces `5|m`; this exactly explains the five-step resonance ladder.

The endpoint value at `w=0` is not a new obstruction:

```text
E_36(0)
 =-p10'(0)q26(0)+p16(0)q20'(0)
 =-J(P,Q)(0,0)
 =-kappa.
```

Thus the useful endpoint object is the nonconstant reduced row

```text
Ehat_36=(E_36+kappa)/w,
boxed: Ehat_36=0,
deg_w Ehat_36<=32.
```

Packet and exact scoped checker:

```text
research/r26-degree125-frontier/15-f2-endpoint-ratio-defect.md
research/r26-degree125-frontier/check_f2_endpoint_ratio_defect.py
```

## Exact next work
1. Express the already-known `a=1` zero-row solution in ratio-defect variables through the resonance depths `5,10,...,35`.
2. Substitute that quotient into the exact endpoint identity and form `Ehat_36`, with the affine constant removed from the outset.
3. Reduce `Ehat_36` first modulo `r`, then modulo `d` and `tau` if the root strata separate. The roots of `r` are nonzero, so the `w=0` affine tautology cannot absorb the residue.
4. Test whether late native bands can interpolate every endpoint residue. If yes, record that as a proved endpoint interpolation dead end; do not resume the zero-row staircase.
5. If an endpoint residue survives, convert it into a global divisor/degree contradiction in the original polynomial ring and only then claim fixed-degree F2 exclusion.
6. Reconstruct every exact survivor. A row-system witness is not a Keller counterexample.

Do not replace this by a raw full `St(75,125)` Groebner computation.

## Branch / queue audit
The live worker refs inspected in this wave are old provenance lanes behind `main`; no mergeable mathematical delta was found. There are no open issues or pull requests carrying a competing frontier packet.

## Fallback and ranked tactics
If F2 reaches a proved structural dead end, the standing `(2,3)` fallback is `g=42`, with packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; the `mu=116` infinity packet is `(116,1,117,118)`.

1. **Primary:** quotient the full `a=1` zero-row normal form into `Ehat_36` and compute its residue modulo `r`.
2. **Review:** hostile-review the Q15 U-simple pole and the earlier global Q17/Q16/Q13 lifts before any evidence promotion.
3. **External dependency:** audit `(72,108)` internally only if promotion becomes strategically necessary.
4. **Fallback:** use `g=42` only after a proved F2 structural dead end.
5. **Constructive symmetry:** reconstruct every exact survivor; finite row systems are not counterexamples.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
