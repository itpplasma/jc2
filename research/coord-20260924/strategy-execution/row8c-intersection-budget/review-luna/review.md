# Independent review: row-8c intersection-budget route audit

24 September 2026. **VERDICT: PASS WITH SCOPE** for the stated no-go on the three proposed consumers. The packet correctly identifies a missing source-to-target divisor bridge and does not turn that absence into a universal impossibility theorem. I found no invalid inference in its scoped disposition. This review does not review or promote the underlying JC2 source claims beyond their cited reviewed scopes.

## Freeze check

At review, `HEAD` is `e6fb098a5fe70c4ef5fcb75f86e20593569e0a4b`, as frozen. The candidate `result.md` hash and all eight listed input hashes match `freeze.json`, including the canonical Chau PDF. The numerous unrelated untracked files in the shared checkout were preserved.

## First failed bridge: source pullback versus target-component intersection

The finite divisor counted by `h_i=g_i(p,q)` is the pullback of the target cubic equation `g_i=0` along the normalization `ν₃:P¹→Γ₃`. Its finite part is exactly the intersection divisor `Γ₃∩Γᵢ`; the reviewed geometry establishes this and the `9n` total-section budget.

By contrast, `g_i(P,Q)` on the original affine source is the pullback `F^{-1}(Γᵢ)`. Its zeros lie over `Γᵢ`, and source-side degrees/fibre counts concern that pullback and the fibres of `P` or `Q`. None of the cited sources identifies a source curve whose map to the target is the normalization `ν₃`, nor supplies a divisor correspondence taking those source zeros or fibre counts to `ν₃^*(g_i=0)`. A point of `Γ₃∩Γᵢ` need not have an affine preimage, and etaleness only transfers local multiplicity at an existing preimage; it does not supply such preimages or a global degree correspondence. Thus the first unsupported inference is precisely the proposed passage from original-source pullback/fibre counts to the finite intersection divisor on the nonproper-value component.

This is a failure of the cited bridge, not a claim that no other theorem could relate them. In particular, pullbacks of `Γ₃` may have affine components in a given source; the cited packet gives no component/normalization identification or relevant divisor formula for them.

## Boundary ledger and literature consumers

The complete active-support proof's CAP identity is a valid all-missing-prime weighted identity for positive `v_Z(xy)`, with weights involving `a_Z`, residue degree, and projection degree. The split application uses it to constrain placement/capacity of further ramified primes. These terms do not record intersection multiplicities between two distinct target image components. No cited formula relates the restriction of `g_i` to `Γ₃` to those weighted prime terms. Accordingly, adding all primes to that ledger does not by itself close the intersection budget.

G17 is also characterized correctly. Its transferred condition uses the joint link graph of the fixed original fibres `P⁻¹(0),Q⁻¹(0)` and the Newton polygon of the reduced equation of the complete nonproper locus `S` in the same frame. The row-8c packet supplies neither complete input; replacing `S` by the two marked cubics or replacing the joint source link by prime labels changes the theorem's inputs. Its conclusion is a signed set condition, not a degree formula for `g_i(p,q)`. The closest full-link control cautions against identifying a component loop with the global weighted loop, but it is a control against that shortcut, not an intersection theorem. No listed reviewed source supplies the missing divisor map.

## Arithmetic checks

The reviewed contact theorem's distinct-coefficient identity is consistent. A cubic section on the normalization has total degree `9n`; infinity contact is `9n-deg(h_i)`. For `c₀≠c₁`, the two branches first differ at order four. With `R=q²−λ²p³`, the common defect has order `9n−deg(R)` (infinite for `R=0`), so the minimum infinity contact is `min(9n−deg(R),4n)`. Therefore

`max_i deg(h_i) = 9n − min_i I∞(Γ₃,Γᵢ) = max(5n,deg(R))`.

The coefficient check independently agrees: `h_i=R−2c_i pq+S_i`, `deg S_i≤4n`, and `lc(pq)=ab≠0` at degree `5n`. For `deg R<5n`, at least one coefficient `−2c_iab` is nonzero; for equality, the two degree-`5n` coefficients cannot both cancel when `c₀≠c₁`; for greater degree, `R` leads both. Thus at least one finite intersection divisor has degree at least `5n`, with no contradiction supplied by Bezout's `9n` ceiling.

When `c₀=c₁` but the cubics are distinct, `m` is finite and `5≤m≤9`: the lower bound follows from the common terms through order four, and the upper bound is local Bezout for two cubics. Along `u₃`, their branch difference has order `nm`; hence the minimum of the two contacts is at most `nm`, yielding `max_i deg(h_i)≥n(9−m)`. At the allowed arithmetic endpoint `m=9`, this says only `max_i deg(h_i)≥0`, which is vacuous since each `h_i` is nonzero. The cited hypotheses do not exclude that endpoint or realize it in an actual Keller source. The packet is right to leave it open.

The polynomial curve control checks directly: with `p=v²`, `q=λv³+2v²`, one has

`g₀(p,q)=4λv⁵+4v⁴`, and `g₁(p,q)=2λv⁵+v⁴`,

so both degrees are five for `λ≠0`. Also `v=(q−2p)/(λp)` in the function field, so the parametrization is birational; it is not either marked cubic. This realizes sharpness of the curve-level `5n` budget for the displayed data only. It has no original-plane Keller source and gives no source countermodel.

## Scope and non-claims

The result supports: (1) these three proposed consumers, with their stated inputs, do not currently produce a source-side upper bound or exclusion; (2) the first absent bridge is an actual-source divisor/contact relation on the complete normalizer; and (3) the equal-coefficient `m=9` case remains untreated by the contact inequality.

It does **not** prove that every possible source-side intersection theorem is impossible, that no other reviewed or future theorem can produce a relation, that the curve control extends to a Keller map, that `m=9` is realized or excluded in the actual carrier, or that the row-8c configuration/JC2 is true or false. No source-qualified inequality, contradiction, or source counterexample is established.
