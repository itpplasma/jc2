# REVIEW / RESULT

**Frozen inputs.** Base commit: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`. Tracked patch digest: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Audited input `retained-orbit-20261001.md`: SHA-256 `9d5fe715fb3ca61bcef5e1fb6e9e87968233c7342163bdb7bc61bdff60d03f48` (verified). Job: `VALUATIVE_DYNAMICS/valuation-action/retained-prime-orbit`.

## Result and quantified claim

The raw-center claim is correct. Let `F=(P,Q): A^2 -> A^2` be dominant and let `v` be a nontrivial divisorial valuation of `C(x,y)`. For each `n >= 0` and each target polynomial `g`,

`((F^n)_*v)(g) = v(g o F^n)`.

If `v` is centered on source `A^2`, its valuation ring contains `C[x,y]`, so the displayed value is nonnegative for every `g`; hence every raw iterate is centered on the target affine plane. More generally, if `v(P),v(Q) >= 0`, then `v(g(P,Q)) >= 0` for every polynomial `g`, so `F_*v` is affine-centered and all subsequent raw iterates remain so. Therefore a raw orbit can go from omitted to retained, but cannot leave the retained class. This uses polynomial composition and the affine coordinate-ring inclusion only; it does not require the Keller condition.

The center criterion is exact: a valuation has a center on `Spec C[x,y]` iff `C[x,y]` is contained in its valuation ring, equivalently iff all polynomial values are nonnegative. The center is the prime ideal `m_v intersect C[x,y]`. For a nontrivial divisorial valuation whose restriction is nontrivial, this prime has height one (a curve) or two (a closed point); it is not limited to curves. In the retained case, the center can thus be a curve or a point.

For dominant `F`, the field extension `C(x,y)/C(P,Q)` is finite. Restricting a nontrivial divisorial valuation to this subfield remains nontrivial and divisorial. If the raw restriction has value group `e Z` under the chosen normalization of `v`, its primitive normalization is `w=(F_*v)/e`; `e` is the value-group index. It is not the field degree `mu=[C(x,y):C(P,Q)]` or the residue degree `f`. These are separate invariants (with the usual valuation-extension inequality, not an identity). Nor is `e` the denominator used to normalize an infinity-tree action. When both output values are nonnegative, the infinity normalization denominator is zero: the infinity action has no endpoint there. The affine raw valuation still exists and its affine center must be retained.

## Controls

For `G=(x,xy)` and the omitted divisorial valuation `v(x)=1, v(y)=-1`, the raw target coordinate values are `(1,0)`. Thus the target center is the curve `X=0` and the infinity normalization denominator vanishes: the normalized infinity action terminates at this step. The restriction already has value group `Z` (`e=1`). Here `J_G=x`, `v(J_G)=1`; this is not a Keller example, since its Jacobian is nonconstant. The map is dominant and birational (`mu=1`). It demonstrates that the one-way transition is possible for polynomial maps, not for an actual Keller source.

For `H_d=(y,y^d-x)`, `d>=2`, use the line-at-infinity valuation `v(x)=v(y)=-1`. The raw target coordinate values are `(-1,-d)`: the second follows because the two summands have distinct values `-d` and `-1`. Both are negative, so the image remains omitted; the stated infinity normalization denominator is `d`. The primitive restriction has value group `Z` (`e=1`), while the map is a polynomial automorphism (`mu=1`) and is Keller. This checks that the infinity denominator is a separate normalization datum. It gives no counterexample to the one-way result.

## First gap, surviving suffix, and nonclaims

There is no gap in the raw affine-center implication. The first gap in applying it to the target consumer is the absence of an actual marked Keller source and its normalizer-prime data: no calculation here establishes whether any omitted prime of one such source has both `v(P),v(Q) >= 0`, or enters that region at a later iterate. The first actual-source producer is to select one concrete unchanged hypothetical Keller source together with its marked normalizer primes, then compute `v(P)` and `v(Q)` separately for every omitted prime using that same prime and the actual source polynomials. If both values are nonnegative, record its affine point/curve center and continue with its raw restriction, residue map, value-group index and residue degree. Keep each source/target field and prime label fixed; do not permute or reassign labels.

Surviving suffix: for any actual prime that does remain omitted, compute each raw image on the actual source outputs and test the two signs before using an infinity normalization. If a step becomes affine-centered, carry that valuation and its center and restriction data forward; the infinity-tree action stops there. Fresh actual-source work is required to say anything more.

This result proves no source-wide coverage, stable infinity dynamics, recurring collisions, bounded conductor, or inverse theorem. It does not show that an actual Keller omitted prime enters the retained region, and it does not license relabeling normalizer primes after a permutation. The volume/discrepancy identity quoted in the input is not needed for the center theorem; its use still requires the stated divisorial restriction and compatible normalizations/model data. It cannot supply the missing actual-source sign calculation by itself.
