# Independent review: ramified pure-beta field transfer

26 September 2026. Outcome: **PASS WITH SCOPE**.

## Frozen inputs and scope

This review is against base `ed9230009c89fd517192009ba057ac9b87f4ecdd`.
The exact audited input paths and SHA-256 digests are recorded in the
accompanying `freeze.json`.

The scope is the actual chart

    x=u^(-q),  y=u^(q+e)c-u^e,

for positive coprime integers `q,e`, with `z=x^e y^q`,
`epsilon=(-1)^q`, and source weight `(q,-e)`. I independently audited the
normal form, the homogeneous and outer-face arguments, common-root
membership, and termination of the legal integral-power shears. This is not
a review of a transfer to arbitrary mixed-beta records or a source-wide
selector.

## Findings

For a source weight `nu`, write its polynomial part as
`x^a_nu y^b_nu R_nu(z)`, where `(a_nu,b_nu)` is the base nonnegative
solution of `q*a-e*b=nu`. In the actual chart, `z-epsilon` has order `q`
and leading coefficient proportional to `c`; thus this term has first
possible `u`-order `-nu+q ord_epsilon(R_nu)`. At a tied lowest order from
distinct weights, the corresponding powers of the transcendental `c` are
distinct, so they cannot cancel. Polynomiality is therefore equivalent,
row by row, to

    ord_epsilon(R_nu) >= max(0, ceil(nu/q)).

These conditions are sufficient as well: after factoring the required
power of `z-epsilon`, the remaining chart expansion has only nonnegative
powers of `u` and is polynomial in `u,c`. This verifies the all-row normal
form on the complete finite source polynomial, without a support cutoff.

The bracket has weight shift `q-e`. A homogeneous pair with nonzero
constant bracket must have weights `q` and `-e`, as forced by the source
linear terms at the origin. The normal form writes this pair, up to
orientation, as `y*f(z)` and `B*g(z)`, where `B=x(z-epsilon)`; the displayed
bracket formula in the candidate has nonzero top coefficient
`-(e+1+e*deg(g)+q*deg(f))` times the leading coefficients. Hence no such
homogeneous pair has constant bracket. Contracting the zero brackets at the
extreme weights with the Euler field rules out opposite signs and a single
zero weight. The source Jacobian at the origin then forces both outputs to
have negative and positive extreme weights.

For `e*r+q*s>0`, the support sign property gives positive `v`-degree for
each output. The x-linear row is `xR(z)` with `R(epsilon)=0` and
`R(0) != 0`, so it contains a nonzero term `x z^j` for some `j>=1`.
Its `v`-degree is strictly greater than `r`; the other output has
`v`-degree at least `s` from its y-linear term. Thus the strict outer-face
inequality holds throughout the open half-plane. The full constant
Jacobian then forces the generic leading monomials to commute. Their
exponent vectors are positively proportional, making the degree ratio
locally constant; continuity and positivity extend one ratio across tie
rays and to the two endpoint weight directions.

The common-root step is valid in the source field: `x=B/(z-epsilon)` and
y both lie in the fraction field of the actual intersection ring. The
intersection of the two normal chart rings is integrally closed there.
Thus if a source polynomial power lies in the intersection, its root is
integral over it and belongs to it. This does not require the intersection
ring to be a UFD; unique factorization is used only in the source
polynomial ring to obtain the common root of two homogeneous powers.

When the common degree ratio is an integer, the corresponding top power
relation licenses a triangular target shear preserving the actual
intersection and the constant Jacobian. It lowers the upper endpoint and
cannot lower the lower endpoint. The shared positive ratio forces the lower
endpoint to increase strictly as well. The positive integer total width
therefore decreases. Interchanging outputs handles reciprocal-integer
ratios. This proves termination at a reduced noninteger ratio `k/h` with
coprime `h,k>=2`, and the separate common roots at both ends belong to the
actual intersection.

## First unresolved implication

The terminal nondividing form does not yield a further legal target shear.
The reviewed argument does not couple `H_plus`, `H_minus`, or the two
cancellation constants, and it supplies no contradiction from the complete
Jacobian, power, and membership equations. Excluding this terminal system
for every endpoint remains open. The mixed-beta source-faithful
outer-face/normal-form adapter also remains unproved. Accordingly, this
review supports only the stated pure-beta adapter and divisible descent; it
supports no source-wide exclusion or graph promotion.
