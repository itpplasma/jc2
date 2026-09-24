# Independent proof audit: source-center invariant

**VERDICT: PASS, scoped to the stated actual finite-normalizer setup.** The two-coordinate criterion and the conditional missing-prime ledger deletion are valid under the frozen carrier and previously reviewed source/contact hypotheses. They do not identify abstract slots with actual primes or bound retained/exceptional contact.

**Freeze check.** The candidate SHA-256 matches the assigned digest `b09cc4eca57904124a2143eb230e8fb8c308d807caf3a89f3ac16c2c4bf4baf4`. All 14 listed inputs were retrieved at base `06d08b08e42b43ca7d16b8492f40c9781ff07461`; their hashes match the freeze manifest. The modified working-tree graph and queue were not used.

## VERDICT

PASS

## REVIEWED SCOPE

The valuation-center equivalence for an actual height-one prime over the generic point of `Gamma_3`; invariance of its original-coordinate signature under changing birational models; the target-point distinction for exceptional divisors; the complete Cartier contact/projection calculation; and deletion of the missing-prime terms in the frozen m=9 finite-sheet identity, conditional on the reviewed separation theorem.

## FIRST BAD BRIDGE

None within that scope. In particular, nonnegative values of both original coordinates do put the valuation center in the original `X=Spec(C[x,y])` and imply that the corresponding actual prime is retained, using the stated embedding of `X` as an open subset of the same normalizer `Y`. The exact carrier matters here: this conclusion is not available for a merely abstract valuation or a different birational carrier.

## EVIDENCE

1. For a discrete valuation `v_B`, nonnegative values on `x,y` imply nonnegative values on every polynomial in `S=C[x,y]`. Thus
   `p={g in S: v_B(g)>0}` is a proper prime and is the center on `X`. The restriction `v_B|_K=epsilon_B v_Gamma3` gives
   `p cap R=(f_3)`: for `h in R`, positive valuation is equivalent to divisibility by the reduced irreducible equation `f_3`. This contraction is nonmaximal. If `p` were maximal, its closed source point would map under the polynomial map `(P,Q)` to a closed target point, contrary to the contraction being the generic point `(f_3)`. Hence `p` has height one.

   Since `S_p` is a DVR in the same field and is dominated by the normalized DVR of `v_B`, the two valuation rings coincide. The center is therefore the generic point of a source divisor. With `X` open in the stated `Y`, this is precisely retention of the corresponding prime. Conversely, a retained divisor has both original coordinates regular at its generic point, so both values are nonnegative. This proves both directions; the negative-coordinate criterion follows by contraposition. No assumption that the valuation is determined by `v(xy)` is made.

2. A valuation of a fixed field does not change when represented on another model. Strict transforms preserve that valuation; a contracted curve remains in the valuation ledger with point center on that model. New exceptional divisors may create new valuations, but do not alter the signature of an already fixed `v`. A divisor contracted by the proper map to `Y` has point image in `Y`; finiteness of `Y -> A^2` makes its target image closed. It is not an extension of the generic valuation of `Gamma_3` and is not a term in `mu=sum epsilon_B delta_B`.

3. For the Cartier divisor `D_i=div(g_i o F)`, the displayed total-transform coefficient is the sum of the component coefficients times their multiplicities at the blowup center. For a strict curve `C'` not contained in the divisor, the projection formula gives `C' . sigma^*D_i = C . D_i`. The strict-component intersection loss is exactly accounted for by the exceptional term in the total transform. Thus individual retained/missing/exceptional row allocations can move, while the complete Cartier contact is preserved. The argument does not license dropping a contracted component.

4. The frozen complete finite-sheet identity partitions the entire effective divisor into `M_i` (coefficient three), retained components, other missing primes, and exceptional components, with their actual coefficients and local intersections. For an actual missing `B`, the reviewed separation result applies at the selected finite affine roots to `B` and each distinct missing prime, including `M_i`; it therefore sets `I_{i,B}=0` and `T^miss_{i,B}=0`. Substitution gives exactly `4 delta_B=T^ret_{i,B}+T^exc_{i,B}`. This uses distinct actual missing primes and the same normalizer; it says nothing of the kind for retained `B`. The chart values `(-2,3)` for the marked `M_r` are consistent with the criterion and the reviewed chart.

## REPLACEMENT ARGUMENT

None needed. The proof above spells out the center-to-retention step: the height-one center on `X` represents the same normalized DVR, and the frozen setup identifies `X` as an open subset of `Y`.

## CONDITIONAL SUFFIX THAT SURVIVES

For every actual missing prime over `Gamma_3`, the complete finite-root identity reduces to `4 delta_B=T^ret_{i,B}+T^exc_{i,B}` under reviewed separation. For retained primes, the `M_i` term and all other retained, missing, and exceptional contacts remain. The center-signature pair is invariant for each fixed valuation across model changes, but it supplies no contact bound. The equation-level cubic maps still do not supply `v_B(x),v_B(y)` in a common actual field.

## UNNECESSARY DEPENDENCIES

No new dependence on a degree ceiling, tree realization, or abstract-slot admission is needed for the center criterion. The Cartier identity and separation theorem are needed only for the ledger consequence, not for the valuation-center equivalence itself.

## NON-CLAIMS

No realization of an equation-level slot as an actual prime; no m=9 or JC2 exclusion; no upper bound on retained or exceptional contact; no new claim that all divisorial valuations with a generic `Gamma_3` target center arise from the displayed slots; and no deletion of terms for retained primes. Exceptional target-point divisors are not generic `Gamma_3` primes, though they can contribute to complete local contact.

## REOPENING CONDITION

Reopen if the original `X` is not an open subset of the same finite normalizer `Y`, if the valuation is not an actual normalized divisorial extension with the stated restriction to `K`, or if the finite-sheet identity or separation theorem is used outside its frozen actual-prime, finite-affine-point scope. Any stronger m=9 conclusion also needs actual source-coordinate values and a bound or contradiction for the complete retained-plus-exceptional contacts.
