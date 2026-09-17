# Checkpoint 16 — hostile audit of native moments, fibre torsion and staircase

Observed controller:
`9f9f0ba34bd31e0245e363965366ad1e9b75ccc1`.

Observed main:
`4e1e5422f00d780429e18deff9b9f50b976da904`.

Observed repeated-face producer:
`dc983f8a6ee29c74262cb96423016d841ff404ca`.

The checkpoint-15 native moment identity, moving-input formula, exact first
fibre-torsion sequence, all-integral-fibre rational primitive descent and Faber
high-channel equivalence survive independent reconstruction and are promoted
from AUTHOR-PROOF to INDEPENDENT-PASS at their stated scopes.

The new repeated-face native staircase also survives hostile reconstruction:

`a^(r-i)|p_i` for `1<=i<r`,
`a^(s-j)|q_j` for `1<=j<s`.

Its first genuinely coupled next condition is not another separate valuation:
if `p_1=a^(r-1)b_1`, `p_2=a^(r-2)c_2`, then

`h_2=[c_2-(r-1)b_1^2/(2r)]/(r a)`,

so the load-bearing class is
`c_2-(r-1)b_1^2/(2r) mod a`.

The producer's exact non-Keller prefix with
`J=189*x^2/128` shows that rows through `su` plus the staircase do not force
this class to vanish. Therefore no terminal RNS promotion is made.

The all-integral-fibre primitive theorem is independently proved twice in the
new work and independently audited here, but the normalization compatibility
needed to combine it with minimal RNS remains absent. It does not prove
finite-end unramifiedness, zero different, conductor unit or degree one.

Exact referee checks:
generic primitive identity; D1 identity for `e=1..6`; prefix Jacobian
`189*x^2/128`; steep moment `-7`; Keller projection/total-degree control.

No full gate, Lean build or producer-suite replay.

OPEN
