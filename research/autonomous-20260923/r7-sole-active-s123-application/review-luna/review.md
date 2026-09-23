# Independent Luna review: S1/S2/S3 actual-source application

Date: 2026-09-23.

## Frozen inputs

- One-fibre active-core proof, SHA-256
  `64248882fd369bfeba59ec15c27b50cb9817e790666c2e096d8c82017c77e695`.
- Its Luna review, SHA-256
  `a1c72460031525f1b87978281825135de3238b0107d6a4321c4ecbadc26d9275`.
- S1/S2/S3 benchmark proof, SHA-256
  `a3e97195b8d67f823bcf33927466de0fc9553b265ec54088e7155051af287e58`.
- The source-preserving active-core input and its Luna review are the exact
  versions identified and hashed in the one-fibre proof: respectively
  `e9b661f2b42578c4602f376d1c5657614638913f49afe27c0561b7544c3d4752`
  and `b78c292cdc550ba8e3b3eaa3179eeaf71e66d154b5f08df18fd171cc1fd3cc32`.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE.** Every actual plane Keller map with complete
nonproper support exactly one of S1, S2, or S3 as displayed, and with `W` its
sole active support while the added line components are inactive (ramification
index one), satisfies the reviewed one-fibre active-core theorem's hypotheses.
Consequently its field degree is one, so these configurations cannot occur
for a noninvertible plane Keller map. This corrects the stale benchmark
interpretation: the one-fibre result closes these three stipulated
sole-active configurations, even though the former permutation search found
abstract representations passing its weaker cycle-type filter.

## Source-application check

For S1 and S2, `W: y^2=x^3` has finite birational polynomial normalization
`eta(t)=(t^2,t^3)`. For S3, `W: y^2=x^5` has normalization
`eta(t)=(t^2,t^5)`. In each case the image is irreducible, the normalization
is finite and birational, and the target coordinate projection `p=t^2` has
`p^{-1}(0)={0}`. The displayed cusp is therefore the entire active support
`B` and meets precisely the singleton normalization-fibre hypothesis. The
line(s) `x=1` and `x=2` are additional complete-divisor components, not
components of `B` under the stated inactive assumption. They meet `W` at
finite affine points (`y=±1` for `x=1`, `y=±2√2` for `x=2` on S1/S2), and
share its projective end as noted in the benchmark. Neither fact violates
the reviewed theorem: it permits arbitrary finite contacts between `B` and
inactive components, and applies to the complement of `B` after index-one
omissions are filled in the same finite normalizer. No smoothness of the
normalizer is required.

The logical qualification is essential: the displayed equations alone do
not construct Keller maps or establish that a line is inactive. The result
is an exclusion conditional on an actual Keller source having exactly the
stated support and active/inactive status. Given those assumptions, there is
no remaining contact-order, shared-end, or finiteness exception.

## Permutation examples in the old benchmark

The examples quoted there are not transitive actions and hence cannot be
monodromy actions of a connected degree-`mu` Keller cover. In S1/S2,
`a=(1,2,3)` and `b=(1,3,4)` both fix `5`, so their generated subgroup fixes
5. In S3, `a=b=(1,2)` both fix `3`. Thus those examples establish only the
stated weak abstract cycle-type filter, not a Keller-admissible realization.
This does not affect the source application above; it further limits the
benchmark's negative checkpoint.

No prior proof, graph status, or authority file was changed. No new general
H3 theorem is claimed.
