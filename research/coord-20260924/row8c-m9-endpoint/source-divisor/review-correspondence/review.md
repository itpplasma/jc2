# Independent review: finite-normalizer divisor correspondence audit

24 September 2026. **VERDICT: PASS WITH SCOPE** (`INDEPENDENT-PASS-WITH-SCOPE`).

## Freeze and scope

The candidate
`../correspondence-audit.md` has SHA-256
`75b4d3cc7a36d1c10d8195005ac8c796d3e5dad18afb187f4ef7b61b7c17c174`,
matching `correspondence-freeze.json`. I audited the finite map degree,
restriction/pullback divisor identity, resolved local intersection
accounting, and the modulo-three limitation of the two known primes. The
cited source interface and the reviewed multichart and source-divisor inputs
supply the actual normalizer setting, the two named order-three valuations,
and the explicit warning that no complete source-to-`Gamma_3` correspondence
has been established.

## Finite map and degree identity

For a boundary prime `B` whose image is dense in `Gamma_3`, the induced
map of normalized curves is dominant and generically finite. Since the
curves are algebraic and one-dimensional, it is finite; its degree
`delta_B` is a positive integer. On `Gamma_3`'s normalization, each
nonconstant polynomial `phi_i=g_i o nu_3` has a finite zero divisor of
degree `d=deg(phi_i)`. The equality for `i=0,1` follows from
`phi_1=phi_0+kappa`, which preserves positive polynomial degree. Pulling
the divisor back along `q_B` multiplies its degree by `delta_B`, so (1)
is correct, with zeros counted with valuation multiplicity. No value of
`delta_B` is supplied or inferred.

## Resolved intersection decomposition

On a smooth surface resolution where the relevant Cartier zero divisor is
written with all its components and multiplicities, restricting its local
defining section to the strict transform of the normalized curve counts
its divisor degree by the sum of local intersection multiplicities,
weighted by the component coefficients. Thus (2) is the standard local
intersection decomposition. It includes exceptional components introduced
by resolution and every branch meeting the strict transform. The text's
local interpretation as the order of the restricted function at each
point also correctly avoids needing a global compactification. This identity
is an accounting formula; the cited inputs do not identify its complete
summands in a way that evaluates the sum.

The candidate's phrase “including all exceptional components created by
the resolution” is understood as the full total transform of the zero
Cartier divisor, with strict transforms and their coefficients. Under that
standard reading the decomposition is valid. This is the only notational
qualification, not a mathematical defect.

## Modulo three and surviving conditional statement

The source calculation establishes coefficient/order three at `M_0` for
`g_0` and at `M_1` for `g_1`. Those two weighted local contributions are
multiples of three. They do not exhaust the pullback divisors or specify
other coefficients, points, and intersections in (2); nor does the
candidate assert they do. The target-only degree-four control is an
additional concrete demonstration that target curve data alone do not
force degree divisible by three, and is properly disclaimed as no actual
Keller source.

**FIRST BAD BRIDGE:** None in the stated accounting identity or scoped
no-go. The unsupported inference would be to conclude that the complete
sum (or every multiplicity on `Gamma_3`) is divisible by three from the
orders at `M_0,M_1`; the candidate explicitly declines that inference.

**CONDITIONAL SUFFIX THAT SURVIVES:** for each such boundary prime `B`,
(1) and (2) express the finite pullback degree as the full weighted local
intersection sum; the named `M_0,M_1` terms contribute multiples of three;
the remaining divisor data and `delta_B` are uncontrolled. The all-branches
triplicity hypothesis in the earlier source-divisor result still implies
the stated conditional cube contradiction, but is not established here.
No `m=9` exclusion or JC2 conclusion follows.
