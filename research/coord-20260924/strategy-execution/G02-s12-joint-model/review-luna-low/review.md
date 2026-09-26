# Independent proof audit: G02 S12 joint model

24 September 2026. Fresh audit of the frozen G02 result.

## Verdict

**PASS WITH SCOPE** for the rational S12 generic-coordinate and missing-adapter claims. The common generic birational map and its birational restrictions to both actual primes follow from T01's one coordinate and its two field-generation conditions. The finite marked-section and base-infinity calculations check. The local tail calculation is a valid control showing why generic birationality does not itself preserve the marked open complement.

This is a countermodel only to **automatic transfer from generic birationality**. It is not an S12 source, does not satisfy the full simultaneous S12 incidence contract, and proves neither nonexistence of the adapter nor a JC2 conclusion.

## Reviewed scope and freeze

Reviewed `result.md` SHA-256 `76cf8db44cc177ccc73971c9d4593d9a813bbb898a36bfc744cfe6bd3df0761c`, with base `de4c2a107186eeec260021c83740fa3a409a2290` and patch digest `dea62e72aed7a249826aa46c04485b468e7040e3e6927a736a8528ec4782ca4b` (the result-file hash under the stated freeze convention). All six dependency hashes in `freeze.json` match. I also recomputed all 23 S12 proof/dependency hashes, all six T01 review-freeze entries, and all ten contact-pilot review-freeze entries; each matched. The checkout HEAD is the frozen base. Existing unrelated untracked work was left untouched.

I read the startup hierarchy, the exact S12 proof/review/dependency map, T01 and its fresh review, the global-contact pilot and scoped review, and `docs/agent/mathematical-contract.md`. The S12 and contact-pilot conclusions below are conditional on their cited reviewed source contracts; I did not reopen those underlying reviews.

## Evidence

### Common coordinate and residue maps

Set `K = C(u)`. On the rational fork the generic source fibre is `P^1_K`. T01 normalizes the four labelled polar points on this same fibre to `0, 1, ∞, λ(u)`, so its coordinate `t` generates the generic function field: `C(Z) = K(t)`. The map `(u,t)` induces a birational rational map from the source surface to the product, over `u`; resolving its graph gives a common smooth model. This says nothing by itself about which vertical curves are contracted or whether the product map is an isomorphism on the retained plane.

The actual restrictions are `t|_E = α(w)` and `t|_{E'} = β(z)`. T01 gives `C(w^4, α) = C(w)` and `C(U, β) = C(z)`. These equalities mean the maps of each normalization to its image under `(u,t)` have degree one. It is indeed one shared `t`, not two separately chosen branch coordinates. Birationality on each curve does not determine its incidence with curves contracted by the surface map.

### Section collisions, nodes, and infinity

At a finite simple preimage of a boundary value, the only colliding pair is respectively `(P1,P4)`, `(P2,P4)`, or `(P3,P4)`. In local coordinates the section differences are λ, λ−1, or `1/λ`; their order is one by the S12 simple-boundary-preimage result. The stated centers and local intersection numbers are correct.

For degree `d > 0`, the three boundary fibres have total degree `3d` on `P^1_u`. Subtracting the local degree at `u = ∞` gives the finite balanced-center count. This yields: (0) for a constant nonboundary cross-ratio; (3) or (2) for degree one according as the value at infinity is outside or inside the boundary triple; and (5) or (4) for degree two with simple or double pole at infinity after relabelling. A degree-two map must have a boundary value at infinity, since otherwise six finite simple preimages would exceed five node occurrences. Every balanced center accounts for one node; the remaining occurrences are tail nodes, giving the displayed (5,2,3,0,1) tail counts. Coincident node values do not increase the number of centers. In the degree-two simple-pole case, five distinct centers force the five occurrences into distinct fibres. In the double-pole case the fifth occurrence can share one of the four center fibres. The table does not identify component passports.

At infinity, in `x = 1/u`, the section contacts are exactly the orders of λ, λ−1, or `1/λ` when the respective limits coincide. For the normalized boundary-at-infinity cases, affine degree one gives order one for `1/λ`, degree two with simple pole gives order one, and degree two with double pole gives order two. These imply one section-union blow-up center or, in the order-two case, a further infinitely-near center. A degree-one Mobius map with nonboundary limit has four distinct limiting marks. The argument correctly does not infer prime contacts from this section-only ledger.

There is one point over base infinity on each prime because the projection maps are polynomials of degrees four and five; their local boundary indices are four and five. The listed orders of contact with a mark are orders of the appropriate local-coordinate differences. The unequal-slope formula is the contact-pilot formula with indices `(4,5)`: for transverse orders δE,δE′ it gives `min(5δ_E, 4δ_E′)`. At equal slopes leading coefficients and further terms are needed. The candidate leaves these values unevaluated absent α,β, as required.

### Blow-up tail and fold controls

For `E0: (x,y) = (s^4,s)` and `P: y = 0`, the parameter `s` gives intersection multiplicity `ord_s(y(s)) = 1`. Their tangent directions differ: `P` has direction `[1:0]`, while `E0` has direction `[0:1]`. After blowing up, the strict transforms meet the exceptional divisor at different points and are disjoint. In the chart `x = yr`, `E0` has `(r,y) = (s^3,s)`, while the strict transform of the old fibre `x = 0` is `r = 0`; hence `E0` meets the exceptional curve at the fibre node, away from `P`'s mark. The exceptional curve is a one-mark terminal tail. Contracting it recovers the product chart and makes the two image curves meet with multiplicity one. Also `[C(s):C(s^4)] = 4`, and `y = s` generates the residue field, so the example has precisely the claimed local projection and birational residue behavior.

For the fold control, `(x,y) = (s^2,s)` meets the exceptional curve at the fibre node and has projection index two. Globally `U(z) = z^5−5z` has `U′ = 5(z^4−1)`, four simple critical points; `β(z) = z` generates over `C(U)`, and `U(z)−U(ξ)` has order two at each critical point. This verifies the fold germ with a primitive degree-five residue parametrization. Neither local control supplies the other prime, all five incidences, the complete complement, or a Keller pair.

## First unsupported bridge

None is used to establish the limited claims above. The result explicitly stops before the source-to-product adapter. The first missing implication for any contact-pilot transfer is that the resolved common model preserves the actual open source and all four marked sections while accounting for every finite and infinitely-near incidence of both actual primes with contracted vertical components, including the fibre components met by retained points of the plane. The base-infinity incidence/contact ledger and the vertical factorization of the original Jacobian are also absent.

The precise missing S12 data are: for each of the five node occurrences, its fibre tree/passport and balanced-node versus tail status; which components are met by the two prime branches, four polar sections, and retained plane; all successive blow-up centers and multiplicities; the leading orders and coefficients of α,β against each mark and each other over finite nodes and infinity; and the resulting vertical Jacobian divisor. No arithmetic or geometric error was found in the claims made without those data.

## Conditional suffix and non-claims

The common function-field map, its two degree-one residue restrictions, finite section-collision table, five-node/tail count conditional on T01/S12, infinity order formulas, and local blow-up controls survive. They show why the missing incidence ledger matters.

No actual S12 carrier is constructed or contradicted. The controls are not simultaneous realizations of the S12 source hypotheses; in particular, they do not furnish disjoint actual `E,E'`, all five nodes, the original `A^2` complement, or a Keller Jacobian. No S12 adapter nonexistence, source exclusion, or unrestricted JC2 result follows.

## Reopening condition

A source-qualified adapter must give one resolved graph for the same `t`, retain both actual residue embeddings and all four labelled sections, and compute the full finite and infinity incidence/multiplicity ledger together with the original-plane open set and vertical Jacobian divisor. A genuine source realization or a contradiction to these conditions would be a separate theorem.
