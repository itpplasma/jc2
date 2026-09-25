# Controller integration: W16 strategy round

Date: 25 September 2026. The unrestricted JC2 target, W16 integrality, and W16 scope assembly remain open. This note updates the author-time snapshot in `strategy.md` using the later independent reviews and execution results. It records evidence; it promotes no JC2 parent.

## Reviewed child results

| Packet | Verdict and exact contribution | Still open |
|---|---|---|
| [Common source frame](children/shared-linear-frame/result.md) | **PASS WITH SCOPE.** For any finite set of actual missing primes, one generic linear source coordinate can have a pole at every prime. The admitted charts fit one common Kummer-field normalization, including the stated quotient-point local maps. | This is an existential source re-expression, not an automorphism stabilizing literal `R`; it gives no target-ring integrality, arbitrary preselected-frame coefficients, or selected-cell condition. |
| [Two-frame Kummer cover](children/kummer-common-cover/result.md) | **PASS WITH SCOPE.** On the common principal open, nonassociated coordinate divisors give one connected normal cover of degree `q_i*q_j`; associated divisors give `gcd(q_i,q_j)` components of degree `lcm(q_i,q_j)`. The transverse completion claim is separately scoped. | It does not settle tangencies or the omitted divisors of the normalizer. It is not a local integrality producer. |
| [Pair-stabilizer descent](children/pair-stabilizer/result.md) | **PASS.** The kernel of `Stab_Aut(S)(R) -> Aut(R)` is trivial for an actual plane Keller pair. | The selected involution is useful only if the separate, unproved premise `phi_m(R)=R` holds. No fibration preservation or selected actual pair follows. |
| [Retained-pole module no-go](children/derivation-finiteness/result.md) | **PASS WITH SCOPE.** One exact-J derivation is transverse to the retained divisor; its iterates on `1/x` have unbounded pole order. Therefore no finite `R`-module containing `1/x` can be stable under both exact-J derivations. | This retires that precise module proposal only. It proves neither integrality nor nonintegrality and leaves other finite objects/operators open. |

The corresponding independent Luna reviews are linked from each result and recorded in `docs/proof-graph.yaml`. The graph status is scoped; none of these packets closes W16.

## Fixed-profile calculation and figures

The fixed profile is `d=2`, `R=s^3(s-1)`, `p=4`, `q=6`, `delta=3`, `D=6`. Literal membership reduces the lower source coefficients to `22+51=73` free parameters. A separate Luna subagent replayed the parameterization by deriving the negative-power equations independently and checking direct source substitution; it confirmed the `10` and `21` equation ranks, pivot blocks, and the polynomial chart image. This was an exact replay, not a separate proof review or a result about the Jacobian locus. The complete power identity and all nonzero-Jacobian equations on those parameters are still being attacked in `strict-delayed/nonpower-rigidity`.

The five figures in `figures/` deliberately retain dense labels and full-resolution data. Their color and grayscale PNG outputs were opened and inspected; the dependency plot is 13,240 by 3,493 pixels, while the other color plots range from 5,872 by 2,409 to 7,147 by 4,962 pixels. The vector PDF/SVG versions remain available for zoom. The plots help locate coefficient compatibility and chart-admission bottlenecks, but finite profiles, visual patterns, and research arrows are not universal theorems or Boolean proof dependencies.

## Strategy and queue changes

1. Continue the complete nonzero-J system on the fixed 73-parameter profile. Do not repeat literal-membership derivation, fixed-prefix checks, or zero-J-only controls as if they closed the remaining equations.
2. Treat common-frame admission and omitted-point Kummer maps as covered only at the reviewed scope. The next W16 obstruction must produce literal-ring integrality from an actual source or exclude all admitted charts using complete same-source data.
3. Retire only the proposed finite reciprocal module stable under both exact-J derivations. Any replacement must specify a different finite object and justify its existence without losing the retained-pole filtration.
4. Continue distinct high-value tasks selected by the live queue: the complete UFC contact/sign budget, source-automorphism termination on `h=y^N`, and the formal uncovered-source contract audit. These do not duplicate the fixed-profile elimination.

The corresponding authoritative changes are in `docs/queue/w16.yaml` and `docs/proof-graph.yaml`. The author strategy is retained as the 25 September snapshot; this integration note records later evidence without rewriting its provenance.

## Reproduction and scope

Run `python3 exact_trials.py`, `python3 membership_parameterization.py`, and `python3 render_figures.py` from this directory. The membership replay is also described in `exact-methods.md`. These reproduce finite exact calculations and figures, not the unsolved nonzero-J elimination. External paper text, bytecode, and the captured shared-worktree patch are not part of the committed research capsule; source identities and mathematical claims remain cited in the repository literature records.
