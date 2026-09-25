# Independent review: W16 Kummer common cover

25 September 2026. Independent check of the frozen child packet's divisor cases, Kummer field degrees, component algebra, normality, and stated transverse local model. The verdict applies only to the claims on `D(x_i*x_j)` and the conditional source-fiber-product completion.

## Freeze and verdict

**VERDICT: PASS WITH SCOPE.** The result hash matches both the child freeze and the parent's `final-provenance.json`; the child freeze hash also matches the parent record. Every input hash listed in the child freeze was recomputed and matches. The packet's recorded intake head is `5dbb226b9f7143bef11317388d5f2f844c87bd3f`; current `HEAD` is `7780bc1ca9b4e31a2990592e04a98e46a3de68cf`. The parent's final provenance pins the exact candidate hash and records the later observed shared state, so the older intake head does not make this candidate ambiguous.

The conditional algebraic theorem is correct as stated. I found no repair needed in the distinct-divisor valuation argument, associated-divisor splitting, rank comparison, or transverse local completion. The scope exclusions are material and correctly stated: none of this constructs a map to the finite normalizer at omitted boundary points, treats tangencies, identifies an actual-normalizer map or source-ring stabilizer, proves literal integrality, or resolves JC2.

## Divisors and the distinct case

An actual polynomial coordinate in `C[x,y]` is irreducible: it is the image of a variable under a polynomial automorphism, so its principal ideal is prime. Thus each `x_i=0` defines a prime divisor and its order valuation has `v_i(x_i)=1`. This proves `T^q_i-x_i` irreducible by Eisenstein and gives `[K(alpha):K]=q_i`.

If the divisors are distinct, `x_i` is a unit in the DVR at `(x_j)`. The algebra adjoining a root of `T^q_i-x_i` over that DVR is finite etale: the root is a unit and the derivative `q_i T^(q_i-1)` is a unit. Since the polynomial is irreducible over `K`, this is the integral closure algebra for the field extension, and every valuation above `(x_j)` has ramification index one. In particular `v(x_j)=1` at every such extension valuation. For every prime `p|q_j`, this valuation rules out `x_j` being a `p`th power in `K(alpha)`.

The binomial irreducibility criterion over a characteristic-zero field containing all roots of unity now gives irreducibility of `T^q_j-x_j` over `K(alpha)`: the prime-power obstruction is absent for every prime divisor of `q_j`. The usual extra `4` condition in the general Capelli criterion is subsumed here, since `-4=(1+i)^4` is already a fourth power, so its obstruction would imply a square-power obstruction. Hence `[E:K]=q_iq_j`, including when the exponents share primes. The tensor/fiber-product algebra has this single generic field, so it is a domain. Its finite-etale property over `R` gives regularity and normality, and hence it is the integral closure of `R` in that field. The group embeds in `mu_(q_i) x mu_(q_j)` with order the full product, so the claimed joint monodromy is surjective.

This argument uses distinct prime divisors, not disjoint curves. Their intersection or lack of intersection does not affect the valuation at the other divisor. The examples in the result correctly illustrate this distinction.

## Associated divisors and component algebra

When `x_j=a*x_i`, rescaling the second root by `c` with `c^q_j=a` gives two roots of the same radicand. With `q_i=gm`, `q_j=gn`, and `(m,n)=1`, the ratio `A^m/V^n` is a unit with `g`th power one. The corresponding linear factors `A^m-zeta V^n` are pairwise comaximal (their difference is a nonzero scalar times the unit `V^n`), so the algebra splits into exactly the stated `g` factors.

For a chosen factor, choose `a0,b0` with `n*a0+m*b0=1` and define `T=A^a0 V^b0`; negative exponents are valid because both roots are units on `D(x_i*x_j)`. Then `T^l=x_i`, since `l=n*q_i=m*q_j`. Writing `r=A/T^n` and `s=V/T^m` gives
`r^q_i=s^q_j=1`, `r^a0 s^b0=1`, and `r^m/s^n=zeta`.
The exponent matrix has determinant `-1`, so these equations uniquely solve `r,s` as integer monomials in `1,zeta`; because `zeta^g=1`, they lie in `mu_(gm)` and `mu_(gn)`. This validates the constants and the formulas `A=r*T^n`, `V=s*T^m` for every component.

The resulting map from `R[T]/(T^l-x_i)` onto the component is surjective. The original algebra is finite free of rank `q_iq_j`; scaling `A` by an element of `mu_(q_i)` acts transitively on the `g` factors, since its `m`th-power map onto `mu_g` is surjective. Each factor therefore has projective rank `q_iq_j/g=l`. The surjection between projective `R`-modules of equal rank splits; its projective kernel has rank zero and vanishes over the domain `R`, so it is an isomorphism. Eisenstein at `(x_i)` gives the fraction-field degree `l` and domain property. Each factor is finite etale over `R`, hence normal and the integral closure in its fraction field.

For fixed choices of the original roots, the generated field is one component's field: its ratio fixes one `zeta`, and the monomial `T` above lies in that generated field while `A,V` are constant multiples of powers of `T`. The other factors represent the other relative root-of-unity choices. The stated deck subgroup is the kernel of the character relation `epsilon^m=delta^n` and has order `l`, consistent with the component degree.

## Boundary and scope

On `D(x_i*x_j)`, both radicands are units, so the derivative test proves finite etaleness in both divisor cases. This justifies the normality claims only on that open. It says nothing about points on either omitted source divisor, nor does normality of this algebra identify it with a local ring on a finite normalizer.

At a transverse closed intersection, the completion of `S_p` is `C[[x_i,x_j]]` because the two functions are a regular system of parameters. Completing the finite fiber-product algebra and substituting `x_i=A^q_i`, `x_j=B0^q_j` gives `C[[A,B0]]`; its closed fiber has only `A=B0=0`, so there is a unique point above `p`. This is a correct local calculation for the source fiber product. It does not establish any local map or equality at an omitted normalizer point or chart quotient point. Tangential and other nontransverse intersections remain outside the result.

## Hash audit

Recomputed SHA-256 values agree for `AGENTS.md`, `docs/agent/mathematical-contract.md`, both referenced chart-coverage results and reviews, their freeze files, the child result, and child freeze. The parent `final-provenance.json` records the child result hash `58b52732...187268b` and freeze hash `4afa2968...cf90`, with `result_matches_child_freeze: true` and no shared input drift for this child. Full hashes and the provenance-head qualification are in the accompanying `provenance.json`.
