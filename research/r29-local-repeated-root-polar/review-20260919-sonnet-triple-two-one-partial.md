# Cross-model independent review (Sonnet) — R29_Q3_TRIPLE_TWO_ONE_PARTIAL

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

## Frozen inputs

Research repo base: `ec8c284addd7da48d581ecaacb6b23cdc4fe6095` (main, rebased).

```text
19-triple-two-one-double-root-partial.md
  f448e1fa8d8aa3a0dabf7509f28ca1ac432a3e0f0cf9f7a6a6441b39b8d8af0b
20-triple-two-one-double-partial-luna-review.md
  45b5528b61d7868a6e516d3ff432977f7970a2f5806c0e07e739674c3ab5d83d
check_triple_root_3_2_1_double_root_partial.py
  87a6b4cd22bb95e354df289a914ba527fb47fce5b79e17f2138e7a7600808f73
check_triple_root_3_2_1_double_partial.py
  c32e0bc6e8e7eab4611b607e5ffee7dcf1c7a56992309cba74211d96cef3b2cf
```

The note-19 and checker hashes match the ones recorded in the frozen
inputs of the Luna review (20-...), confirming no drift since that review.

## Replay

`timeout 300 python3 check_triple_root_3_2_1_double_root_partial.py` →
`PASS R29 [3,2,1] position-honest double-root partial reduction` (exit 0),
reproduced directly in this session (not just re-asserted from the
interrupted attempt, since none of the frozen files changed after the
rebase onto current main).

## Independent derivation

Script: `review_20260919_sonnet_triple_two_one_partial.py`
(run with `sage review_20260919_sonnet_triple_two_one_partial.py`).

Method: a from-scratch Sage/SageMath Newton-Puiseux engine (multivariate
polynomial rings, no sympy, no reuse of the checker's convolution/compose
functions), evaluated at concrete exact-rational random instances rather
than fully symbolically. For each instance it builds the actual global
sextic `A0(u)=(u-a)^3(u-c)^2(u-d)`, reconstructs the packet-13
`C0(u),D0(u),E0(u)` from a chosen local jet at `c`, forms
`Psi=A0+sB0+s^2C0+s^3D0+s^4E0`, `F=Psi_t`, `G=4Psi-sPsi_s`, and solves the
smooth branch `t(s)` order by order via
`t_n = -[coeff_{s^n} F(T_{n-1},s)]/F_tt(0,0)` (the note's `F_t(0,0)`, i.e.
the *second* t-derivative of Psi at the origin — this pivot notation is
worth flagging since it can misread as `F(0,0)`; see below).

All claims replay exactly at 2-3 random rational instances each:

* `B=0`: `g2=2*C0`, `g3=d0` (equation (1)).
* Simple zero (`m!=0`): `g2=(4*C0*h^3*q+m^2)/(2*h^3*q)`, confirmed
  independent of `b` (checked at `b=0` and `b=9` with all else fixed).
* Double zero (`m=0,b!=0`): `g2=2*C0`, `g3=d0-b*c`, `g4=0`.
* Forced double-zero (`C0=0,d0=bc`): `g5=C1*b*(-C1+2h^3q)/(4h^6q^2)`;
  at `C1=0`, `g6=-b^2/(2h^3q)`.
* Remaining simple root `d`: `A0'(d)=(h+q)^3q^2`, so `F` is a unit there.

Additionally, the `C1=0` local contribution `I_c<=6` was cross-checked by
a second, independent algorithm: Singular's local standard-basis `vdim`
computes `dim_C C[[s,v]]/(F,G)` directly at `(s,v)=(0,0)`, with **no**
smooth-branch assumption at all (unlike the series approach above, which
relies on `F_tt(0,0)!=0`). At `h=2,q=3,c=5,b=4` this gives `vdim=6`
exactly, matching both the note and the series computation.

## Verdict

**PASS.** Every displayed coefficient identity, the independence of the
simple-zero `g2` formula from `b`, and the `C1=0` exceptional order (`I_c=6`
exactly, not merely `<=6`, at this generic point) all reproduce by an
independent method. No omitted stratum, illegal division, or quantifier
drift was found: the note's `h*q*(h+q)!=0` partition separations and
`lambda!=0`/`m!=0`/`b!=0` chart hypotheses are exactly what the
reconstruction needs and no more.

One terminology note, not a defect: "`F_t(0,0)=-2h^3q`" in notes 19/23/25
denotes `(d/dt)F` at the origin (the *second* t-derivative of Psi, since
`F=Psi_t`), not `F(0,0)` (which is identically `0` here because `c` is a
double root of `A0`). This independent script had to work that out from
context; a one-line gloss in note 00 or note 19 would remove the ambiguity
for a future reader.

## Comparison with the Luna review

Agreement on both scoped repairs the Luna review made (the `h+q!=0`
partition separation and the `I_d=0` unit-contribution check at the
remaining simple root `d`) and on the exact allocation table
`(0,0),(1,0),(2,0)` totals `3,4,15<=24`. This review adds two things the
Luna review did not: (a) a fully independent re-derivation by a different
implementation and (b) the Singular local-ring-dimension cross-check of
`I_c=6`, which confirms the smooth-branch order-of-vanishing equals the
true local intersection multiplicity here (not merely assumed via the
`F_tt(0,0)!=0` reduction). No disagreement found.

## Lean scope comparison

No Lean file in `../jc2-formal/JC2Formal/R29/` currently exists specifically
for `R29_Q3_TRIPLE_TWO_ONE_PARTIAL`; the partial reduction's content
(partition separations, the `B=0`/simple-zero/double-zero coefficient
identities) is not yet ported into `../jc2-formal`. This is a gap in
anticipatory formalization, not a fidelity problem: nothing in the Lean
tree currently claims this node's scope narrowly or broadly.

## Exact scope

Fixed packet-13 `q=3, ell=0, r=2` cell, `[3,2,1]` partition only. Not a
`[3,2,1]` closure. Does not address the simple-zero chart, the
`C1=2h^3q` exceptional chart (covered by
`R29_Q3_TRIPLE_TWO_ONE_EXCEPTIONAL_DOUBLE_ZERO`), `[3,3]`, other
partitions, other source cells, `r>2`, `ell=1`, the immersed endpoint, or
unrestricted JC2. The inherited 24-unit polar budget
(`research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md`)
enters here as a CONDITIONAL upstream assumption (via
`R27_Q3_SMALLEST_POLAR_BUDGET`), not re-derived by this review.
