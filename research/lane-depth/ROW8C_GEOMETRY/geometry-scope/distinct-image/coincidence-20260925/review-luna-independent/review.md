# Independent review: coincident-image continuation

25 September 2026. Reviewer: fresh independent Luna lineage.

## Verdict and scope

**PASS WITH SCOPE.** The separate generic-degree and norm-valuation formulas
are correct. Under the stated actual-source hypotheses, a finite smooth
transverse point of `Γ ∩ Γ₃` produces two actual retained-prime marks and
forces `μ ≥ 7`. The local adapter keeps the two points over the coincident
image distinct and does not identify the primes over `Γ₃`.

The packet does **not** prove such a finite crossing exists. Its explicit
affine-disjoint curve control shows that the coefficient equations alone
permit all intersection at infinity. Therefore this is not an exclusion of
the coincident-image branch, `μ = 6`, row 8c, or JC2.

## Frozen-input audit

The packet's base commit `784e9df58475816e482952e86088ec9897f1a29b` exists.
I checked all 27 entries of the author's `freeze.json` against their stated
origins: Git-origin inputs were read with `git show` at the exact pinned SHA;
the two parent-packet inputs marked as untracked were checked by their exact
worktree bytes. All 27 hashes match. The candidate, independent norm check,
and candidate patch also match their declared SHA-256 values. The patch adds
exactly those two candidate files.

The checkout had advanced to `2660a0a3` during review. That integration changed
only the m9 root-support graph/queue entry; it does not replace any pinned
mathematical input. This review is against the frozen base and input manifest,
not an implicit update to that evidence.

## Degree versus norm valuations

For the integral closure of the target DVR over `Γ`,
\[
\mathfrak m\mathcal O_L=\prod_C\mathfrak p_C^{\epsilon_C},
\qquad \delta_C=[\kappa(C):\kappa(\Gamma)].
\]
As a finite torsion-free module over a DVR, `O_L` has rank `μ = [L:K]`, and
its quotient modulo `m` has length `Σ_C ε_C δ_C = μ`. For `z = xy`, the
fractional principal ideal has exponents `a_C = ord_C(z)`. Taking ideal
norms gives
\[
\operatorname{ord}_\Gamma N_{L/K}(z)=\sum_C\delta_Ca_C,
\]
with residue degree only. Thus `M₀,M₁`, each having `(ε,δ,a)=(3,1,1)`,
contribute 3 each to the degree sum and 1 each to the signed norm sum. The
quadratic and `t=s³, z=s` controls correctly falsify an erroneous extra
factor of `ε_C` in the norm formula. The remaining signed `a_C` can have
either sign, so the displayed `+2` does not give a lower bound for the norm
valuation.

The same identities apply separately over `Γ₃`; its prime set is not
identified with the set over `Γ` by the coincident equations.

## Finite transverse-crossing adapter

At a smooth point `q ∈ Γ ∩ Γ₃`, the finite degree-one map `M_i → Γ` has a
unique point `p_i(q)`. The points `p₀(q)` and `p₁(q)` are distinct: in the
reviewed source chart `U_i ⊂ Y`, `U_i minus X = M_i`. If a distinct missing prime
met `U_i`, its intersection with this open set would be a nonempty open
subset of that irreducible curve, contained in `M_i`; its closure would force
that prime to equal `M_i`. This justifies the source separation used here;
equality of target images alone would not.

Transversality and the degree-one restriction imply that
`f₃ ∘ π|_{M_i}` has a simple zero at `p_i(q)`. Restricting its effective
divisor to `M_i` gives a sum of positive integral local intersection
contributions equal to 1. Hence there is exactly one component `B_{i,q}`,
with coefficient `ε_{B_{i,q}}=1` and `I_{p_i}(B_{i,q},M_i)=1`. It maps onto
`Γ₃`. Its generic point is outside `M_i` in `U_i`, hence belongs to `X`:
this is a retained prime.

The local coordinates are legitimate: `M_i=(t=0)`,
`B_{i,q}=(v=0)` with `v=f₃∘π`, and the simple intersection makes `(t,v)` a
source coordinate system. Transversality makes `(f₃,g)` a target coordinate
system. Since `dx∧dy=u(t,w)t²dt∧dw` and `J(P,Q)=1`, the pulled-back target
volume form has a nonzero coefficient at order `t²`. With
`g∘π=t³h(t,v)`,
\[
dv\wedge d(t^3h)=-3h(0,0)t^2dt\wedge dv+O(t^3),
\]
so `h(0,0) ≠ 0`. On `B_{i,q}`, `g∘π=t³h(t,0)`; because `g` is a local
parameter on the smooth target curve `Γ₃`, this proves the **curve-map**
ramification index `e_{b_i}(q_{B_{i,q}})=3`. It does not change the generic
divisorial coefficient `ε_{B_{i,q}}=1`. These are distinct indices and are
used consistently in the continuation.

If `B_{0,q} ≠ B_{1,q}`, their terms in the degree sum over `Γ₃` are at least
`3+3`. If they are the same prime `B`, the two distinct source points give
two distinct points on its normalization above `q`, each with curve-map
ramification 3; hence `δ_B ≥ 6`. In either case the marked retained-prime
contribution is at least 6. Since `Γ₃` is active, an actual missing prime
over it also exists. It is distinct from these retained primes and contributes
at least 1 to the same degree sum. Thus `μ ≥ 7`. In particular, the
conditional implication rules out `μ = 6` when such a crossing occurs.

## Full finite, infinity, and RH accounting

The finite contact equation (7) correctly restricts the divisor of
`g∘π|_B` using every prime over `Γ` and every exceptional component of the
resolved total transform. The marked local suffix `3=3·1+0` is exact and is
not generalized to unmarked points. With the frozen Chau normalization
`normalization of Γ₃ is P¹` having one place at infinity, the scalar `I_∞` is the
intersection multiplicity at that place; pullback by a degree-`δ_B` map
gives the stated sum of ramification indices and preserves `δ_B I_∞`. The
projective degree identity and Riemann--Hurwitz formula are consequently
consistent. The unmarked finite contacts, other primes, genera, and infinity
terms remain free; these equations give no hidden upper bound on `μ` or
residual contact.

## All-at-infinity control and first missing bridge

For `g=Y²-X(X+1)²`, direct substitution gives
\[
g(z^2-4/3,z^3-z)=4/27.
\]
Thus the distinct curve `g=4/27` has a polynomial normalization of degree
pair `(2,3)` and leading ratio 1, while the affine curves `g=0` and
`g=4/27` are disjoint. Their projective closures each have the unique point
`[0:1:0]` at infinity; Bézout gives intersection multiplicity 9 there. This
is an equation-level control, not an actual source. It correctly shows that
the coefficient identities do not force a finite transverse crossing.

**First unsupported bridge for an unconditional exclusion:** no cited source
result forces a finite smooth transverse `Γ ∩ Γ₃` crossing, and the
all-at-infinity profile is not excluded by the current source data. There is
no bad bridge inside the conditional local adapter or its `μ ≥ 7`
consequence. The next proof obligation is a source theorem forcing such a
crossing, a bound/contradiction for the complete prime and contact ledgers,
or direct exclusion of the affine-disjoint profile.

**Non-claims:** no actual source is constructed; the curve control is not
promoted to one; no parent graph or queue status is changed; no coincident
image or unrestricted JC2 conclusion follows.
