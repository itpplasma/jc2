# Independent Luna review: actual NQ E1 transport into the common chart

23 September 2026. Fresh hostile review of the committed author proof.

**VERDICT: PASS, WITH THE CLAIMED SCOPE.** On the exact same-morphism
NQ/TD carrier, the marked E1 transport supplies the full E1 chart contract
used by the common-chart first-cell theorem. The elementary pole floor
`h_N >= 24`, the stronger conditional floor `h_N >= 77`, and the additional
G44 twig refinement follow at their separately stated dependency scopes.
Neither arbitrary row-8c admission nor the existence of a Keller pair in
either remaining G44 twig is proved.

## Frozen inputs

- Candidate commit: `7731b2c2cc000271bc2693692e8e7185beae6c76`.
- Candidate parent/base: `1073459e7022bdc998d67676587638ee3ccc27ea`.
- Candidate proof blob: `18e4126968f00fca906ac0a1ffc12ccec9bd4cd8`;
  SHA-256 `1b1106cfb9232b81b38ba6d3825aaf5cb50332aa5548c04d6e1a6744d89ebc41`.
- The frozen NQ E2 proof/review, common-chart d22 proof/review, G44 edge
  proof/review, and Theorem T proof/review were read at the exact blobs in
  the committed tree. Their proof SHA-256 values are, respectively:
  `517debb95bd2aea53d370c5ff2f558c650407b56b1659d5d17920b47b8b2ac51`,
  `fcec9565af4e4de24c08b0fe952ae3ea9d8ce3d9b74bdd924349c6d57df40c37`,
  `023699db74877ef11a2464bc1bfa3de591567f0e5e586ee02982aee37fdfb3a5`,
  and `4c860ea1de5d19a4d9f1e8fe14a43714ee6f58559eb6bb6af499abadcfa00365`.

## Reconstruction of the second inverse blow-up

After the reviewed NQ contraction, the curve H maps to the line at infinity
L' and E3 maps to the completed affine line Gamma. Every curve contracted by
the birational morphism pi is disjoint from L': its intersection with
`pi^*(line)=L'` is zero. Thus pi is an isomorphism near L' and the marked
intersection point maps to the ordinary point Gamma intersect infinity.
The inverse E2 contraction is the ordinary blow-up there. On the chart
`a=s, t=sv`, with `a=x'/y'`, `t=1/y'`, one has `f=1/v` and
`y'=1/(sv)`. Reversing the E1 contraction blows up the actual crossing
`(s,v)=(0,0)`; in the chart `v=z, s=zw`, this gives
`f=z^-1`, `y'=z^-2 w^-1`, and `lambda=y'/f^2=w^-1`.
Consequently lambda has order zero and transcendental residue on the marked
E1. This is the same E1 of the NQ twig, not a divisor selected only by its
valuation vector.

Substituting the exact NQ relation
`y'=c f^5 u_old+beta(f)` and writing `beta=f^5 q+beta0`, `deg beta0<=4`,
the global triangular coordinate change `u=c u_old+q(f)` gives
`u=z^3 lambda-z^5 beta0(z^-1)`. It preserves the original coordinate ring,
the Keller bracket up to a nonzero scalar, the E2 u-degree, and the output
E1 pole orders. The beta correction is essential and is retained.

For `R=sum b_j(f)lambda^j`, the transcendental E1 residue makes the leading
coefficient at the largest f-exponent nonzero; hence `ord_E1 R>=-p`
implies `maxexp_f b_j<=p` for every j. Substitution
`lambda=f^3u+f^-2 beta0(f)` gives total degree at most `p+4 deg_u(R)`:
each lambda factor has total-degree weight at most four, and no cancellation
can increase the degree. This verifies the pole-to-degree input in the
original polynomial ring. It also gives the coefficient bounds required by
the d18 G3/G1' route when that exact lower cell is under consideration.

## Consequences and dependency checks

For the elementary consequence, the same E2 identity gives
`d=2+2m1` and `h_N=3+7m1+4m2+m3`. The fixed-output consequence of the
quoted Heitmann gcd bound is valid for every first output degree below 32:
if a counterexample had degree `m<16`, the gcd bound fails; if
`16<=m<32`, every proper divisor of m is below 16, so m divides the mate
degree. Repeatedly subtracting the matching power of the first output
strictly lowers the mate degree while preserving the Keller pair, until a
constant mate would contradict the nonzero bracket. Thus `deg P<=30`
excludes noninvertibility for `d<=7`; it follows that `m1>=3` and
`h_N>=24`. In particular every h19 twig triple is eliminated, without a
standard-pair table or the d22 theorem.

For the stronger claim, the reviewed common-chart theorem applies because
the exact original source ring, constant Jacobian, E1 expansion and
coefficient bounds, E2 identity, and TD degree ratios are all supplied
above. Its result is even `d>=22`, with d22 forcing degrees `(88,132)` and
the `(11,33)` standard corner. At d22, terms of u-degree at most 21 have
total degree at most 86; the degree-88 P term therefore forces the
coefficient of `u^22` to have degree zero in f. The same argument makes
the coefficient of `u^33` in Q constant. These yield the actual monomials
`f^66u^22` and `f^99u^33`. The reviewed NQ valuation formula then gives
pole orders at least 154 and 231, hence `h_N>=77`. For d>=24, the twig
formula already gives `h_N>=80`. At h_N=77, the integer solutions are
exactly `(m1,m2,m3)=(10,0,4)` and `(10,1,0)`.

I separately checked the G44 composition. In its stated translated frame
`(U,V)=(u,f+lambda0)`, the reviewed lower edge gives `4i-j<=22` for every
P monomial. If `lambda0!=0`, the top u-coefficients have nonzero constant
terms in the original f-coordinate, so the exact NQ/E3 monomial valuations
give `(p_N,q_N)=(418,627)` and `(p3,q3)=(110,165)`. The twig identities
then force `(h_N,m1,m2,m3)=(209,10,34,0)`. If `lambda0=0`, the lower-edge
inequality and u-degree 22 give `19i-4j<=154` and `5i-j<=44`; both are
attained at `(22,66)`. Thus `h_N=77`, `p3=44`, and the twig identities force
`(m1,m2,m3)=(10,1,0)`. This excludes the `(10,0,4)` alternative in that
G44 composition only. Neither remaining case is excluded.

**FIRST BAD BRIDGE:** none within the frozen exact NQ/TD carrier and the
separately stated consumer scopes.

**CONDITIONAL SUFFIX THAT SURVIVES:** the E1 marking transport, corrected
source-coordinate formula, pole-to-degree transfer, and h24 deduction are
independent of the common-chart census. The h77 deduction additionally
uses the reviewed common-chart d22 theorem. The final G44 split additionally
uses the reviewed G44 lower-edge theorem.

**NON-CLAIMS:** no arbitrary row-8c-to-NQ/TD admission; no existence or
exclusion of the two remaining G44 configurations; no unrestricted JC2
conclusion. The NQ valuation formula is used on the exact original
polynomial source and survives the stated triangular source change. Formal
or Laurent controls without that source and Keller hypotheses do not meet
the claim.

**REOPENING CONDITION:** any broader use requires a proof that the arbitrary
row-8c source carries this exact same NQ contraction, global source relation,
and marked E1/E2; any exclusion of the remaining G44 cases requires a new
consumer at the stated hypotheses.
