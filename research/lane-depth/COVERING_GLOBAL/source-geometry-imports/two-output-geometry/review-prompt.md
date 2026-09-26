# Independent audit request: R4 two-output ledger

Audit the frozen result.md as a mathematical reviewer. The candidate SHA-256 is
cb28d677a67e43b0474cb0c002d7dc1d53b9e222f66fbb1c8b7432e25fbe6a89; its
one-file candidate patch SHA-256 is
8aa371eeeea655d0dbeb20ddb84986a8416c4299778f2040ed87da0110b0d1b4.
Frozen checkout base is 2d0ce5d8f44ce857cd9f03560cc8c70da59b5ca5.

The carrier is the reviewed R4 mu=11, f=2, r=4 original-plane source
contract, not a constructed Keller map. Its full nonproper support is D union
D'; missing primes are E(3,2) and E'(2,1). The cusp is v^2=u^3, with
normalization degree pair (2,3). The partner has deg_u=4; the project's
Chau common-ray input is supposed to give (deg_u,deg_v)=(4,6). The reviewed
R4 v2 source/fibre package supplies g_u=0 and exactly three generic poles
of v over a generic u.

The candidate applies, in each coordinate direction, the directional
Riemann--Hurwitz identity

R_w = sum_j (e_j-1) f_j deg(w|D_j) = mu + 2 g_w + k_w - 2,

where k_w counts distinct poles of the other coordinate on the complete
generic w-fibre. It computes R_u=12, R_v=18, then concludes
2 g_v + k_v = 9, hence the five nonnegative integer pairs listed in the
result. It keeps k_v unknown and makes no source-existence or parent-closure
claim.

Check the first possible invalid bridge, especially:

1. Whether divisorial normal ramification (e_j) gives the ramification of
   the other coordinate on a generic coordinate fibre, with multiplicity
   f_j deg(w|D_j), and whether all finite ramification is accounted for.
2. Whether Chau's common degree ray really forces deg_v(D')=6 from the
   exact R4 carrier data.
3. Whether g_u=0, k_u=3 is within the reviewed R4 v2 scope, without
   requiring a false global boundary claim.
4. Whether retained primes, exceptional divisors, the three labelled polar
   marks, and all infinity contributions are handled without omission.
5. Whether the current R4/R6/R7 and Row8c scope summary overstates any
   reviewed result or treats overlapping classes as disjoint.

The exact consumed inputs and SHA-256 values are in freeze.json. The
R4-global-mate v2 review supersedes the earlier failed v1 review. The separate
degree-five partner control is not part of this surviving same-slope carrier.

Return a concise verdict (PASS WITH SCOPE or FAIL WITH SCOPE), reviewed scope,
first bad bridge if any, surviving conditional suffix, non-claims, and
the exact minimal repair if needed. Do not treat an abstract curve, cover, or
integer profile as a realized Keller source.
