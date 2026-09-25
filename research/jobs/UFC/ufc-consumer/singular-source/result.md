# Singular normalizer transport: scoped no-go

25 September 2026. **NARROWED / source-level carrier obstruction; UFC_CONSUMPTION remains open.**

## Claim and surviving transport

Let F = (P,Q): A²(x,y) → A² be an actual polynomial Keller pair, with dP ∧ dQ = Ω = dx ∧ dy. Let X = Spec(A) be the full finite normalizer of C[P,Q] in C(x,y), and resolve its source completion by a proper birational map ρ: W → X that is the identity on the original U = A².

On any target-polar divisor E in H_P on a common resolved source model, retain its actual volume-form coefficient k_E = ord_E(Ω), q_E = −v_E(Q) > 0, and m_E = −v_E(t) for t = ax + by. The reviewed source identity is

```text
k_E + m_E + 1 = m_E − q_E
q_E − m_E = v_E((P_x,P_y))
```

The proposed sign m_E ≥ q_E is therefore exactly the nonpositive gradient-ideal-order claim; it cannot be obtained by changing models. Symmetrically, on H_Q,

```text
k_E + m_E + 1 = m_E − p_E = v_E((Q_x,Q_y)).
```

These identities retain the actual Jacobian and volume coefficient. They do not by themselves constrain a divisor of W lying over a singular point of X.

## Carrier obstruction at singular points

The full-normalizer resolution has ρ⁻¹(U) = U. A prime divisor of W either dominates an actual height-one prime of X minus U, or is contracted by ρ to a point, including a singular point. Only the former is a height-one prime in the normalizer's Krull intersection. A contracted divisor still has a genuine coefficient ord_C(ρ*Ω); that coefficient cannot be dropped from differential or intersection calculations, but C cannot be appended as a normalizer-membership test.

In particular, G09's target-polar set is defined by nonconstant P|E and a pole of Q|E. A resolution divisor over a point of X need not have either property. If it does have both, the sign inequality applies conditionally to that valuation, but it still does not turn it into an actual prime of X or give an additional global membership equation. The reviewed identity-pair control already falsifies the rule “every completion DVR tests membership”: for P = x, Q = y, the normalizer is A² with no missing primes, yet a completion divisor at z = ∞ has v(z) = −1.

## Coefficients that remain in the global accounting

On a smooth model resolving the P-pencil, the full relative-canonical identity is

```text
div(d_{W/P} Q) = Σ_D k_D D − Σ_E (q_E + 1) E + Σ_V c_V V.
```

Here D ranges over every finite-valued horizontal boundary divisor, E over every horizontal Q-pole, and V over every vertical boundary component. A singular-normalizer resolution may introduce further exceptional curves; their actual Ω-orders and induced relative coefficients must be retained on the chosen common refinement. The sign m_E − q_E ≥ 0 controls only its marked polar valuation. It supplies no bound on the other k_D values or on the c_V values.

At a finite target point, the reviewed local coefficient formula gives c_V = m + n − 1 + ε_fin ≥ 1. At a point over target infinity it gives c_V = m − n − 1 + ε_inf, with no fixed sign. The complete fibre equation signs only the full residual containing every horizontal term and neighboring vertical coefficient; its multiplicity-weighted sum cancels the vertical terms and returns generic RH-P. Thus transporting the sign through ρ does not close the residual or yield a contradiction.

## Exact first gap and disposition

The missing bridge is a source theorem that relates the signed orders on all target-polar completion divisors to the actual height-one primes of the singular finite normalizer while controlling every exceptional Ω-coefficient and every vertical c_V on one common model. The Krull-intersection identity, the G09/G10 sign relation, and the reviewed relative-canonical/special-fibre identities do not supply that bridge. In particular, neither the formal normalizer tuple nor the rational full-J controls are actual polynomial Keller sources.

**Scoped no-go:** the proposed sign result transports as a conditional valuation inequality with its actual Jacobian coefficient, but singular-normalizer resolution alone does not turn it into the completed UFC contradiction. No G09 sign theorem, actual-source counterexample, or JC2 conclusion is proved here. No shared status or authoritative file was changed.

## Evidence read

- `docs/full-normalization-ruling.md`: proper birational resolution, unchanged U, and the rule that exceptional fibers over singular normalizer points are contracted.
- `research/coord-20260924/strategy-execution/G10-actual-source-polar-sign/result.md` and `review-luna/review.md`: reviewed gradient-ideal reformulation and actual-source scope.
- `research/coord-20260924/UFC-cross-component-gluing/result.md` and `review-luna-low/review.md`: reviewed Krull-intersection carrier distinction and identity control.
- `research/coord-20260924/queue/ufc/vertical-divisor-incidence/result.md`: local vertical coefficients and complete incidence equations.
- `research/coord-20260924/queue/ufc/vertical-specialization/result.md` and `review-luna-low/review.md`: complete relative-canonical identity, branch contacts, and vertical cancellation.

`docs/repo-atlas.md` is absent in this checkout, as reported in the task. No broad search was made for it.
