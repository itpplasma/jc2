# Exact-check specification and mathematical trust boundary

21 September 2026. Author specification, not independent certification.
Executable: check_contact_transport.py. Results: checks.json.

## Frozen mathematical objects

Paper 01: all coprime r>k>=2, c=k/r,
H0=y^r-x^(r+k), H1=y^r-(x-1)^k(x+c)^r.
J=x^(r+k)-(x-1)^k(x+c)^r and
f=x^(r+k)/[(x-1)^k(x+c)^r].
The generic target projection has 2r punctures; the source field degree mu
is separate and is NEVER set to 2r in these checks or in the consumer.

Paper 02: actual marked local orbit O with distinguished analytic branch
beta, missing count m_O=|O minus R_beta|, and phantom retained count
delta_O=|O intersect R_beta|. Its total source defect is the sum of these
delta_O over missing local orbits, NOT the count of all fixed meridian
cycles. Local smooth contacts contribute zero additional defect.

Infinity polynomial parts are computed with exact rational exponents:
for q=sum_l q_l t^l, p=a+t^r and zeta^r=1,
L=sum_l sum_(j=0)^floor(l/r) q_l zeta^l binom(l/r,j)(-a)^j x^(l/r-j).
The computed object contains every nonnegative exponent, including zero.

## Specification-to-code map

- Symbolic rational identity verifies f'/f in all symbolic r,k.
- Nineteen coprime (r,k) pairs with 3<=r<=9, 2<=k<r calibrate the exact
  normalization substitutions, degree and leading term of J, gcd(J,J'),
  absence of contacts at 0,1,-c, infinity cancellation and branch count.
  The explicit C1 tangent chart retains the ordinary r-fold point and
  verifies distinct slopes. The selected (k,r) cusp is checked separately.
- The finite Puiseux dictionary is compared against an independently
  formed Laurent expansion in a ramified coordinate for real and complex
  coefficients/root labels. Constant-root-label independence and a
  positive-power monomial difference are checked.
- Free words use signed integers and exact cancellation. Positive Artin
  images are (a b a^-1,a), inverse images (b,b^-1 a b). Both composition
  orders are tested. Finite permutations use mul(p,q)=p after q on
  zero-based points. Commuting and noncommuting crossing controls are distinct.
- The literal cubic-root finite map (s,t)->(s,t^3+s t) supplies the cusp
  local model: discriminant -4s^3-27v^2, critical prime s+3t^2, and factor
  (z-t)^2(z+2t) above a generic cusp value. This identifies the retained
  singleton meeting the missing prime; its delta is not guessed.
- On one six-sheet carrier, the cusp S3 orbit, a disjoint double-cover
  orbit and an identity sheet check old and split defects and the common
  retained sheet. A missing degree-one cycle is explicitly NOT a source point.
- The infinity mutation compares exact intersection-polynomial degrees
  before and after a constant shift. The k=1 boundary is not included in
  the radial-arc theorem. The Fable two-cubic test is identified exactly
  with r=2,k=1 and a=-3, not misreported as covered by this packet.
- Small finite subsets check the sharp mu-1 union bound. These finite
  subset checks are not an exhaustion of Keller sources.

## Negative, mutation and boundary controls

Twelve named controls are recorded in checks.json. They alter the based
whisker, erase actual node commutation, use a wrong Artin inverse, erase
phantom retained cycles, replace distinguished-branch factorization by an
arbitrary tangency action, retain a missing one-cycle, ignore infinity
contact, extrapolate the arc count to k=1, drop the leading factor k,
omit birational normalization, erase distinct tangent slopes, or replace
mu-1 by mu. A detected control refutes only its literal weakened implication.
No rational, local or abstract control is called a JC2 counterexample.

## What computation does NOT prove

The script does not verify a universal source-to-template theorem, the
complex inverse-arc topology, the radial common-frame argument, collar
matching, covering-space gluing/transitivity, proper infinity isotopy,
parameter-space connectivity, or the geometric part of C/305. Those are
paper proofs requiring fresh independent reconstruction. The all-degree
and all-complex-parameter quantifiers come from the papers, not from the
nineteen calibrations or the assertion count. External novelty is unresolved.
