# Independent review: all-Phi coordinatewise key support and selector

2 October 2026. Fresh review by a worker distinct from the support author.
VERDICT: ACCEPT the scoped support/selector extension. No first invalid
bridge found. The algebra theorem is an already independently reviewed
INPUT and is not re-reviewed here. Controller alone owns promotion.

Exact support candidate SHA256:
4f0780564b7032e1e5a256d1a9afd2cb117fc3c0296604f0c5fca63d9245be1b.
Exact dependent algebra SHA256:
06b44ebab675140401412a93e9a05a0fcee61a58a942f6f0383685d76bea23a0.

## Exact quantified gain

ONE actual polynomial Keller pair with the complete reviewed common-Phi
source gap, coprime 1<r<s, d=rg,e=sg,g>=1, coprime p>q>=2,
M=x^p*y^q, every finite Phi exponent in [1-d,e], and every canonical N.
The requested g>=3,N>1 residual is included, with h>1 retained.
Before: produced target keys had exact ordinary initial forms.
After: EVERY scalar key and terminal transverse key has ACTUAL strict
polynomial support gaps in both x and y. The complete extension selector
and both unit-edge exclusions therefore apply for every permitted N.
Using the already reviewed heavy-axis theorem, every remaining extension
has y a pole and x a ZERO. No other summand is silently discarded.

## 1. Independent coordinatewise induction

Let U0=1+XY*C[[X,Y]]. Products and inverse units preserve U0, and
rho/M belongs to U0. For any positive integer k, rho^(-k) has factor
X^(pk)*Y^(qk)*U0. This provides a COORDINATEWISE gap, not merely a
negative ordinary degree. Finite scalar Laurent differences normalized
by their largest rho exponent consequently belong to a constant times U0.

For EVERY permitted leading exponent j>=1-d,

    delta/rho^j = C*X^(p(d+j)-1)*Y^(q(d+j)-1)*U0.

Because d+j>=1 and p,q>=2, both exponents are >=1. Thus the delta
correction lowers BOTH coordinates in every matching factor and every
nonidentity conjugate factor. Resonant lower exponents remain present;
their strictly smaller scalar powers also lower both coordinates.
Products give intermediate Laurent relations of form const*rho^nu_i*U0.
The base key Q has this form by applying the same argument to its top e.

Use only the accepted algebra construction to obtain the finite prior digit
basis and negative-P coefficient terms. By induction its keys have the
coordinatewise scalar-unit form. A removed negative-P monomial therefore
has scalar exponent lambda=sum b_l*nu_l-a*d, a>=1, times U0. At an
intermediate stage lambda<=S_prev-d<=nu_i-1. Dividing by the scalar lead
rho^nu_i gives rho to a negative integer power times U0, contained in
XY*C[[X,Y]]. Removing its finite sum preserves the strict scalar gap.

At the final stage, the identity factor is EXACTLY -delta; the remaining
factors are scalar rho-powers times U0. Their product is const*xy*rho^B*U0.
A removed negative-P digit term has lambda<=B. Relative to this transverse
lead its support is

    const*XY*rho^(lambda-B)*U0 subset XY*C[[X,Y]].

This INCLUDES the vulnerable equality case lambda=B. Replacing rho by
M times U0 therefore gives the exact claimed double-gap identities.
Every constructed key is an actual polynomial by the accepted algebra
producer; hence the formal identities transfer to FINITE polynomial
coefficient supports. Only then are valuations used. No formal unit is
evaluated on a mixed branch, and no rho membership in L is assumed.

## 2. Both-polar selector retains the full h and inherited residue

Normalize the actual scalar keys and use Bezout on d,nu_i to construct
H0 in K with top M^h. Since h divides B, B0=Z/(alpha_Z*H0^(B/h))
is an actual rational K-function with top xy. At any both-polar extension
strict FINITE polynomial supports dominate uniquely, giving

    v(H0)=h*(p*v(x)+q*v(y)), v(B0)=v(x)+v(y).

For w=v0|K/e0, c=e(v/w)/e0 and v(x)=-a,v(y)=-b, restriction yields
p*a+q*b=(p+q)*c and a+b=2c. Thus a=b=c. This alone would leave constant-
ratio contact valuations; the author correctly supplies the missing test.

The actual degree-zero K-function H0^(2/G)/B0^(hD/G), G=e0=gcd(hD,2),
has ordinary residue (x/y)^(h(p-q)/G), transcendental over C. Every
extension inherits its residue field injectively, and finite strict supports
identify its new residue with the same power of res(x/y). Therefore x/y
has transcendental residue. In C(y/x)(1/x), all nonzero coefficients in
C(y/x) have value zero, and the valuation is a times ordinary infinity.
Normalization forces a=1. There is exactly ONE both-polar extension v0.
Its known contribution e0*f0=h(p-q) remains ONE contribution, not mu.

## 3. Unit edges, heavy-axis application and exact remaining family

For y-pole a>0 and x-unit, the top-y rows of the ACTUAL polynomials P,Z
are nonzero monomials in a unit. Every other term has strictly smaller y
exponent; the unit's residue may be constant or transcendental. Thus

    d*q*a=d*D*c,
    (B*q+1)*a=(B*D+2)*c.

Subtract B/d times the first identity: a=2c. It then forces D=2q,
contradicting p>q. The opposite unit edge gives D=2p, also impossible.
Both coordinates nonnegative are impossible because w(P)<0. The remaining
mixed valuations therefore have exactly one pole and one zero.

The existing heavy-axis theorem applies with m=dp>n=dq>0 and pure
leading x coefficient y^(dq), all supplied by the actual strict P support.
It needs no primitive-H or N hypothesis and excludes every x-pole/y-zero
extension. The stated residual y-pole/x-zero family is therefore exhaustive
within the admitted full-gap source scope, including every extension degree
and the valuation-zero edges. The light-axis sign is not reversed or used
as a second exclusion.

## Limit and precise first remaining producer

No invalid bridge is found in this frozen support theorem. The first OPEN
bridge is a source-produced bound/exclusion of the complete y-pole/x-zero
extension sum. No mu upper bound, properness, finite source map, h=1,
N decrease, decoder or any of the four original inverse identities follows.
The q=1 gap adapter remains absent; this review does not broaden its scope.
No finite controls are needed for the exact coordinatewise induction.

## Frozen review inputs

```json
{
  "base": "1c31b4fefc97e258b4545d3ac71fca91ccdaab61",
  "captured_utc": "2026-10-02T16:40:16.700269+00:00",
  "patch_path": "/tmp/jc2-general-n-support-review-j26i8510/tracked-worktree.patch",
  "patch_sha256": "e4f914f5b4a083d42e23a0ade2e9f6f2491c3bb7ffcd0d559e3b84fd8a1f83e8",
  "author_sha256": "4f0780564b7032e1e5a256d1a9afd2cb117fc3c0296604f0c5fca63d9245be1b",
  "dependent_algebra_sha256": "06b44ebab675140401412a93e9a05a0fcee61a58a942f6f0383685d76bea23a0",
  "inputs": {
    "docs/agent/mathematical-contract.md": "9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5",
    "docs/agent/rules.md": "d827ebef2317620b937739ed55c33dd7573f15cc5bfe5bbe30dd6bf713f685f2",
    "research/jobs/B0/sol-global-descent-20261002/sol-20261002-general-n-support.md": "4f0780564b7032e1e5a256d1a9afd2cb117fc3c0296604f0c5fca63d9245be1b",
    "research/jobs/B0/sol-global-descent-20261002/sol-20261002-general-n-algebra.md": "06b44ebab675140401412a93e9a05a0fcee61a58a942f6f0383685d76bea23a0",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-constraints-20261002/general-hamiltonian.md": "3d7009f1f953e2bb23195a186ff38a2852fce0a4a8089556cb3987e224ee7d47",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/coupled-gap-primitive-root-20261002/two-infinity-gap.md": "ef3e8842dc56f4fa86f1ac02497413e3a9dc2093ff262fba4bf76d1a6f52e522",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-corner-obstruction-20261002/x-pole-exclusion.md": "0b0501ee58530e556b18dafdb040181f3d71dc181111e48cadb1e5cc0e9a44ec",
    "research/jobs/B0/sol-global-descent-20261002/all-valuations.md": "3604ef49df23f068a1067ba85ea135d8a9420d7dcef16798e6705010a70343ad",
    "research/jobs/B0/sol-global-descent-20261002/sol-20261002-opposite-corner.md": "745a48b608b4a42c488fbce127ed66633a73a9c69ac285f979818a9072114829",
    "/tmp/jc2-sol-general-n-support-20261002/freeze.json": "e8a591fb26c2980aa8373dac321b78631500ffb7ccfdba6f65967cb0d65cb424",
    "/tmp/jc2-sol-general-n-support-20261002/candidate.patch": "3efcb8f134db7cbd9d0c5010a81ede4d5504e36c56640c0417e1aab89fda49d7"
  },
  "untracked_input_copies": {
    "research/jobs/B0/sol-global-descent-20261002/sol-20261002-general-n-support.md": "/tmp/jc2-general-n-support-review-j26i8510/input-02-sol-20261002-general-n-support.md",
    "research/jobs/B0/sol-global-descent-20261002/sol-20261002-general-n-algebra.md": "/tmp/jc2-general-n-support-review-j26i8510/input-03-sol-20261002-general-n-algebra.md",
    "research/jobs/B0/sol-global-descent-20261002/sol-20261002-opposite-corner.md": "/tmp/jc2-general-n-support-review-j26i8510/input-08-sol-20261002-opposite-corner.md"
  },
  "external_uncommitted_input_copies": {
    "/tmp/jc2-sol-general-n-support-20261002/freeze.json": "/tmp/jc2-general-n-support-review-j26i8510/input-09-freeze.json",
    "/tmp/jc2-sol-general-n-support-20261002/candidate.patch": "/tmp/jc2-general-n-support-review-j26i8510/input-10-candidate.patch"
  },
  "author_frozen_copy": "/tmp/jc2-general-n-support-review-j26i8510/author-candidate.md"
}
```
