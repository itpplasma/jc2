# Independent Astra audit of Theorem E

Date: 2026-09-23. Frozen base: `e25c225c6b34c47c9b0c9150b872b2d4ffe896b2`. Exact source SHA-256 and Git blob identifiers are in `freeze.json`. All mathematical inputs are pinned to that commit; no uncommitted candidate patch is used.

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE for E1, E2, and the conditional FF(C) exclusion.** No first bad bridge in that implication. This does not review the braid computations, chamber-to-tube dictionary, or NG presentations in sections 3–5. FF(C) remains OPEN. Section E3e needs the terminology correction below if “normal closure” means Galois closure.

## Reconstructed argument and actual carrier

Let C be the complete nonempty active support, irreducible with A1 normalization, ordinary nodes and unibranch singularities. Keep the original finite normalizer pi:Y->A2, its marked original plane X, and the saturated open U=Et(pi). The reviewed saturation/fixed-core inputs give chi_c(U)=1+u, where u counts ALL original index-one missing primes. U is not asserted to be A2. The finite cover over A2 minus C is connected of degree mu and gives the very same permutation action used throughout. Inactive target components are filled in this complement; their index-one primes remain in U and in u. No action is replaced by a quotient or a new source.

For a generic meridian M, put w=|supp M| and d=mu-w. At a smooth point of C the U-fibre consists of exactly the fixed sheets, including missing index-one sheets. Thus d is the saturated retained count, not necessarily the original X-fibre count.

In a common oriented normal-circle tube, fibre meridians transport to the same based m. Centrality of the fibre under tube transport suffices; a chosen global trivialization is unnecessary. Each based unibranch local image contains M. Its support outside supp M has cardinality delta_p=|supp rho(K_p)|-w. Conjugating any local group changes neither its support cardinality nor delta_p. Therefore

    |Fix(M) intersect intersection_p Fix(rho(K_p))| >= d-sum_p delta_p = D.

If the generated tube subgroup acts transitively on mu>1 letters, the left side is zero and D<=0. This finite-set implication does not use the node rule or the Euler identity.

For the actual source, the reviewed local branch decomposition is a decomposition of the finite permutation image on disjoint supports, not of the abstract local group. At a node both analytic branches are smooth, so each factor is cyclic with support w and defect zero. Their supports are disjoint: this is precisely (*). At a unibranch singularity there is only one factor, hence its support defect is exactly the delta_p in E1. Additional smooth stratification points, including inactive intersections, have zero active defect.

The reviewed same-U identity is

    w + sum_(p,beta) delta_(p,beta) = mu-1-u.

(The literal numbering (4) is in multi-active-fixed-core; the equivalent budget is (2), with local decomposition (4), in multi-active-saturation.) Node and smooth-point terms vanish; the remaining terms are exactly the listed unibranch delta_p. Hence D=1+u>0. Every common-tube subgroup consequently fixes at least 1+u letters and is intransitive.

For a nonempty complete active support M is nonidentity. Thus FF(C), quantified over all transitive G-actions satisfying (*) with M nonidentity, applies to this actual action and contradicts D=1+u. This adapter permits singular Y, arbitrary residue degrees, inactive decorations and unrestricted infinity within the banked source-interface hypotheses. Completeness of the active support is essential: deleting another active component would not preserve this cover or budget.

## Scope and exact qualifications

1. The common tube restriction is essential. Arbitrary independent rewhiskering outside that tube can destroy inclusion of the same M. C/285 supplies the hostile S3 control. No promotion of arbitrary straight-arm or chamber systems is included here: their identification with genuine common-tube paths remains a separate premise. Basepoint conjugation and genuine tube-loop rewhiskering are safe.
2. “Existential generation is equivalent to nonexistence” is sound only as the universally quantified statement that EVERY actual source admits a transitive tube frame. E2 proves each putative actual source admits none, so that universal statement holds exactly when the source class is empty. For a fixed curve, FF is a sufficient exclusion criterion, not a proved necessary condition for nonexistence of a Keller source. Nor does D<=0 itself construct a generating frame.
3. E3e must use the degree-mu finite NORMAL EXTENSION associated to the transitive cover. A Galois normal closure generally has a different degree and action, so its etale locus need not have Euler characteristic D computed on Omega. With “finite normal extension” substituted, the displayed Euler calculation follows from singleton local orbits and the node rule. This terminology issue does not enter E1/E2 or FF=>exclusion.
4. G=pi_1(A2 minus C) is indispensable to the FF quantifier. An NG-action which does not descend to G is not a counterexample to FF. The exact NG models and braid presentations have not been independently reconstructed in this review, and receive no computational promotion here.
5. A nontrivial cyclic G action is a full cycle under transitivity, so d=0 and delta_p>=0 imply FF. This elementary consequence does not certify that any computed example actually has G=Z.

## Controls, dependencies and non-claims

For the fold cusp W, the natural three-sheet action has w=2, d=1 and local cusp image S3, so delta=1 and D=0. Its etale locus has Euler characteristic zero, agreeing with D and failing the actual-plane saturation budget 1+u. The 3D normalization control is not excluded by this argument: chi(A^n)=1 alone is not dimension-specific; the decisive plane inputs are the A1-normalized curve incidence stratification and the reviewed unique-branch/disjoint local support decomposition. A branch surface in dimension three supplies neither this node formula nor this curve Euler identity. Saying there is “no G” in 3D is shorthand only: its complement has a fundamental group, but not this plane-curve datum.

No CAS or finite enumeration is needed for this proof. Its oracle is the direct finite-set reconstruction and independent substitution into the reviewed same-source Euler identity. The k>=1 restriction is unnecessary for E1/E2 themselves; with k=0 the sum is empty and the same statements hold. Node rule is needed for E2/FF source applicability, not E1. Triviality of the entire tube bundle is stronger than needed.

The result is a valid conditional consumer, largely a specialization of the already reviewed fixed-core theorem. It proves no new general generating-frame producer, no universal FF theorem, no new computation-based curve exclusion, and no unrestricted JC2 result. Reopen if a consumer changes the complete active carrier, uses unsaturated retained counts, changes the action, drops the reviewed boundary interface, or imports an arbitrary connector system without a tube certificate.
