# Independent audit: UFC finite-valued dicritical ramification adapter

**Verdict: PASS WITH SCOPE.** The local index identity, the complete RH-P substitution, and the rational full-J family are sound with the source distinctions stated below. No actual polynomial Keller source is excluded or realized.

## Frozen input and reconstruction

- Base/source commit `c059980ccebd4c56385a883ba0ee5628e7b0a032` exists and equals the review checkout HEAD.
- Candidate result, patch, and freeze hashes match the requested values: `fc855fc1…a611be7`, `81335491…e6396`, and `60224ea8…269f4`.
- The candidate patch is a single new-file patch; its target is absent at the pinned base. Applying it in an isolated reconstruction directory reproduced `result.md` byte for byte with SHA-256 `fc855fc1…a611be7`.
- All seven candidate-frozen input hashes match. The proof graph hash also matches at the pinned base. The direct input manifests for the prior RH-P packet and G10b packet were checked recursively; all listed hashes match.
- Reviewer input hashes and reconstruction checks are recorded in [freeze.json](/home/ert/proj/jc2/research/coord-20260924/queue/ufc/finite-ramification-adapter/review-luna-max/freeze.json).

## 1. Local adapter on an actual polynomial Keller source

At the generic point of a boundary divisor `D`, the smooth model is regular and `D` is smooth. If `P|D` is nonconstant and `Q` is finite at its generic point, both are regular there. Writing `D=(s=0)` gives `dP∧dQ=(P_s Q_t−P_t Q_s) ds∧dt=s^{k_D}u ds∧dt` with `u` a unit. This also proves `k_D≥0`.

Over characteristic zero, a generic value of `P|D` avoids its finite branch values, crossings, and points where the chosen parameters fail. It has exactly `d_P(D)` distinct points, and `P_t` is a unit at each. The fiber is locally parameterized by `s`, so

`dQ/ds = −(P_s Q_t−P_t Q_s)/P_t`

has order exactly `k_D`. Since `Q` is regular and finite there, `Q−Q(b)` has order `k_D+1`; thus the ramification index is `e_{i,b}=k_D+1`. At a generic fiber point the fiber is smooth, so it lies on one component. Coincident Q-values at different points do not merge their contributions. The claim is correctly limited to generic P-values; no claim is made at special branch values.

## 2. Complete RH-P identity

Each finite-valued generic-fiber boundary point comes from exactly one divisor in `F_P`, and each such `D` contributes `d_P(D)` points. Summing the local identity therefore gives `Σ_D d_P(D) k_D = Σ_{b∈B_fin}(e_b−1)`. The reviewed RH-P relation is

`Σ_{b∈B_fin}(e_b−1) = μ + r∞ + 2Σ_i(g_i−1)`,

with `μ=Σ_{E∈H_P}q_E d_P(E)` and `r∞=Σ_{E∈H_P}d_P(E)`. Substitution gives equation (2), retaining every component genus and every polar restriction degree. No divisors or components are merged.

For a positive G10b gap, `q_E>M_E≥1`, hence integer `q_E≥2`, and that E contributes at least `3d_P(E)` to the displayed polar sum. With one rational component and one such polar divisor, equation (2) gives a finite sum at least `3d_P(E)−2>0`. Other genera and components remain in the exact formula. This yields no individual bound on `k_D` from `(d_P(D),d_Q(D))`.

## 3. Rational full-J control

The inverse chart is `s=y`, `t=(xy−1)/y^(k+1)`. Direct differentiation gives `dx∧dy=s^k dt∧ds=dP∧dQ`, so the rational pair has full Jacobian on `y≠0`. On `D0=(s=0)`, `P=t` and `Q=t^3`, hence `(d_P,d_Q)=(1,3)` and `ord_D0(dx∧dy)=k`. The geometric generic fiber is one `P1_s`; its Q-map is `s↦λ^3+s^(k+1)/(k+1)`, with degree `k+1` and finite index `k+1` at `s=0`.

At `E∞=(s=∞)`, `P=t` restricts with degree one and is a submersion in coordinates `(1/s,t)`. The full generic-fiber Q-pole set is this one point, of order `q_E=k+1`. There `-v(x)=k` and `-v(y)=1`, so `M=k` and `q_E−M=1`. In the original x,y coordinates, `P_x=y^(−k)` and `P_y=−kxy^(−k−1)+(k+1)y^(−k−2)=s^(−k−2)−kt s^(−1)`, giving gradient-ideal order `min(k,1)=1`.

Since `C(x,y)=C(s,t)` and `C(P,Q)=C(t,s^(k+1))`, the field degree is `μ=k+1`; the generic fiber has genus zero and `r∞=1`. RH-P is exactly `k=(k+1)+1−2`. Thus the finite index grows without bound while the stated finite restriction degrees, positive gap one, and noncriticality of this polar restriction stay fixed.

Precision: the finite branch is a boundary valuation over the projective point `[1:0:0]` in the x,y plane, above the corner in the closure of `y=0`; it is not the generic point of the affine line `y=0`. The packet's phrase “lies on the missing line y=0” is shorthand that could be made more precise. This does not change the calculation or the control's scope.

## Scope, conditional suffix, and reopening

The family has poles along `y=0` as rational functions of x,y, so it is not a polynomial map on all of `A2`. It also does not realize the distinct strongly non-equisingular common dicritical in the actual G10b survivor. It refutes only a bound inferred from the displayed local/full-J and RH data together with the fixed finite restriction degrees, positive gap one, and noncriticality of this one polar restriction.

The valid conditional suffix is the local identity and complete same-source budget for an actual polynomial Keller pair. To exclude a positive-gradient source, an additional source-level theorem must use polynomiality and the separate strong common dicritical to bound or contradict the complete finite-valued sum in equation (2), while retaining all `D`, component genera, and polar degrees. Reopen on such a same-source argument; do not transfer the rational family to the polynomial-source class. No G09 sign exclusion or JC2 conclusion follows here.

**First invalid bridge:** none in the mathematical claims as scoped. The source-level bridge just described remains open. No graph or PLAN edits were made.
