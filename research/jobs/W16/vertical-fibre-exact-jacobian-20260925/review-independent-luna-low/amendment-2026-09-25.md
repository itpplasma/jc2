# Dated audit amendment — 25 September 2026

**Disposition: PASS WITH SCOPE.** This refresh audits only the author's
scope wording correction; the earlier audit remains intact.

The revised text now matches the degree argument: for fixed `(h,k)=(2,3)`
and `m=1`, it excludes the `P`-zero branch; for the fixed swapped profile
`(h,k)=(3,2)` and `m=1`, it excludes the `Q`-zero branch. It explicitly
preserves the other orientation within each profile as uncovered. The
degree proof, prefix example, and verifier are unchanged from the prior
audit.

The refreshed freeze pins base `886aeacd8f61ab7ee22c2b37270cc9670a735f25`.
The candidate patch SHA-256 is
`fd838369500379c5c3339843ad7de36d3cf2ebace3b1a5e37969f562fa310a9a`,
the result SHA-256 is
`4b7f5afe1b3f0d085d94a61aa3eae0e9edf89501a60416cee6819f6006de4cd1`,
and the unchanged verifier SHA-256 is
`0d3b333df04cf8c18ba37ed17fd52ba396d28f94b352aa3f75550df62b9a4870`.
All 16 frozen input hashes match their files at the base commit. Running
`python3 research/jobs/W16/vertical-fibre-exact-jacobian-20260925/verify_exact_prefix.py`
passes, including every stated literal membership row and the first `x^3`
failures. The finite prefix remains explicitly not a full solution.

No other change to the prior disposition is needed. This remains a scoped
result and makes no W16/JC2 promotion claim.
