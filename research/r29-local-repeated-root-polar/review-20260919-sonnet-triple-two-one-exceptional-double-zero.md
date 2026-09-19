# Cross-model independent review (Sonnet) — R29_Q3_TRIPLE_TWO_ONE_EXCEPTIONAL_DOUBLE_ZERO

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

## Frozen inputs

Research repo base: `ec8c284addd7da48d581ecaacb6b23cdc4fe6095` (main, rebased).

```text
21-triple-two-one-double-exceptional-staircase.md
  8fa39293318f909ad96f2e1244215a731973070e90b58904732baac799b3e0eb
22-triple-two-one-double-exceptional-luna-review.md
  7fd7efad6ddc2124b146454591c0ea80750f988911b13e7eb4ad86f864cbd9f8
check_triple_root_3_2_1_double_exceptional.py
  5db8c6c6be2475ebfc61a23b7367dff15c5b496de89ae57ef0aff7b043bb8048
```

## Replay

`timeout 300 python3 check_triple_root_3_2_1_double_exceptional.py` →
`PASS R29 [3,2,1] C1=2*h^3*q exceptional staircase` (exit 0), reproduced
directly in this session; this checker itself replays
`check_triple_root_3_2_1_double_root_partial.py` via `runpy` and extends
it, so both replay together.

## Independent derivation

Script: `review_20260919_sonnet_triple_two_one_exceptional_double_zero.py`
(run with `sage <file>`).

**1. Staircase.** With the same from-scratch Sage engine as the
`_partial` review, on the exceptional chart `C0=0, d0=bc, C1=2h^3q`, at two
random rational instances: `g2=g3=g4=g5=0` identically; `g6=P6/(2h^3q)`
matches `P6=-b^2+4c^2h^3q(2c-3h+q)`; `g7` is confirmed affine in `C2`
(evaluated at `C2=0,1`) with slope `3b*(-2h^3q)/(4h^6q^2)` and intercept
`3b*P7Rest/(4h^6q^2)`, exactly matching the note's `P7` numerator.

**2. Emptiness certificate.** The note's central claim is that
`l8=l9=Q=0` with `y!=0` has no solution (`x=c/h, y=q/h`). The checker
verifies this via a lex-order sympy Groebner reduction of `Q` modulo
`(l8,l9)` plus a separate univariate-gcd check; `../jc2-formal` carries a
fully explicit, kernel-checked Bezout certificate
(`Bezout_certificate : 121*p(y)+(33y-62)(5-11y)=53`, `TripleTwoOneExceptional.lean`)
that derives the same contradiction by pure `ring`-checked polynomial
identities. This review adds a **third**, independently run computation:
Singular's own Groebner engine, **degrevlex** order (not the checker's
lex), computing `std(l8,l9,Q,z*y-1)` — the standard "multiply by an extra
unit-forcing variable" saturation trick for `y!=0`. Result: `G[1]=1`, i.e.
the saturated ideal is the unit ideal, confirming emptiness. This is a
different monomial order and a different underlying engine from both the
checker (sympy, lex) and a genuinely separate route from the Lean
certificate (explicit polynomial cofactors).

## Verdict

**PASS.** All staircase coefficients reproduce independently, and the
emptiness certificate is now confirmed by three independent routes
(sympy lex-Groebner + gcd; Lean explicit Bezout identity; Singular
degrevlex saturation). No omitted stratum or illegal division found. The
`I_c<=10` bound is exactly what the certificate delivers: `g6,...,g9`
cannot all vanish together with `P6=0`, so contact cannot reach order 10
on this branch (order-10 contact would require `g_2,...,g_9=0`, which the
staircase already forces down to `l8=l9=Q=0`, which is impossible).

## Comparison with the Luna review

Full agreement with the Luna review's `I_c<=10` verdict and its coupled
total `I_a+I_c+I_d<=12<24` for `B(a)!=0`. This review adds the independent
Singular saturation computation, which the Luna review did not perform (it
accepted the checker's own sympy lex+gcd argument); no disagreement.

## Lean scope comparison

`../jc2-formal/JC2Formal/R29/TripleTwoOneExceptional.lean`
(head `f5ecf0e90300ba66ebdef8fe0d15dd5a231f524e`) matches the note's scope
closely and, on the emptiness step, *exceeds* it: it proves
`no_simultaneous_reduced_zero`, a fully kernel-checked `False` from
`P6=0 ∧ reducedG8Numerator=0 ∧ reducedG9Numerator=0 ∧ reducedG10Numerator=0`
under `LegalExceptional`, via the explicit `l8_l9_certificate_f`,
`l8_l9_certificate_yp`, `Q_certificate`, and `Bezout_certificate` ring
identities — a genuine formal proof, not merely recorded metadata. The
docstring correctly flags this as "only the exceptional double-zero chart,"
matching the note. No scope mismatch found.

## Exact scope

Fixed packet-13 `q=3, ell=0, r=2` cell, `[3,2,1]` partition, exceptional
double-zero (`C1=2h^3q`) chart only. Does not close `[3,2,1]` (the
simple-zero chart remains open), `[3,3]`, other partitions, other source
cells, `r>2`, `ell=1`, the immersed endpoint, or unrestricted JC2. The
24-unit polar budget remains a CONDITIONAL inherited assumption
(`R27_Q3_SMALLEST_POLAR_BUDGET`).
