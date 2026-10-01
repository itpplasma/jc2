# Whole-plane polynomial degree gap at an equal-pole center

**Claim.** Let E be a divisorial valuation with `v_E(x) = v_E(y) = -M`. In the x-chart `u = 1/x`, `v = y/x`, suppose its center is the closed point `(u,v) = (0,c)` with `c ≠ 0`. Put `ρ = v_E(v-c)` and assume `1 ≤ ρ < M`. If `P ∈ C[x,y]` has finite nonconstant restriction to E, then

`deg(P) ≥ M / gcd(M,ρ)`.

Among the homogeneous-degree contributions attaining the minimum valuation in the chart expansion of P, at least two distinct degrees occur, and their difference is a positive multiple of `M / gcd(M,ρ)`.

**Proof.** Write the homogeneous decomposition in this chart as

`P(x,y) = Σ_{d=0}^D x^d p_d(v)`, where `D = deg(P)` and `deg(p_d) ≤ d`.

For each nonzero `p_d`, let `m_d = ord_{v=c}(p_d)`, so `m_d ≤ d`. Since `v_E(v-c) = ρ`,

`v_E(x^d p_d(v)) = -dM + m_d ρ`.

For every `d > 0`, this is at most `-d(M-ρ) < 0`. Finite nonconstant restriction gives `v_E(P) = 0`, so the minimum among the contribution valuations is negative. It cannot be attained by a unique degree d, since then the sum would have negative valuation. Choose two degrees `d₁ > d₂ ≥ 0` attaining the minimum. Equality gives

`(d₁-d₂)M = (m_{d₁}-m_{d₂})ρ`.

Writing `g = gcd(M,ρ)`, it follows that `d₁-d₂` is a positive multiple of `M/g`. Therefore `D ≥ d₁ ≥ M/g`, as claimed.

For the minimal strict profile `(M,ρ) = (3,1)`, this requires `deg(P) ≥ 3`.

**Scope.** This is a necessary condition from whole-plane polynomial extension alone. It gives no bound on further cancellations, on Q, or on the pole order q. It does not advance T1: it neither excludes nor realizes a source-valid strict-triangle profile, and supplies no `A_E ≥ 2M` or `q ≤ M` conclusion. The first unresolved falsifier remains an actual polynomial Keller pair and divisor realizing `(M,ρ,q) = (3,1,4)`, with `A_E = 5` and finite nonconstant `P|_E`. The formal differential germ in `result.md` is not such a source.
