# Other-divisor accounting for a distinguished D0 sign theorem

**Disposition: scoped no-go.** The reviewed D0 sign statements do not control every other finite-valued or polar divisor on the same actual source. They supply local/source-profile information, while the available global identities constrain only aggregates. The missing step is a source-specific estimate of the remaining boundary residual, including the vertical extension data.

## Same-source identities that retain the boundary

For one actual polynomial Keller pair and a smooth projective resolution (X\to\mathbb P^1_P) that is an isomorphism over (U=\mathbb A^2), the reviewed relative-canonical identity is
\[
\operatorname{div}(d_{X/P}Q)=\sum_{D\in\mathcal F_P} k_DD-\sum_{E\in\mathcal H_P}(q_E+1)E+\sum_Vc_VV.
\]
Here every horizontal finite-valued divisor (D), every horizontal (Q)-pole (E), and every vertical boundary curve (V) remains in the total-surface divisor. For each geometric generic-fibre component (C_i), restriction gives its pointwise canonical-divisor/Picard identity. Taking degrees gives only
\[
\sum_{D\in\mathcal F_P} d_P(D)k_D
=\sum_{E\in\mathcal H_P}(q_E+1)d_P(E)+2\sum_i(g_i-1).
\]
The finite-ramification adapter independently verifies that each finite-valued (D) contributes (d_P(D)k_D), with (k_D\ge0); it does not bound an individual (k_D) from restriction degrees. Thus a sign theorem for a marked divisor fixes only its own local valuation/coefficient (the finite-valued term if it lies in (\mathcal F_P), or the polar term if it lies in (\mathcal H_P)). The aggregate permits the other finite-valued terms and polar orders/degrees to carry the remaining budget; no reviewed theorem forces them to vanish or have a compensating sign.

The same source also satisfies the target-pole degree balance \(\mu=\sum_E q_Ed_P(E)\), with every pole retained and with (d_P(E)\) not forced to one by surface noncriticality. This scalar equation does not determine the individual poles or link them to every finite-valued coefficient.

On a special fibre (F_p=\sum_A A+\sum_{V\in\mathcal V_p}m_VV\), the full intersection equation for each component (C\subset F_p) is
\[
\sum_Dk_D(D\cdot C)-\sum_E(q_E+1)(E\cdot C)+\sum_{V\in\mathcal V_p}c_V(V\cdot C)=2p_a(C)-2-C^2.
\]
The branchwise contact split and affine-component RH identity add actual-source constraints, but the multiplicity-weighted sum cancels all vertical terms and returns generic RH-P. No reviewed source-uniform bound is known for the remaining residual involving other horizontal (D,E), (c_V), and their fibre incidences. This is the precise missing accounting needed to turn a D0 sign theorem into control of the full source boundary.

## Scope of the controls

The rational full-J families and formal valuation/scalar tuple are countercontrols to deductions from the displayed local, generic-fibre, or scalar identities alone. Reviews explicitly do not claim these controls are polynomial Keller sources or simultaneous global realizations. Conversely, the reviewed actual-source identities do not realize arbitrary formal coefficients or prove that a positive-gradient source exists. The conclusion is only that D0 sign information does not, by itself, control every other divisor; a source-level residual estimate using polynomial extension and the complete special-fibre boundary is still missing.

## Evidence inspected

- `research/coord-20260924/queue/ufc/finite-ramification-adapter/result.md` and `review-luna-max/review.md` (local (e-1=k_D), complete same-source RH-P budget; no actual-source individual bound).
- `research/coord-20260924/queue/ufc/strong-dicritical-budget/result.md` and `review-luna-max/review.md` (full horizontal/vertical relative divisor; generic restriction loses (c_V); rational control is outside the polynomial-source class).
- `research/coord-20260924/queue/ufc/vertical-specialization/result.md` and `review-luna-low/review.md` (complete component equations, contact split, RH-p; no source-global residual bound).
- `research/coord-20260924/strategy-execution/G10b-boundary-gradient-adapter/result.md` and `review-luna/review.md` (actual-source necessary profile survives; derivative-intersection and Le–Weber arguments do not exclude it).
- `research/coord-20260924/strategy-execution/G10d-actual-source-boundary/result.md` and `review-luna/review.md`, plus G10c `result-v3.md` and `review-luna-v3/review.md` (polar restriction degrees remain free; formal scalar assignment is not a global realization).
- `research/coord-20260924/UFC-cross-component-gluing/result.md` and `review-luna-low/review.md` (formal valuation/scalar no-go only; completion divisors are not automatically actual normalizer primes).

`docs/repo-atlas.md` is absent in this checkout. No shared state was changed.
