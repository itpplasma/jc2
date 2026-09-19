# Cross-model independent review — R30_Q3_TWO_TWO_TWO_ONE_ZERO_GENUS_DELTA

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r30-general-polar-rules/16-q3-two-two-two-one-zero-genus-delta.md
  sha256: 231f89eaba030bec2364eca18380bd09d87af52d59b7195403a33fb8fc955d6e
research/r30-general-polar-rules/check_q3_two-two-two_one_zero_genus_delta.py
  sha256: 9112f18585612a380c6aa2f19bc7076f9796d25f64008b7c97ae6b9b409e8521
```

Both match the Luna review's frozen digests exactly; no drift.

## Replay

`timeout 300 python3 research/r30-general-polar-rules/check_q3_two-two-two_one_zero_genus_delta.py`
→ **PASS**, transcript matches the recorded one.

## Independent derivation (`review_20260919_sonnet_one_zero_genus_delta.py`)

This node mixes checked algebra (bidegree, corner Taylor coefficients,
horizontal-component pivots) with unformalized but standard singularity
theory (arithmetic-genus/delta additivity, cusp/tacnode delta invariants,
parametrized Morse splitting). I re-derived both halves independently:

- **Part A** (algebra): rebuilt the corner computation at 3 concrete random
  rational packet instances using `u -> 1/V` substitution and `sp.cancel`
  rather than the checker's `sp.Poly(...).as_expr()` route, and computed
  `H_VV(0,0)` and the `X`-valuation of `H_V` via direct bivariate
  differentiation rather than the checker's coefficient-list method.
  **PASS 3/3**: `H(X,X^2) = X^12(-K+lambda*X+(a1+c0)X^2+b0*X^3+a0*X^4)`,
  `H_VV(0,0)=2`, `ord_X(H_V) >= 8` all confirmed.
- **Part B** (singularity theory, done from first principles, not via the
  checker's semigroup loop): (i) the cusp `Y^2=X^13` has `delta=6` by the
  Sylvester-Frobenius genus formula `(p-1)(q-1)/2` for coprime semigroup
  generators `(2,13)`, cross-checked by brute-force gap enumeration; (ii)
  the tacnode-type `Y^2=X^12` is **reducible** (`(Y-X^6)(Y+X^6)`, two smooth
  branches) and its delta equals the branch intersection number
  `ord_X(2X^6)=6`, not a semigroup genus (since `gcd(2,12)=2`) — I confirm
  the note's claim `delta_infinity=6` is correct in *both* cases, but for a
  different reason in each case, which the note states correctly ("In both
  cases delta_infinity=6") without conflating the two mechanisms; (iii) the
  final numeric contradiction `floor(22/2)=11 > 15+2-1-6=10` is confirmed.

I also independently re-derived the normalization/genus-additivity formula
used in (12) from the exact sequence `0 -> O_C -> pi_* O_C~ -> torsion -> 0`
on the normalization `pi: C~ -> C` of a reduced curve with `R` components of
geometric genera `g_i`: `p_a(C) = sum_i g_i + sum_p delta_p - (R-1)`. Since
`g_i >= 0`, this gives `sum_p delta_p <= p_a + (R-1)`, and splitting off the
corner term reproduces exactly (12) with `R<=2`. This is the standard
formula (e.g. Fulton, *Algebraic Curves*, or Hartshorne V.3.9-style
genus-degree bookkeeping); I did not find a misapplication.

One item I checked carefully because it is the crux of the whole argument:
the note asserts `delta_alpha = floor(I_alpha/2)` (as `>=`) via a "parameter
Morse splitting" argument, i.e. that the local fiber near `(s,u)=(0,alpha)`
is analytically equivalent to `Y^2+s^{I_alpha}*unit=0` because
`Psi_uu(0,alpha)=A0''(alpha)=2*W'(alpha)^2` is a nonvanishing unit. This is
the standard holomorphic Morse lemma with a parameter (splitting lemma):
since the Hessian in the `u`-direction is a unit at `s=0`, a formal/analytic
change of coordinates `u -> Y(u,s)` with `Y(alpha,0)=0`, `dY/du(alpha,0)!=0`
absorbs all higher-`u` terms into `Y^2`, leaving exactly the displayed
`s^{I_alpha}` residual (this is legitimate because the graph
`u=alpha+t(s)` is by construction the unique critical point of
`Psi(s,-)` near `u=alpha` for each fixed small `s`, so `Psi-K s^4`
restricted along a transversal slice reduces to a function of `Y` and `s`
with an isolated `A_{I_alpha-1}`-type singularity at the origin). I accept
this step; it is standard but not further checked here beyond confirming
its numerical output (`delta=floor(I/2)`) against Parts B(i)-(ii) above.

## Verdict: PASS

Full agreement with the Luna review, including the one repair Luna records
(adding explicit nonzero-factor assertions for root separation and the
exactly-one-zero patterns — confirmed present in the frozen checker I
replayed). No additional gap found. I explicitly checked for the case-split
completeness item flagged in the task brief: "one simple or one double zero"
is the full one-zero case list (a nonzero quadratic zero at a given point is
either simple or double — there is no third option), and both are covered
in section 4 with correct, distinct horizontal-component pivots
(`B0'(alpha)` vs. `D0'(alpha)=-b2`).

Exact scope confirmed unchanged: conditional on packet-13 reconstruction,
affine submersion, and the fixed 24-unit budget; excludes only the
exactly-one-zero simple/double strata. Two-zero strata, other
partitions/passports, and JC2 remain explicitly open.

## Lean scope comparison

`JC2Formal/R30/Q3TwoTwoTwoOneZeroGenusDelta.lean` (`zero_contact_ge_22`,
`zero_delta_ge_11`, `exactly_one_zero_impossible`) is explicitly an
**arithmetic consumer only**: the compactification, normalization,
contact-to-delta implication, and component-cap facts are all supplied as
hypotheses (`h_balance`, `h_components`, `h_contact_to_delta`,
`h_deltaZero_le`), not derived from a formalized genus/delta theory. This
matches the module's own docstring and the recorded
`independent_formal_review_status`. No scope inflation: the Lean file makes
a strictly narrower claim than the research note (pure arithmetic
consequence of numbers the note derives geometrically).
