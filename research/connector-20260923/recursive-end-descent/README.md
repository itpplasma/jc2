# Recursive marked-end packet

23 September 2026. Base read and refreshed:
`1a5f2e1be86ea01ae17d5fbd68f51a48a1358064`.

**AUTHOR-PROOFS / independent review required. JC2 remains open.**
No authoritative status is changed. This packet was prepared additively and later synchronized to GitHub after
refreshing live `main`. No other worker's files are overwritten.

## Result

`proof.md` supplies an all-depth replacement for the two-pair marked cable
Lemma A' in `research/coord-20260922/w7r3-r6a-cap-si-scope-audit/`.
Its exact open condition was gcd(m',j)>1. Instead of truncating at the first
symmetry-breaking exponent, preserve the complete finite gcd chain down to
1. The proof gives one uniform end-tube isotopy, preserving Q and eta, then
constructs the iterated preferred cabling data.

`source_lift.md` transports the actual innermost fibre and proves

    gamma=gcd(e,M+N-1-j_last),
    h_*=(M+N-1-j_last)/gamma * m_M - e/gamma * lambda.

No new global source is invented. This is an endpoint-recognition and
conditional boundary-lift advance within R6, not a complete R6 exclusion.
The surface singularity cell R5 and reducible cell R7 remain untouched.

`descent_scope.md` proves that intrinsic normalization defects are invariant
under source/target polynomial automorphisms. It also isolates why resolution,
component filling and formal fixed points cannot silently supply a smaller
polynomial Keller counterexample.

## Checks

Run from this directory:

    python3 check_descent.py --resultants

Python's standard library suffices without --resultants; that option requires
SymPy. The recorded run checks 8,201 rational-coefficient family specifications,
conjugate-by-conjugate first-separation orders, uniform homotopy bounds,
recursive framings, minimal integral lifts and deliberate mutations. The
optional independent implicit-resultant path checks four polynomial examples.
The exact u-adic Newton solver also recovers the existing C/280 exponent 9,
and a genuinely three-stage nonmonomial-Q example. Counts are in check.log.

These are algebraic/control checks. They are not an independent mathematical
review, a proof of ambient isotopy, or a proof of the source contract.

## Review boundary

A fresh reviewer should reconstruct:
1. the simultaneous moving-root disk separation and the literal eta-frame
   preservation (not just knot-type preservation);
2. the preferred-framing sign in a_i=p_i beta_(i-1)-j_i/d_i;
3. the identification of the final fibre, and the integral lift in the
   ORIGINAL corner, without asserting a global central fibre;
4. the predecessor's remaining assumptions and the fact that its torus-
   companion consumers are not automatically all-depth consumers.

Classical characteristic-gcd and Puiseux/cabling theory is explicitly credited.
Novelty outside this repository has not been assessed.

## Integration

The accompanying patch only adds files under
`research/connector-20260923/recursive-end-descent/`.
First refresh the receiving checkout normally and run `git apply --check`.
If a file of that name appeared concurrently, stop and reconcile; do not
force an overwrite. Status/plan integration should follow the independent
review, not this author packet.

## Checkpoint refresh

After the proof and checks, live main advanced to
`e2358d0f0acb9fccb6c72d45f653a8ae7053e010`. The comparison changes only
`docs/frontier-index.md` and adds `research/final-assembly-20260921/08-coverage-refresh-20260923.md`.
That coverage note was read: it still explicitly lists deeper iterated cable
recognition in R6(a) as open, and it keeps the R4 central-fibre proof at author
level pending review. None of the frozen source-proof inputs changed.
This packet does not silently turn those R4 review requirements green.
