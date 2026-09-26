# Euler strata pilot: independent exact replay

**Outcome: scoped confirmation.** The exact source-chart membership and Fisher
adapter identities replay successfully, and the sextic necessary-field rows
pass an independent exact coefficient audit. This confirms the necessary field
classification only; it does not realize a polynomial pair in the source
intersection or establish chart admission.

## Frozen input and review boundary

The capsule input is `research/coord-20260926/replenishment/euler-jumpstart.md`
(base `6c78d41fec19846178566350a911677c1221e6e6`). Its independent review is
`research/jobs/W16/sextic-global-euler/field-classification-review/result.md`
(`PASS WITH SCOPE`, reviewed at `aa6cc7cd65e00568413750542a7ab5ff5b660eee`).
The normalized Fisher field is separately reviewed in
`research/jobs/W16/sextic-global-euler/normalized-polynomial-eigenpair/result.md`
(`PASS`). These reviews retain the source-transfer and pair-realization gaps.

## Exact oracles

`oracle.py` recomputes both selected-chart tests `u^3 U` and `Z`, divergence,
and the extra source-row condition for `m=4,6`; it deliberately changes a
leading b coefficient and the source constant to confirm the Laurent-pole
filters reject them. It recomputes all six sextic coefficients in (8), checks
N0's incompatible products, the N1 resultant, and all six N2 rows on the
claimed family. Spectral divisibility controls cover N0/N1/N2; on-fibre
controls cover both V0 weights and the NA no-equilibrium stratum, with the
excluded equilibrium line kept separate.

The Fisher replay differentiates the exact rational adapter `r,p,q`, checks
its Jacobian and the polynomial `H6` eigenidentity, and rejects three deliberate
Darboux mutations (wrong additive constant, changed quadratic coefficient,
and wrong H6 coefficient). The normalized weights obey
`(3h-2k)(2h-3k)=0`; positive coprime integers therefore give exactly
`{h,k}={2,3}`. The previously reviewed all-degree argument then excludes a
nonzero-Jacobian pair in that normalized field.

Run: `sage -python research/jobs/W16/global-mechanism-surveys/euler-strata-pilot/oracle.py`
Result: **PASS, 45 exact checks** (`oracle.json`). The system `python3` lacks
SymPy; Sage's Python supplied the same exact SymPy operations. No parameter
scan or eigenfunction degree cutoff was used.

## Remaining discriminator

There is no remaining discriminator inside the reviewed sextic necessary-field
classification or normalized Fisher obstruction. The non-claim remains the
actual same-source pair/source-intersection transfer; this capsule does not
close that bridge or infer universal chart admission.
