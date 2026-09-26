# Independent Luna Low audit — G03 source-qualified FF threshold

**Verdict: PASS WITH SCOPE** for the exact scalar threshold and gap
characterization. This audit does not prove the threshold inequality, FF(C),
or any Keller-source exclusion.

## Frozen inputs

- Checkout/base: `de4c2a107186eeec260021c83740fa3a409a2290`.
- Candidate: `result.md`, SHA-256
  `e76f441f01dd94c9eef254dee55cdd6954fb117aa9c5283d2d7f069e583250b3`.
- New-file patch SHA-256:
  `b07ec6001ea93f3a790d9b413ea24e593f4f4a06fbaad9f2aa3f12cc6fbfb83a`.
- Both candidate and patch hashes were recomputed and agree with
  `review-freeze.json`. The uncommitted candidate is therefore the frozen
  review input.
- Read the requested graph slice for `C_20260923_FRAME_FREE_DEFECT_REDUCTION`,
  its exact candidate, the Astra source review, C/285's Luna review, and the
  mathematical contract. The graph records scoped evidence, not proof closure.

## Arithmetic and threshold

With `D=d-sum_p delta_p`, the reviewed source identity is `D=1+u`, where `u`
counts all original index-one missing primes in the saturated source. For an
integer upper bound `D<=B(u)`, contradiction follows from this identity exactly
when `B(u)<1+u`, equivalently `B(u)<=u`. Thus `D<=u` is the largest (weakest)
contradictory scalar upper bound. The equivalent form
`d<=sum_p delta_p+u` is algebraically exact. The stronger `D<=0` also
contradicts for every `u>=0`; when `u=0` it coincides with the threshold.
Bounds such as `D<=u+1` permit equality with the source identity and therefore
do not contradict it. More generally a bound `D<=B(u)` with `B(u)>u` does not
by itself force contradiction.

The fixed-core estimate gives at least `D=1+u` common fixed letters for the
actual same-tube subgroup. This is a reformulation of the reviewed saturated
Euler/fixed-core count, not an additional inequality: it supplies no upper
bound `D<=u` absent a new relation. The candidate correctly says the local
subgroup is intransitive. Transitivity of the full affine complement action
does not transfer to that proper tube subgroup.

## Scope and first gap

The source adapter applies to the exact complete irreducible active support
with A1 normalization, ordinary nodes and other unibranch finite
singularities, retaining the actual finite normalizer, marked plane, full
affine-complement transitive action, node branch pairs, and every index-one
omission. The omission count cannot be dropped: it is the `+u` in the identity
and threshold. This is not a theorem about an abstract action census or a
local normal-tube subgroup in isolation.

The first missing proof is precisely a connector-compatible consequence of
the **full complement's thimble relators** that yields
`d<=sum_p delta_p+u` for this same actual source action. The local or
neighbourhood presentation alone does not supply it. A proof needs the actual
full-complement presentation and relator words, their based meridian/local
images in one compatible tube marking, and verification that the relations
constrain those images enough to establish the stated support/fixed-set
inequality while preserving all marked retained and missing labels (including
index-one omissions). Arbitrary independent rewhiskering is insufficient.

The listed neighborhood controls (N1 and F_s) test only local/node data; they
are not verified actions of the full affine complement or Keller sources.
C/285's S3 control shows that independent rewhiskering can alter generation;
it is finite permutation data, not a curve or Keller realization. A
projective-complement theorem/example likewise does not provide an original
plane Keller source, its marked affine-complement action, or the defect data.
Accordingly none of these is an exact falsifier of the proposed
source-qualified threshold. Conversely, their failure to falsify it is not
evidence proving it.

## Conclusion and limits

No bad bridge occurs in the scalar threshold derivation or in identifying the
first gap. PASS WITH SCOPE is limited to that arithmetic and characterization
under the exact source contract. The bound `D<=u` remains unproved; no FF(C)
result, group/action census, or Keller-source exclusion follows. A later proof
must furnish the full-complement, based thimble-relator data described above.
