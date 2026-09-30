# Scoped integration audit: W16 graph and queue update

**VERDICT: PASS. First bad integration bridge: none.**

The audit covers only the two-file graph/queue patch frozen against base
`9cb2c96276ba387c380de5693222082adaa5a142`. Its SHA-256 is
`70036c53fc3f0620fd1473c8dcd3a49e5df12c67185b9381e598d50e65139338`; the
staged diff for `docs/proof-graph.yaml` and `docs/queue/w16-global.yaml`
matches the saved patch byte-for-byte. The exact base blobs, postimage hashes,
and hashes of all reviewed inputs are in `integration-freeze.json`.

The seven new author-packet graph entries point to the seven frozen Luna
reviews and their exact candidate commit/blob pairs. Those pairs were checked
against Git. Each queue `result` link resolves to the same review file and its
observed hash matches the freeze manifest. The repaired coordinate-slice node
points to its final PASS review; that review’s candidate patch hash matches
the node’s `source_patch_sha256`. The prior coordinate-slice REPAIR review is
retained as history, not treated as acceptance.

The source-admission boundary is preserved. The pole-reduction node is
conditional on the separately reviewed per-prime source-to-normalizer chart
admission and is applicability-gated by
`W16_SOURCE_CHART_COVERAGE_PARTITION`, whose own boundary remains only a
per-prime coverage partition. The exponent convention is explicit: raw
`E_chart=s*e_M`, primitive `e=e_M`. The reduction reaches both complete
terminals R and B; only e=2 B charts are excluded. R and residual B for e>=3
remain open, with source-output degrees and delay unbounded.

The extremal and gap entries compose only under that R/B reduction. Their
dependencies and boundaries preserve the excluded `q=2d,r=3d,e=d+1` case,
the residual B arithmetic bounds, the gap support bands, and the phase-strip
exclusion. The affine-open and multi-bracket controls are not promoted to
constant-J source exclusions. The normal-form node does not imply lawful
source descent, the fixed-Q mate criterion does not exclude all Q, and the
four-bracket and fixed-W results do not cover arbitrary source pairs. Their
graph boundaries state these limits.

The coordinate-fibre node is conditional on a hypothetical noninverse with
`mu>1`; it retains the same map, literal R, and field degree. Its nodes and
conductor bound concern retained source-coordinate lines, not missing
boundary images. The field-degree-only uniform-bound equivalence is scoped
as in the repaired review; no bound is asserted, no noninverse is produced or
excluded, and no U1/U2/U3 terminal is discharged. The missing-valuation
obstruction is stated through the valuation ring containing `R[t]` but not
`S`, matching the reviewed finite-projection scope.

Queue changes mark the completed mixed-residue normal-form interface and
exactly the seven author-packet review jobs done. The source-reduction job is
narrowed to the complete remaining R or B terminal; global-obstruction descent
remains open. The consumer graph nodes remain open, and no theorem or JC2
status is promoted.

This is an integration audit of the cited frozen scopes and links, not a
second proof review of those inputs and not a verifier/checker run.
