# JC2 — R26 audited degree-125 frontier
18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained.

## Evidence contract
Terminal success means a polynomial inverse with all four identities, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` distinct. Fixed-degree exclusions are not unrestricted JC2.
Primary graph: `docs/proof-graph-r26.yaml`.

## Conditional degree reset
The published GGHV complete-chain/census work leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`; Proposition 4.3 reduces its surviving row to two Laurent/Newton systems. A 2026 exact-certificate artifact excludes both transcribed systems, with an independent public replay/adjudication.
```text
GGHV reduction / Prop. 4.3             QUOTED-CHECKED external input
both transcribed systems impossible    EXTERNAL-EXACT-INDEPENDLY-AUDITED
(72,108) impossible                    CONDITIONAL on GGHV exhaustiveness
```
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
At a double root with `ord U=1`, Q16 forces `3Y=2Z`. With `a=d/gcd(d,u)`, `U=sigma u`,
```text
a|h, a|(3Y-2Z).
```
The finite classes are `S22: deg a=0,1,2` and `S211: deg a=0,1`. For `C=X-hZ-(3/2)A`, `4C^2-Delta=4Q8`; at U-simple roots `C` is a unit and Q16 determines `P10` locally.

## New `a=1` closure and Q15 lift
New exact packet:
```text
research/r26-degree125-frontier/08-f2-a1-q16-q15-first-residue.md
research/r26-degree125-frontier/check_f2_a1_q16_q15.py
```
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
This is **CLOSED-COMPATIBLE** in the literal source bands. Q16 gives `tau|R`; at a double root,
```text
R^3=9h tau z^2.
```
The literal supports are wide enough for the required interpolation:
```text
p4=w^3 P11, deg P11<=11,
p5=w^2 P10, deg P10<=12.
```
Exact source-band witnesses for both `[2,2]` and `[2,1,1]` survive Q17, Q16 and Q15. They are row-system controls, not Keller maps.

### Depth-ten resonance is gauge
At Q15 the new homogeneous kernel is `span((wr)^3)`. In the literal band
```text
delta Q15=xi lambda_Q r^3,
```
which is exactly the legal target shear
```text
Q -> Q+gamma P, gamma=xi lambda_Q/lambda_P.
```
Thus it can be gauged away and cannot repair a pole residue.

### First Q15 producer
After the Q16 quotient is imposed, Q15 requires `d^3 tau|H`, with
```text
H=-15 R^2 w^2 z mod d.
```
Combining this with the Q16 cusp gives `d|R`; since Q16 already gives `tau|R`,
```text
boxed: sigma=rad(r) | R=3hu-v.
```
Writing `R=d tau rho`, the next two Q15 coefficients are
```text
5(-531441 lambda_P^8 P10^2-h phi w^2+9 tau u w^2 z^2)
```
and
```text
15 tau w(
 -1458 lambda_P^4 P10 rho u
 +4374 lambda_P^5 P9 z
 -rho^2 tau w z
 +12u^3 w z).
```
These are now the primary producer.

## Primary open producer
Finish Q15 in `a=1` before returning to the less collapsed `deg a>0` Q16 cells.
Exact next action:
1. Consume the displayed `d^1` Q15 equation together with the Q16 quotient `phi`.
2. Split `z=0` versus `z!=0` on each double root.
3. On `z!=0`, use the explicit `P9` pivot in the `d^2` equation and test simultaneous literal interpolation.
4. On `z=0`, compute the remaining `d^2/d^3` Hermite condition; do not replace the lost pivot by a generic variable.
5. If `a=1` stays compatible through Q15, reconstruct the surviving literal source bands before marching deeper.
6. Then return to `deg a>0`, carrying U-simple `P10` values with the discriminant-zero Q16 conditions.
Do not treat the depth-ten resonance as a free obstruction-killing scalar: it is target-shear gauge. Do not replace this by a raw full `St(75,125)` Groebner computation.

## Fallback and branch audit
If F2 reaches a proved structural dead end, the standing `(2,3)` fallback is `g=42`, with narrow packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; the `mu=116` infinity packet is `(116,1,117,118)`.
All four R22 worker refs remain strict ancestors of `main`. The R16 controller has one stale pre-R24 bookkeeping commit and is far behind; its mathematical evidence was already consumed. There are no open issues or pull requests. No merge is justified.

## Ranked tactics
1. **Primary:** finish the `a=1` Q15 Hermite lift from `sigma|3hu-v`.
2. **Then:** close `deg a>0` discriminant-zero Q16 cells and global native interpolation.
3. **Only then:** continue to deeper F2 rows with each new resonance identified and quotiented by legal target/source gauges.
4. **Review:** hostile-review the global Q17/Q16 collapse and new Q15 checker before promotion beyond `AUTHOR-PROOF`.
5. **External dependency:** audit `(72,108)` internally only if promotion becomes strategically necessary.
6. **Fallback:** use `g=42` only after a proved F2 structural dead end.
7. **Constructive symmetry:** reconstruct every exact survivor.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
