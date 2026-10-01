# Whole-plane polynomial degree gap at an equal-pole center

1 October 2026. Independently reviewed repair, consumer UFC_SIGN. The original
author statement and its add-file patch are frozen in
`degree-gap-review-20261001/`; the fresh Luna review returns REPAIR. This is a
necessary polynomial-extension condition, with no UFC sign promotion.

**Claim.** Let E be a divisorial valuation with `v_E(x) = v_E(y) = -M`. In the x-chart `u = 1/x`, `v = y/x`, suppose its center is the closed point `(u,v) = (0,c)` with `c ≠ 0`. Put `ρ = v_E(v-c)` and assume `1 ≤ ρ < M`. If `P ∈ C[x,y]` has finite nonconstant restriction to E, then

`deg(P) ≥ M / gcd(M,ρ)`.

Among the homogeneous-degree contributions attaining the minimum valuation in
the chart expansion of P, at least two distinct degrees occur. Their degree
difference is a positive multiple of `ρ / gcd(M,ρ)`; the corresponding
root-order difference is a positive multiple of `M / gcd(M,ρ)`.

**Proof.** Write the homogeneous decomposition in this chart as

`P(x,y) = Σ_{d=0}^D x^d p_d(v)`, where `D = deg(P)` and `deg(p_d) ≤ d`.

For each nonzero `p_d`, let `m_d = ord_{v=c}(p_d)`, so `m_d ≤ d`. Since `v_E(v-c) = ρ`,

`v_E(x^d p_d(v)) = -dM + m_d ρ`.

For every `d > 0`, this is at most `-d(M-ρ) < 0`. Finite nonconstant restriction gives `v_E(P) = 0`, so the minimum among the contribution valuations is negative. It cannot be attained by a unique degree d, since then the sum would have negative valuation. Choose two degrees `d₁ > d₂ ≥ 0` attaining the minimum. Equality gives

`(d₁-d₂)M = (m_{d₁}-m_{d₂})ρ`.

Writing `g = gcd(M,ρ)`, it follows that `d₁-d₂` is a positive multiple of
`ρ/g` and `m_{d₁}-m_{d₂}` is a positive multiple of `M/g`. Since
`D ≥ d₁ ≥ m_{d₁} ≥ m_{d₁}-m_{d₂} ≥ M/g`, the claimed degree bound follows.

For the minimal strict profile `(M,ρ) = (3,1)`, this requires `deg(P) ≥ 3`.

**Counterexample to the original degree-difference assertion.** Put `z=y-x`
and use the birational chart

```text
x=w^(-3)(1+w^6 t), z=w^(-2)(1+w^6 t), y=x+z.
w=z/x, t=(w^3 x-1)/w^6.
```

The divisor `w=0` defines a normalized valuation of the original `C(x,y)`:
`w` is an actual rational uniformizer, and the residue field is `C(t)`.
In the original x-chart, `u=1/x=w^3/(1+w^6 t)` and `v=y/x=1+w`.
Thus `v_E(x)=v_E(y)=-3`, the center is `(u,v)=(0,1)`, and `ρ=1`.
The polynomial `P=(y-x)^3-x^2=t(1+w^6 t)^2` has finite nonconstant
residue `t`. Its homogeneous terms of degrees 3 and 2 both have valuation
`-6`, so their degree difference is 1, not a multiple of 3. The total-degree
bound is attained. No Keller mate is an assumption of this lemma or is
asserted for this polynomial.

The independent proof reconstruction is in
`degree-gap-review-20261001/independent-review.md`. Its exact oracle
`verify.py` checks the rational chart inverse, residue and minimizing terms,
as well as mutated polynomial-sign and chart-center controls. The oracle
checks this counterexample; the universal bound rests on the proof above.

**Scope.** This is a necessary condition from whole-plane polynomial extension alone. It gives no bound on further cancellations, on Q, or on the pole order q. It does not advance T1: it neither excludes nor realizes a source-valid strict-triangle profile, and supplies no `A_E ≥ 2M` or `q ≤ M` conclusion. The first unresolved falsifier remains an actual polynomial Keller pair and divisor realizing `(M,ρ,q) = (3,1,4)`, with `A_E = 5` and finite nonconstant `P|_E`. The formal differential germ in `result.md` is not such a source.
