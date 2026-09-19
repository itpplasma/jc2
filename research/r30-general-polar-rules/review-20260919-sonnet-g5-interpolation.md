# Cross-model independent review — R30_Q3_TWO_TWO_ONE_ONE_G5_INTERPOLATION

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r30-general-polar-rules/24-q3-two-two-one-one-g5-interpolation.md
  sha256: d83473e674e5aa4919a9a52a3025e87160dfc5d056cd5e1a7640e0f87694f491
```

The note's own digest is unchanged from the Luna review. The checker's file
digest is **not** unchanged: the frozen Luna digest is
`916dd2e203517365a7ff9c35cfa1dbcbf4bf4ab834a38c47fa80c3ac56464c56`, the
current file hashes to `9865b305e7831ea34f245ffd969860795b632e80982fe456e3e281f17d160021`.
I checked `git log -p` for the file: the only change (commit `6d6e57ec`,
"Repair eight checkers for SageMath 10.9 and re-freeze them from real runs")
replaces the `sage -python -` stdin invocation (removed in SageMath 10.9)
with `sage <tempfile>`; the `SAGE_WORKER` payload string is byte-identical
before and after. This matches the task's stated repair and is not a
mathematical content change.

## Replay

`timeout 300 python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g5_interpolation.py`
→ **PASS** in under 1s, output identical to the note's/Luna's recorded
transcript (J2/J3 determinant, `a*(a+1)=0` rank-drop forcing, both g5
fingerprints `(15,193,(4,9,10,2))`/`(15,235,(4,9,10,2))`, leakage fingerprint
`(6,17,(2,3,4,1))`).

## Independent derivation

`review_20260919_sonnet_g5_interpolation.py` (this folder), plain sympy (not
Sage), independent code throughout.

**(A) Interpolation matrix and rank-drop minors.** Reconstructing the packet
and the `4x4` `J2/J3` matrix from scratch (own Taylor-coefficient code, not
Sage's) gives `det(M)=b*(1-S)/(2*P*(1-S+P))` exactly, matching eq. (6). The
five augmented `S=1` minors, recomputed independently, match eq. (7)
exactly, including the fourth minor `-a*b^2*(a+1)/(2*P^2)`, whose vanishing
on the legal locus `b*P!=0` forces `a*(a+1)=0` — eq. (8) confirmed.

**(B) The nontrivial part: does the 2-jet truncation actually give the exact
`g5`?** The note's derivation of `g5` (eqs. 9-10) uses only a 2-jet
approximate critical point `t1*s+t2*s^2` and argues the omitted error is
`O(s^3)` in `Psi_u`, hence `O(s^6)` in the critical *value*, so it cannot
affect the `s^5` coefficient. I tested this claim directly rather than
taking it on faith: for 6 random rational instances of `(a,S,P,b)`
(3 at `root=a`, 3 at `root=a+1`), with the packet's `(C0,C1,C2,d0)` solved
from my own independent linear system, I computed `g5` two ways — (i) the
note's 2-jet shortcut, and (ii) a full order-5 series reversion of
`Psi_u(s,rho+t(s))=0` (own order-by-order elimination code solving
`t1,...,t5`, not the note's method at all). **Result: 6/6 exact rational
agreement.** This is a genuine independent confirmation of the resonance
argument, not a restatement of it: method (ii) never assumes stationarity
through only two orders, so if the note's truncation argument were wrong,
methods (i) and (ii) would generically disagree.

Both independent checks **PASS**; no gap found in the interpolation, the
rank-drop forcing, or the (subtle) truncation argument behind eqs. (9)-(10).

## Verdict: PASS

Agreement with the Luna review: full agreement that the packet
reconstruction is position-honest (only `h=1` legal weighted scaling, no
translation covariance), that the interpolation divides only by the legal
factors `b,P,R,1-S`, that the `S=1` compatibility forces exactly
`a*(a+1)=0` (not a broader vanishing), and that the 2-jet critical-value
shortcut is valid. I go further than the Luna review by numerically
falsifying-or-confirming the truncation argument on random instances rather
than only auditing its stated logic; it holds in every trial. No gap,
illegal division, omitted stratum, or quantifier drift found. No scoped-
wording repair needed. I additionally flag (see Frozen inputs) that the
checker's own digest legitimately drifted from the one recorded in the Luna
review for the documented SageMath 10.9 invocation repair only; this does
not affect the verdict.

Exact scope confirmed unchanged: this node covers the generic `S!=1`
interpolation fingerprints and the necessary `S=1` position split
(`a in {0,-1}`) only, under the literal packet, root separation, submersion,
`lambda!=0`, and 24-unit-budget hypotheses inherited from notes 22/23
(the last itself resting on the inherited CONDITIONAL
`R27_Q3_SMALLEST_POLAR_BUDGET`). It does **not** classify or saturate the
simultaneous `g5=0` system, solve the rank-drop later contacts, or assert
`g6` or closure; those are separate nodes (`R30_Q3_TWO_TWO_ONE_ONE_G56_RANKDROP`
and `R30_Q3_TWO_TWO_ONE_ONE_G5_GENERIC_SATURATION`).

## Lean scope comparison

No Lean file formalizes the generic `g5` interpolation fingerprints
themselves (the 193/235-term polynomials are not carried into Lean, as
expected for an EXACT-COMPUTATION-SCOPED fingerprint checkpoint). This
node's actual Lean-visible consequence is the rank-drop position split
`a in {0,-1}`: `JC2Formal/R30/Q3TwoTwoOneOneRankDrop.lean` defines
`AZero`/`AMinusOne`, `BZero`/`BMinusOne`, etc. as the literal packet at
exactly these two positions, matching eq. (8) here. That file's actual g5/g6
numerator and Bézout-certificate content is note 27's, not this node's, and
is reviewed separately under `R30_Q3_TWO_TWO_ONE_ONE_G56_RANKDROP`. No scope
inflation found: Lean does not assert anything about the generic `S!=1`
interpolation beyond instantiating the two positions this node derives.
