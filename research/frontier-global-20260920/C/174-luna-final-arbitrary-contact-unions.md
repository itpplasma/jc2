# Final composition audit: arbitrary finite mutual contacts

VERDICT: PASS, scoped and conditional.  The repaired v2 local packet,
the stated perturbation geometry, and the original-source Euler consumer
match at their interfaces.  This proves the ordinary monic fixed-shape
sector below conditional on the actual C31/C126 source hypotheses and the
reviewed generic-core geometry; it is not an unconditional JC2 result.

## REVIEWED SCOPE

I audited the v2 composition
`/tmp/codex-arbitrary-contact-ordinary-union-exclusion-v2.md`, SHA-256
`cc8e46dc94f954d7d4a3efc64ebf63bb9ce4d24c278ef72b209fdceb6fdfcc9e`.
The components are distinct monic ordinary graph duals, `n_i>=4`, with
`h>=2`; all finite mutual tangencies, higher contacts, multiple points, and
collisions with intrinsic ordinary nodes or cusps are allowed.

Frozen inputs and fresh reviews:

* branch-product v2:
  `/tmp/astra-branch-product-perturbation-v2.md`, SHA-256
  `36ec1b7ce5fa160c7f6a0a94a2ebeb5a9fd11cbbc4491e4cfc5ca885eec20a4f`;
  local review SHA-256
  `0dfcaff456748fb88667b0c7808bb983f82b553bbb0e3cc1f42630e5dcdf4585`;
* perturbation geometry:
  `/tmp/codex-mutual-contact-perturbation-geometry.md`, SHA-256
  `677438419c2b3fe15b64c7626b9a68e41a10ea5d1461e933d632a5ce071c06f2`;
  geometry review SHA-256
  `f3698b2dcaf9ddb5349e51615a3ad660d60f5adf3ba5482aacd2742596b1324f`;
* global gluing review SHA-256
  `b5c63a51379828cd3623c87731dbe9cfa8029ba51bfb9422bb56bbb432887374`;
* the consumed actual-source interfaces are C126 review SHA-256
  `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`
  and C31 source SHA-256
  `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`;
* research source C/156--159 and C/164--165 at commit
  `c315bd8848e1fb6fb13e08163fbd46093142008e`.  The relevant file hashes
  are C156 `78b4c9ebd54b6e1abfdbdee5af7193bd048d378ff3b6cda135b7b7abb84133c1`,
  C157 `76a919bc300b97804d8657d4a912e2498dfde0bf382940353b3f75a74515d06c`,
  C158 `869747c9d4039a520ce1442d546513ae1b1d308f06dc5ef7a70c82c6341d63c5`,
  C159 `e8fd00c33b180e0424f2db759043e6eab5d8a61a0125147fd7d52f49771f1ced`,
  C164 `e4c243b2b2ad8df281b2339b3b0efc1889a06d81945e646b2e12d3463acecf1a`,
  and C165 `5e684206d6dad24b142f932f548c909c0e9984a15189d9ccf939eb76b9495e80`.

## FIRST BAD BRIDGE

None in the repaired composition.  The old packet's first bad bridge was
the assertion that meridian fixation alone made the whole branch peripheral
torus preserve retained labels.  v2 adds the finite-normalization
prime-continuation/longitude argument, and the fresh local review passes it
under the C126 no-isolated-omission and actual common-frame hypotheses.

## EVIDENCE

1. Exact input match.  The branch-product theorem requires individual
branch-pair identifications with peripheral markings, a common boundary
collar/deletion diagram, and a compatible exterior identification including
normal bundles and infinity.  The geometry adapter supplies precisely these
objects for small vertical shifts: balls contain every original finite
contact and intrinsic singularity; inside them only separate branch pairs
are identified, while outside them the resolved infinity family and the
smooth labelled components admit one compatible exterior flow.  It never
claims isotopy of the full singular unions through the contact degeneration.

2. Generic cores are supplied at the right target.  The perturbed tuple can
be chosen in the finite ordinary good locus `T_fin` arbitrarily close to
the original tuple in `T_0`.  C156--159 give actual, not merely abstract,
marked `B_(n_i)` cores there, including own-centralizer data, intrinsic
branch paths, and joint generation.  The fixed infinity resolution controls
the segment in `T_0`; no finite contact is silently assumed ordinary at the
original tuple.

3. The local source action is transported without a source transport.  C126
gives one missing analytic source branch per missing local orbit and
pairwise disjoint moving supports.  The v2 quotient is therefore an exact
marked action quotient by the individual branch knot groups.  Its repaired
longitude argument makes the actual union peripheral torus preserve each
retained set.  The common collar and deletion diagrams then let van Kampen
glue the local action to the exterior action.  The global review correctly
obtains equality of the perturbed and original permutation images and
transitivity, not an isomorphism of the two full complement groups.

4. Euler is evaluated only on the original hypothetical Keller source.
Composing the genuine generic cores with the transported representation
produces the `alpha_i` required by C164, with the same retained degrees and
actual intrinsic test sets.  C164--165 use the original `Omega`, original
normalization counts, and original mutual points.  Their correction
`C_p=-sum_(missing y) a_y<=0` counts distinct global components at a mutual
point, while analytic branches are used only for tests; hence contact order,
triple incidence, and intrinsic node/cusp collisions introduce no hidden
transversality assumption.  Joint generation gives
`sum_i |T_i|<=mu*(h-1)`, so the original source has `chi(X)<=0`, contrary to
`X=C^2` and `chi(X)=1`.

No Euler characteristic, Keller map, or algebraic source is assigned to the
generic perturbed target.  No reconstructed arbitrary affine open is used;
the affine-open/finite-normalization assumptions belong only to the actual
source C31 interface.

## CONDITIONAL SUFFIX THAT SURVIVES

Under the actual C31/C126 finite-normalization, full-boundary,
no-isolated-omission and common-frame branch-label hypotheses, the stated
ordinary monic fixed-shape sector with arbitrary finite mutual contacts is
excluded for `h>=2`.  The single-component case is a separate C84--85
consumer.

## UNNECESSARY DEPENDENCIES AND NON-CLAIMS

No global product decomposition, tuple-root factorization, source-cover
transport, commuting global cores, pure-braid classification, intersection-
multiplicity Euler term, or generic source existence is used. The result
does not cover higher intrinsic singularities, non-graph-dual components,
special/nonprimitive infinity, or unrestricted reducible geometry.

As a separate reviewed scope extension, the nonmonic adapter
`/tmp/codex-nonmonic-graph-dual-adapter.md` (SHA-256
`7313ca1048c8f21e05bd742be964fb69c6d15965feb6dd4f96a1766fe6b938d2`) and
its PASS review (SHA-256
`459a606a561ea915b691c1b07a0f82a02578d600f795c94f267f0c8da0ff1441`)
replace the fixed-shape core/infinity adapter for nonzero leading
coefficients. Since the branch-product, gluing, and C164 source ledger use
degree, ordinary local data, markings, and joint generation—not monicity—
the same composition extends to that separately reviewed nonmonic sector
without changing its other premises. That corollary is not folded into the
main monic verdict above.

## REOPENING CONDITION

Reopen if the actual source lacks C31's affine-open/no-isolated-omission
interface, if branch slice paths fail to agree with the common-frame
marking, if the perturbation loses the resolved-infinity or collar
identification, if C156--159 supply only quotients rather than actual
jointly generating marked cores, or if C164 is fed Euler data from the
perturbed target. Under the frozen inputs and the three scoped reviews,
none of these is a new composition gap.
