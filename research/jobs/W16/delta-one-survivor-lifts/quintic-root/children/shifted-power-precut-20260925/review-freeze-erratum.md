# Freeze metadata erratum

The frozen `freeze.json` field `review` says `not independently reviewed`. That
status string was stale when the review packet was added. The mathematical
artifacts were not changed: the independent Luna Max review audited the exact
result, verifier, candidate patch, all 20 inputs, and freeze bytes
`8d4d5eb150cc54b5727f9739e220f63c801535ebeaaae22b159d46b7a6a37465`, and
returned PASS WITH SCOPE. See
`review-independent-luna-max-20260925/provenance.json` and `review.md`.

This erratum corrects only the interpretation of that metadata field. It
changes no claim or scope: the result is limited to the stated pre-shift
R3/E2/E3 necessary conditions; shifted power rows, H-membership, endpoint
compatibility, and full-array existence/exclusion remain open.
