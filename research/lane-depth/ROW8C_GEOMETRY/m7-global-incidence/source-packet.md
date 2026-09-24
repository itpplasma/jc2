# Frozen inputs: m7-global-incidence

**Assigned base:** `570518ba1380042ca20d526f0702443abc0bb823`.
**Scope:** one actual m=7 split-chart Keller source, its full finite normalizer,
each actual B over the third active component, and the complete source divisors
of the common P-line and both marked cubics. This packet does not admit a
carrier from target equations alone.

## Exact reviewed inputs

The accepted actual-prime scheme identity is
`ROW8C_M7_ACTUAL_PRIME_LINE_IDEAL` (independent pass with scope):

- `research/coord-20260924/queue/contact/m7-full-source-incidence/result.md`
  SHA-256 `51f81866729c58f72f66f98ecd2091b82e1c1a7f479324f72ba77383822a836e`
- `research/coord-20260924/queue/contact/m7-full-source-incidence/review-luna/review.md`
  SHA-256 `bd6225ede0689836ecf0f55963829772e67ccb5b5b652e643b0551e29ecbd0ab`

The source-fibre ledger is `ROW8C_M7_SOURCE_FIBRE_LEDGER` (independent pass
with scope):

- `research/coord-20260924/queue/contact/m7-line-cubic-source-incidence/result.md`
  SHA-256 `ac239d75d62931a13a5415f6f39247cb1420dfe18d57e1dfb1acdd9a71b4625a`
- `research/coord-20260924/queue/contact/m7-line-cubic-source-incidence/review-luna-max/review.md`
  SHA-256 `4e1008030b6d8d9809c52655eb7f641fef62b57c87a8993487e6be29102a6e6d`

The full source-normalizer divisor and CAP ledger is
`ROW8C_M7_SOURCE_NORMALIZER_BUDGET` (independent pass with scope):

- `research/coord-20260924/queue/normalizer-divisors/m7-source-bound/result.md`
  SHA-256 `e1584a71b116edeabd78c442ea251848586264b6ec9a25d0de954122ecd67eaa`
- `research/coord-20260924/queue/normalizer-divisors/m7-source-bound/review-luna/review.md`
  SHA-256 `fad4da5c070e662b27a6bbbbea53c3434e69b2eff7878af7a0e0f51ec32a1373`

The newly accepted resultant checkpoint is
`ROW8C_M7_RESULTANT_COMMON_ZERO` (independent pass with scope):

- `research/lane-depth/ROW8C_GEOMETRY/m7-offline-residual/source-packet.md`
  SHA-256 `cf4f6e0104ea4e7b03a7bf4ccb4777fa58c602f5f8cbd9834d7073b96f6ca30d`
- `research/lane-depth/ROW8C_GEOMETRY/m7-offline-residual/resultant-support/result.md`
  SHA-256 `c3e5da076c446836b34e49f80a45c0fb8bff0b4a134e262b80e8a91aba27ee63`
- `research/lane-depth/ROW8C_GEOMETRY/m7-offline-residual/resultant-support/review-luna-low/review.md`
  SHA-256 `5d648242ed8a42b962a16d17c450d4aa92dc6752b687106a263dfa4a0ee08032`

## Closest hostile controls and residual audits

- The m=7 target-curve hostile control and its source scope are in
  `research/coord-20260924/queue/contact/m7-full-source-incidence/result.md`
  and the reviewed m=7 fibre-only no-go above. They rule out equation-only
  assignment, not a stronger actual-source result.
- The smooth-fibre control with Jacobian `-f(u)` is described and audited in
  the m=7 fibre-only result/review above. It rules out deriving the adapter
  from affine-fibre étaleness alone; it is not a Keller source.
- The closest full-residual control is
  `research/coord-20260924/queue/contact/m7-full-residual-bound/result.md`,
  SHA-256 `5241801143dbcb5e8eb4e9851b3a35f353a006c1a4e12a43f63866683d9c83c4`.
  It provides no actual Keller counterexample.
- The complementary full-Jacobian check is
  `research/lane-depth/ROW8C_GEOMETRY/m7-global-incidence/two-output-coupling/result.md`,
  SHA-256 `2186f2bcf947b063a784de45258faa5988f8d8e5306dad85ccda5abc3fae9f4e`.
  It records the exact local two-output differential identity on actual B and
  isolates the unknown transverse jets \(P_1,Q_1\); leading source terms may
  cancel, and all higher terms/signs remain in scope. It is author-level
  narrowing, not an independent review or a residual estimate.
- The reviewed actual-prime audits of individual and exceptional terms are
  `research/lane-depth/ROW8C_GEOMETRY/m7-offline-residual/poles-versus-zeros/result.md`,
  `retained-contribution/result.md`, `exceptional-contribution/result.md`,
  and `delta-cancellation/result.md`. They retain all components and signs;
  none provides an independent bound on the full residual.

## Queue and graph authority

At the assigned base, the complete primary-lane package is
`docs/queue/row8c-geometry.yaml` (SHA-256
`c884af58cf39c7d1e5769e95d4dc3647adc6e73808443df70c12a6d5599f1b1f`).
The exact graph nodes and their scoped statuses are in
`docs/proof-graph.yaml` (SHA-256
`5e87f81174ccda8a8f49550e166cdc0dd7b095a9de126b711a3678ecf5c672f5`).
The authoritative consumer is `ROW8C_GEOM_CONSUMPTION`. This package does
not edit either authority file.

## Limit of reused evidence

The accepted ideal and resultant results apply to every *already actual*
normalized B in the frozen carrier. They do not choose B, admit a new source,
or construct the pointwise adapter from B-line intersections to completed
branches of the affine P-fibre. Their exact common-zero scope also does not
bound either individual off-line cubic divisor. The full-Jacobian identity
still needs transverse coefficients not present in the one-variable fibre
ledger. The lead result therefore keeps those limits explicit and records the
total-transform identity without assigning unavailable branch data.
