# Independent review: exact-image avoidance

22 September 2026. Fresh Astra Low audit.

VERDICT: PASS.

REVIEWED SCOPE: Generic rational exact-image avoidance for the previously
reviewed actual logarithmic coefficient module; the explicit rank-two
submersion control and its specialization failure; the singular-fibre
caveat. This is a scoped correctness audit, not a new source construction.

FIRST BAD BRIDGE: none. Uniform special-fibre cohomological injection
and its proposed global consumer remain unproved in the candidate.

## Frozen inputs

Base and observed HEAD: `c7307765403ec04acf50539f8a392af6524b4509`.
Candidate `../proof.md` SHA-256:
`90446f63ad76ea439d47d5f9467ec56052f5a6aa1de9ab96ca05a2bc6f00291f`.
Candidate patch SHA-256:
`a28c5310e6f3da2e25c5c3a2646d1beb63aae79e7b83c110b828934a02f487bc`.
Both digests were recomputed. The patch was replayed in an empty temporary
directory and reproduced the candidate digest. An initial replay using
an absolute `--directory` failed Git's path guard (exit 128); the corrected
replay used the temporary working directory and succeeded.

The unchanged source-module proof SHA-256 is
`e9907bf6f9b11879eb5dd3bd9142f74433e5284fbe0a79865b430daaa631517f`;
its scoped review SHA-256 is
`e87ff4c68b03272c7565ee9fcdf4076853eff3f968879b1a8ab41eb958282be9`.
The prior review is reused for complete-family geometry, coefficient
identification, freeness, generation, and specialization. No author-level
geometric premise is promoted by this audit. Read PLAN/frontier, source
proof and review, carrier contract, and the dimensional control. Only this
review was written; no index, authority file, commit, or push was changed.

## Independent reconstruction

For the actual source, wedge with nonzero `du` identifies the one-dimensional
relative differential space with its coefficient space. Consequently
`a=Jac(u,h)` is precisely the condition that the associated differential
is `d_(L/K)h`. After extending constants to an algebraic closure of K,
a pole of order m of h has differential pole order m+1: the leading
coefficient is multiplied by the nonzero integer -m. A logarithmic
differential has only simple poles. Thus h has no poles on the smooth
proper integral curve, is constant, and its differential is zero. This
applies to every K-linear combination of the reviewed global sections.
The argument establishes the claimed generic avoidance without any
special-fibre smoothness assumption.

For the control, the simultaneous critical-point equations force x=0 or
y=0 and then u_x=1. The zero fibre has two distinct components, excluding
a coordinate. Direct birational inversion is x=u-t^2, y=t/(u-t^2), so
K(t)=L. Inverting u gives 1/x=(1+xy^2)/u, and hence the asserted generic
ring K[t,1/(u-t^2)]. The bracket calculation gives D(t)=x=u-t^2.

Over K, coefficient comparison in t proves independence and avoidance
of K. The source ideal is the unit ideal by t*t-(t^2-1)=1. For every c,
the rational parametrization respects u=c and takes the two generators
to t and t^2-1. Independence in C(t) therefore proves injection from
M/(u-c)M into the whole fibre ring, even though the parametrization need
not inject that ring. In particular at c=0 it uses the component
1+xy^2=0; no illegitimate cancellation of the other component occurs.
Reduction followed by cancellation in the domain S proves saturation
for u-c; factoring any nonzero base polynomial proves full saturation.

An independent residue computation over K(s), s^2=u, gives the columns
for t and t^2-1, respectively, at the ordered punctures (s,-s):

    (-1/2, -1/2),
    (-(u-1)/(2s), +(u-1)/(2s)).

The determinant is -(u-1)/(2s), nonzero over K(s). Exact rational
differentials have zero residue (differentiate a Laurent series), so
these columns prove the claimed avoidance of D(L), with no degree
bound on the primitive. No converse residue criterion is needed.
Infinity causes no gap: zero residues at these two points alone already
force both coefficients to vanish.

At c=1, t^2-1=-D(t) is nonzero in the fibre ring
C[t,1/(1-t^2)]. Its primitive -t is regular on that affine fibre.
Thus this is an actual nonzero kernel in the affine de Rham quotient,
not merely a vanishing residue determinant. Fibre injection survives.
For t^2-f(u), common zeros with t occur exactly when f(c)=0, at (c,0).
The unit-ideal condition therefore forces f to be a nonzero constant;
then the same exactness occurs at c=f. Such c is nonzero, and the
displayed fibre ring proves its smoothness and irreducibility.

The cusp warning is correct. On y^2=x^3, x=t^2 and y=t^3 give the
dualizing generator dx/(2y)=dt/t^2. It is regular at infinity and exact
as d(-1/t) on the smooth locus. The primitive is regular there, but not
at the cusp. Thus logarithmic pole control on the normalization is an
additional hypothesis for singular complete fibres. Under the stated
simple-pole hypothesis on every component the generic pole argument
does extend componentwise, and torsion-freeness gives the claimed
zero section. The candidate correctly refrains from importing that
hypothesis into the reviewed singular-fibre geometry.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: A genuine unit section of the actual
module still contradicts the polynomial mate. Generic exact-image
avoidance is an additional valid property, but the displayed control
shows that it does not itself force a unit section or impossibility.

UNNECESSARY DEPENDENCIES: No CAS search, rational-integration algorithm,
conic classification, or special-fibre smoothness is needed for generic
avoidance. All decisive computations above are exact symbolic proofs.

NON-CLAIMS: The control is not a Keller pair or a realization of its
logarithmic module. No universal inverse identities, new genus exclusion,
or counterexample to JC2 follow. The decisive actual-source argument
uses complete curves; it supplies no surface-fibre assertion for the
three-dimensional control.

REOPENING CONDITION: A changed generic curve/module identification or
concrete defect would reopen this audit. Advancing the proposed producer
requires additional actual-source information, such as justified uniform
cohomological injection, and a separate theorem consuming it.
