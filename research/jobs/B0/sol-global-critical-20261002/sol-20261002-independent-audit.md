# Independent audit of translated-cusp infinity-contact no-go

VERDICT: PASS, at the expressly scoped valuation/Bezout no-gain level.
REVIEWED SCOPE: the independently authored Newton packet below, not this
reviewer's gradient-elimination or family-braid packets. This is fresh
author-independent Sol review under the controller-reported user override
of Luna. Controller alone promotes; this review makes no promotion.

## Frozen candidate and premises

Candidate:
`research/jobs/B0/sol-global-critical-20261002/sol-20261002-newton-infinity.md`.
SHA-256 at review:
`2b0e79bc8f16b79dcdd960bffae948e3c4e88d7b4758143ce5b7fb6fe117c70e`.
Controller base `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`;
controller patch SHA-256
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
These supplied freeze identifiers do not substitute for the separately
recorded candidate hash. Reviewed the mathematical contract, B0 path C,
and the proof-audit skill. No literature premise is needed.

Claimed source: an actual polynomial Keller pair P,Q, constant nonzero
Jacobian, fixed coprime `1<r<s`, `beta!=0`; every source component and
normalized infinity branch of one translated cusp is retained. The
conclusion is an identity and its inability, alone, to allocate marked
conductor. It does not claim a contradiction or polynomial inverse.

FIRST BAD BRIDGE: none within the claimed scope. The first unsupported
bridge in any proposed stronger use would be an inequality assigning
finite-z infinity conductor from the cross-pencil intersection data.

## Independent reconstruction in dependency order

1. A finite-etale target open exists by generic finiteness and the
constant Jacobian. Restricting it further makes the map finite there.
For a translated target cusp not contained in the bad set, its
intersection with that set is finite. Choosing its singular center in
the same open retains all mu cusps. This does not assert global finiteness.

2. An etale pullback of the cusp is reduced. At any affine source point
over its smooth part it is smooth; at a point over its singular center it
is one analytically irreducible cusp. Thus distinct global factors have
no affine intersection. On each completed normalization C_i the target
parameter z is a nonconstant rational function. The sum of its degrees
is mu, since the total restricted cover over the good punctured target
cusp has degree mu. No component can be collapsed to a point by an
etale source map.

3. At a pole of z of order m, exact identities
`P-a=z^r,Q-b=beta z^s` give pole orders rm and sm. At every other infinity
place z is finite, so both outputs are finite. These two strata exhaust
all infinity places. The sum of pole orders on C_i is its z-map degree
n_i; the sum of line-at-infinity orders is its plane degree d_i.
These are separate conservation laws, and neither is a conductor sum.

4. Restrict the shifted cusp polynomial to the original component:

    h(z)=(beta z^s-eta)^r-beta^r(z^r-alpha)^s.

The z^(rs) terms cancel exactly. If alpha!=0, the leading surviving
term is `s beta^r alpha z^(r(s-1))`: the competing exponent
`s(r-1)` is smaller by `s-r>0`. Hence its degree is
`N=r(s-1)` for every eta and every nonzero alpha, without a branchwise
Newton approximation. At each pole place, `ord h=-Nm`; at each finite
place with `h(z(p))!=0`, `ord h=0`.

5. The genericity conditions are genuinely compatible. At eta=0,
put w=z^r. Roots satisfy `w/(w-alpha)=zeta`, where zeta ranges over
the nonidentity sth roots of unity. They are
`w=zeta alpha/(zeta-1)`: distinct, nonzero, and simple. Pullback to z
gives N simple roots. For every forbidden finite z-value, h(z) is a
nonzero polynomial in alpha,eta; excluding its zero set preserves a
nonempty open. This includes zero, bad-target values, and every finite-z
infinity value. Also h nonzero means no common original/shifted component.

For alpha=0,eta!=0 the leading term is
`-r beta^(r-1) eta z^(s(r-1))`. Setting w=z^s instead gives r-1
distinct nonzero w roots, hence `N=s(r-1)` simple z roots. The same
finite-value exclusions are valid. Thus the special direction is not
an unexamined exceptional case.

6. Let the shifted polynomial have its ACTUAL source degree Dprime.
In a projective chart with a nonvanishing linear denominator L, its
homogenization restricted to an original branch is
`(Z/L)^Dprime h(z)`. Its valuation is therefore exactly

    Dprime ell_p-Nm_p  at every pole place,
    Dprime ell_p      at every finite-z infinity place.    (A)

The homogenization is regular on the projective branch; therefore these
orders are nonnegative. Summing branch contributions at each common
projective point is precisely its intersection multiplicity. Keeping
Dprime actual makes (A) valid even if the shifted degree drops.

7. All N target roots are smooth transverse intersections in the good
target open. The restricted component cover has degree n_i, so the
entire affine intersection consists of N n_i transverse points.
Bezout then gives `d_i Dprime-Nn_i` at infinity. Summing (A) instead gives

    Dprime sum ell_p-N sum_poles m_p
       =d_i Dprime-Nn_i.

These are the same equality. Summing over components still produces
only `D Dprime-Nmu`. All both-polar and finite-output branches remain.

## Independent exact calibration

For `P=x,Q=y,r=2,s=3,beta=1`, parametrize the cusp at infinity in the
Y-chart by `X/Y=t,Z/Y=t^3`. The alpha-shifted homogenization restricts to

    t^3-(t-alpha t^3)^3
       =3alpha t^5-3alpha^2 t^7+alpha^3 t^9.

Its exact order is 5, matching `3*3-4*1`. The pure eta shift restricts
to `-2eta t^6+eta^2 t^9`, of order 6, matching `9-3`.
This is a direct local intersection calculation, independent of the
packet's total Bezout computation.

## Scope, suffix, and reopening condition

The local pole inequality `Dprime ell_p>=Nm_p` is valid. It concerns
the pole stratum; it supplies no c_p on the finite-z stratum. At the
formal data level, every equality just proved remains unchanged if
one changes the finite-z conductor markings. Realizability of such
changes by actual source curves is not asserted. Accordingly the
passing no-go must retain its stated meaning: these intersection
identities alone are not a marked-conductor producer. It is not a
universal impossibility theorem for combining them with an independent
actual-source conductor/extension result.

CONDITIONAL SUFFIX THAT SURVIVES: if a new complete-source theorem gives
the B0 marked conductor inequality, the existing sign consumer can be
applied after its own exact-hypothesis review. Nothing here proves that
input or source admission.

UNNECESSARY DEPENDENCIES: no primitive Hamiltonian, N=1 claim, Newton
truncation, tameness, properness, monodromy, or topology of a compactified
surface is needed for this packet. In particular the suggested identity
`chi(M)=number of components` and any deduction from free class group or
affine rational normalization remain unproved and unused; singular and
omitted-boundary topology cannot be suppressed.

NON-CLAIMS: no review of this worker's task5/task6 packets, no polynomial
Keller counterexample, no conductor sign, no global bifurcation exclusion,
no promotion of graph state.

REOPENING CONDITION: an independent same-source condition tying total
conductor at the marked finite-z infinity branches to the available
extension/pole data, with every component, intersection, and branch
retained. That condition must be proved rather than inferred from the
conservation identities above.
