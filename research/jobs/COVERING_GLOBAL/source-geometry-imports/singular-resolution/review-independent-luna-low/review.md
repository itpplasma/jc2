# Independent Luna review: singular-resolution

**Verdict: PASS WITH SCOPE.** The result and candidate hashes match
`freeze.json`; the patch digest also matches a freshly generated
`git diff --no-index --binary /dev/null result.md`. The frozen base commit
exists, and all six cited input hashes reproduce.

The cited docs support the result's general claims: the actual-source
resolution is proper birational and isomorphic over the original source; the
full boundary is an SNC tree; contracted curves use the full Jacobian order
in (F3), not the finite-prime formula `e-1`; and each affine-boundary forest
component has one dicritical root whose punctured curve normalizes the
corresponding finite-normalizer prime.

The result clearly leaves the specialized incidence, discrepancy, and
attachment data for a surviving singular carrier open. It keeps contracted
curves separate from finite-normalizer primes and states that the universal
formulas do not provide a singular-carrier adapter. It invokes no Stein or
affine obstruction theorem without hypotheses; it explicitly requires
source-specific data before such a transfer.

No bad bridge found. No files or status were changed.

## Review provenance and scope

Independent reviewer: Luna subagent `review_singular_resolution`, assigned
25 September 2026. The audit does not assert that a suitable singular source
or obstruction exists and does not close a parent consumer.
