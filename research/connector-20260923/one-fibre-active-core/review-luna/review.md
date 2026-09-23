# Independent Luna review: one-fibre active-core transfer

Date: 2026-09-23.

## Frozen inputs

- Base commit: `42eb6f73dea300a33c2310af4b3ee55cdb4692a2` (present in the
  repository).
- Candidate patch: `/tmp/jc2-one-fibre-active-core-frozen.patch`, SHA-256
  `712066863f7755207d03efdfb3308ac6cd94276517a5b55c54b1f849d8a7fbec`.
- Candidate proof:
  `research/connector-20260923/one-fibre-active-core/proof.md`, SHA-256
  `64248882fd369bfeba59ec15c27b50cb9817e790666c2e096d8c82017c77e695`.
- C/267 proof and review hashes match those recorded in the candidate:
  `c3dcf4c6...e436b1f` and `7a9ba962...bd0c79`.
- Source-preserving active-core proof and review hashes match those recorded
  in the candidate: `e9b661f2...d4752` and `b78c292c...d3cc32`.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE.** I found no invalid bridge. For an actual
plane Keller source, the candidate proves the stated exclusion when the
reduced active branch support `B` is irreducible, has the displayed finite
birational `A1` normalization in a target coordinate frame, and one
projection fibre of that normalization has a single preimage. It allows
arbitrary index-one omitted primes and inactive components of the complete
nonproper divisor, including finite contacts with `B`. It does not prove
that every active curve has such a collapsed fibre, reduce several active
components to one, or close JC2.

## Reconstructed decisive implication

Write the normalization as `eta(t)=(p(t),q(t))`, with
`p^{-1}(a)={t0}` and `y0=(a,q(t0))`. Since `p` is nonconstant,
`p(t)=a+c(t-t0)^r` for `c != 0`. Finiteness and birationality make the
reduced equation of `B` monic in the second target coordinate, of degree
`r`. As a regular value `u` approaches `a`, all `r` points of the generic
vertical fibre converge to `y0`; for sufficiently close `u`, their
punctures lie in one local ball. The direct monic affine-fibre
Zariski--van Kampen lemma used in C/267 then makes the local inclusion
`pi1(ball(y0) minus B) -> pi1(T minus B)` surjective. This is the
geometric part of C/267 and does not require `B` to be the complete
nonproper divisor.

For the actual source, use the source-preserving saturation in the same
finite normalizer. Its open `U` is the full etale locus: it retains the
original plane and fills every index-one omitted prime. Over `T minus B`,
`U` is a connected finite etale cover of degree `mu`, so its monodromy
`rho(pi1(T minus B))` is transitive. At `y0`, `B` has one analytic branch
because its normalization fibre is a singleton. Thus the one
branch-supported local factor in the reviewed active-core theorem is the
whole local monodromy image. By the preceding surjection it is the whole
global image; transporting it into the common normal tube only conjugates
that full subgroup, leaving it transitive. The source-preserving budget
gives at least `1+u` common fixed sheets for the actual common-tube active
factors, where `u` counts filled index-one omissions. A transitive action
on `mu>1` sheets has no fixed sheet, a contradiction.

This correctly handles inactive decorations: the relevant complement is
`T minus B`, not the complement of the complete divisor. Inactive
components have identity inertia and are filled into `U`; their contacts
with `B` do not add branches to the local group used above. No
completeness-dependent source contradiction from C/267 is imported.

Finally, `mu=1` makes the finite normalizer map birational; since the
target coordinate ring is a polynomial ring, it is normal, and the map is
an isomorphism. The actual source is then an open subset of that plane.
Removing a divisor would give a nonconstant unit on the source `A2`,
impossible; a codimension-two complement does not change the regular
function ring, so the open immersion is also an isomorphism. Hence
`C[P,Q]=C[x,y]`, which gives both polynomial inverse compositions (the four
coordinate identities).

## Controls, scope, and novelty

C/267 already contains the collapsed-fibre local-to-global surjection and
the complete-support source exclusion. The new step is its application to
the active component alone, using the reviewed same-normalizer
positive-Euler budget to account for inactive omitted primes. This is a
real scope extension, not a new monic-fibre lemma.

C/287 is a weighted budget for selected local cores on a complete reduced
union; C/305 supplies joint generation for a separated asynchronous
pure-power family of complete components. This candidate needs neither
their complete-union hypotheses nor a multi-component generation theorem:
one collapsed fibre supplies one whole transitive local factor for the
sole active component. It does not subsume either result's broader
multi-active geometry.

C/285's `S3` control rules out generating by several arbitrary-whiskered
local groups and then independently realigning their retained sets. That
failure does not occur here: one branch factor already equals the full
global image, so every conjugate is still transitive. If the complete
divisor has extra branches at `y0`, they are inactive and absent from
`T minus B` and the saturated cover's ramification support. The proof
does not use the invalid multiple-factor inference.

Dependency closure is adequate at the stated scope: the direct C/267
monic-fibre argument supplies local surjectivity; the reviewed
source-preserving active-core result supplies the fixed-sheet count on the
same actual Keller normalizer; and its source boundary/interface
hypotheses remain explicit. No computation is needed for this logical
transfer. General singular active curves without a collapsed fibre and
multiple active components remain open. No authority status is changed by
this review.
