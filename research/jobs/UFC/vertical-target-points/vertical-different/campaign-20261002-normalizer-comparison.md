# Vertical point-centre coefficient versus the full-normalizer cap

## Result

For one actual polynomial Keller pair and a complete smooth common model, the
full-normalizer inequality `k_D <= mu-1` applies to a finite-valued horizontal
prime `D` whose image is a target curve. It does not apply to a vertical prime
`V` mapping to a target point `(p,q)`: its valuation is centered over a
codimension-two point of the finite target, rather than over the generic point
of a target-curve DVR. Its local formula is instead

`c_V = ord_V(dP wedge dQ) = m+n-1+epsilon_fin`,

where `m=ord_V(P-p)`, `n=ord_V(Q-q)`, and `epsilon_fin>=0`. None of these
point-centred orders is the ramification index `e_D` used in `k_D=e_D-1`.

A conditional refinement calculation makes the distinction source-valid and
quantitative. Suppose the actual source admits a vertical boundary component
`V` over `(p,q)`. Choose a smooth point `z` on `V` away from every other
boundary component and away from zeros of the leading coefficients of `P-p`
and `Q-q` along `V`. Blow up `z`, and call the exceptional curve `V'`. This
is a boundary-only blowup, so the original affine source and Keller pair,
the function-field degree `mu`, the full finite normalizer, and all existing
horizontal ramification indices remain unchanged. The new divisor still maps
to `(p,q)`, and

`ord_V'(P-p)=m`, `ord_V'(Q-q)=n`, `c_V'=c_V+1`,
`epsilon_fin(V')=epsilon_fin(V)+1`.

Indeed, the pullback of a local generator of the canonical bundle gains one
exceptional factor under a point blowup. At the chosen generic-on-`V`
location, the leading units of `P-p` and `Q-q` stay units, so their orders do
not change. The new exceptional is not a height-one prime of the finite
normalizer: its center there is still the closed point over `(p,q)`.

The complete-neighbor equation also remains exact. In this chosen chart `V'`
meets only the strict transform of `V`; both have fibre multiplicity `m`,
`V'` is rational, and no horizontal divisor meets `V'`. Thus
`H_V'=0`, `R_V'=c_V`, `Theta_V'=m`, and

`m (H_V'+R_V'-2p_a(V')+2) = m(c_V+2)
                              = (1+c_V') Theta_V'`.

The adjacent coefficient `c_V` is essential: deleting this neighbor would
replace the complete residual `c_V+2` by `2`. The point blowup therefore
raises the new point-centred coefficient and its complete residual together;
it does not yield a marked-branch sign or permit any neighbor to be discarded.

## Quantified comparison and limit

Before the blowup, the new exceptional term is absent and the existing
horizontal cap is `k_D<=mu-1`. After it, the same cap and `mu` hold, while
the newly introduced point-centred coefficient is `c_V+1`; iterating at
fresh smooth points on the newest vertical curve gives `c_V+r` after `r`
blowups, with the complete neighboring residual `c_V+r+1` on the newest
curve. This is a model-dependent unboundedness statement **conditional on an
actual source already having such a finite-point vertical boundary curve**.
It does not assert existence of that source or such a curve. It shows that no
resolution-uniform bound on these coefficients can follow from `mu` and the
horizontal full-normalizer indices alone.

This comparison supplies no bound on a fixed minimal or otherwise specified
model, no sign for an individual marked `Gamma_A` branch, and no positive
gradient-ideal source. The first unsupported bridge remains a source theorem
that controls the point-centred excess and its full adjacent residual on a
specified invariant model, or a branch-labelled transfer to the target-polar
marked sign. The finite-point incidence equation signs only the complete
residual.

## Relation to existing evidence

This is a conditional finite-target-point counterpart to the existing
identity-source blowup-chain control at `(p,infinity)` in
`research/coord-20260924/queue/ufc/vertical-divisor-incidence/result.md`.
That control already shows model-dependent growth at infinity. The present
calculation compares the point-centred coefficient directly with the
full-normalizer horizontal cap and keeps the new adjacent vertical coefficient
in the finite-point equation. No UFC_SIGN exclusion or realization is claimed.
