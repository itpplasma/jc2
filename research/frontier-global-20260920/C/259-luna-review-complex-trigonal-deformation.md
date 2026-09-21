# Independent proof-audit: complex two-cusp trigonal real deformation

Date: 21 September 2026. Scratch review only; no repository or Git state was
changed.

## Frozen input and scope

Candidate:

    /home/ert/proj/jc2-scratch.WuqWEE/codex-complex-trigonal-real-deformation.md
    SHA-256 36167982f0e95ce1c919928a2a5fc79970edba465252871853dbf0ffa45ae3a1

I reviewed §§1--3 only: normalization and real cusp-jet space, the exact
good open and its connected-real-point argument, and marked ambient pair
transport including the infinity line.  I did not re-review the C244--245
group/Euler consumer.  The fixed-p cusp criterion is consistent with C214
(SHA-256 4ca6e5c25f3a243cb3bca9bfe6e9400cd346ccf208354a2817e75ebd8bf39fc8)
and its review C215 (SHA-256
b3921e2f6f3aee12ca7254872c37f736518718c7baee3701f8839496b0dc1853).

## Verdict

**VERDICT: PASS, scoped to §§1--3 and with the packet's explicit
``compactify the incidence and remove the fixed diagonal components''
sentence read literally.**  No first unsupported bridge remains in that
scope.  The result is a marked ambient isotopy, not merely an abstract
complement-group isomorphism.

## First bad bridge

None under the stated reading.  A weaker reading in which the residual bad
locus is only called “finite-type incidence” would not suffice: one must
saturate off the diagonal and the three fixed diagonal limits

    (t,t')=(0,0), (1,1), (infinity,infinity).

The candidate's lines 70--77 supply exactly this compactification/no-escape
step.  If that sentence is removed in a later version, this becomes the
first gap and the repair is the incidence argument in the next section.

## Evidence

1.  Since the field degree of the polynomial parametrization divides both
    3 and s, coprimality gives a finite birational normalization.  Two
    distinct unibranch A_(2a), A_(2b) points force the two distinct roots of
    p0' to be their normalization parameters.  Thus the affine parameter
    and first-target changes to

        p=t^3/3-t^2/2,  p'=t(t-1)

    are lawful.  The local coordinate w_c in the packet has real Taylor
    coefficients and gives p-p(c)=kappa_c w_c^2.  For a multiplicity-two
    projection, vanishing odd coefficients below 2a+1 and a nonzero
    coefficient at 2a+1 are exactly A_(2a); the same holds at c=1.  These
    are real affine-linear equations in the monic q coefficients.

2.  The affine solution space L is the complexification of its real form:
    taking real parts of a complex solution to a real linear system preserves
    the equations and the fixed monic coefficient.  Its real points are
    Zariski dense (and the dimension-zero case is handled because the unique
    solution is real).  The endpoint inequalities q(3/2)!=q(0) and
    q(-1/2)!=q(1) exclude the only third normalization roots over the two
    critical values.

3.  The good-locus argument is valid after the stated saturation.  In
    homogeneous coordinates the projective normalization has one point over
    infinity.  In the chart q=1, with r=1/t,

        p/q = (1/3) r^(s-3)(1+O(r)),
        1/q = r^s(1+O(r)).

    Hence the infinity branch has orders (s-3,s), and gcd(3,s)=1 gives one
    Puiseux pair.  The leading coefficients are fixed nonzero numbers, and
    the line at infinity has intersection order s.  For bounded q
    coefficients, the displayed three-root asymptotics in the candidate
    uniformly exclude off-diagonal collisions at infinity.  Near 0 and 1,
    the nonzero first odd jet makes the local normalization map injective
    away from the cusp point.

    More algebraically, use the incidence

        p(t)=p(t'), q(t)=q(t'),  t!=t'

    in L times P1 times P1, saturate by the off-diagonal ideal and remove
    the fixed cusp/infinity diagonal limits.  Add the tangent determinant
    equation for nontransverse pairs and a third parameter for triples.  The
    no-escape estimates and local branch injectivity make the resulting
    residual incidence proper over a neighborhood of every point of the
    endpoint-open locus.  Its projections are therefore closed there;
    equivalently, the constructible bad sets are Euclidean closed and hence
    algebraically closed.  This proves that the candidate's U is genuinely
    Zariski open, not merely analytically open.

4.  U is conjugation invariant and contains the original q.  A proper
    complex algebraic subset cannot contain the full real form of L, so U
    contains a real q_R; for dim L=0, q_R is the original (real) point.
    A nonempty Zariski open in an affine complex space is path connected,
    giving a piecewise smooth path q to q_R entirely inside U.  Along it the
    two cusp types and all residual transverse nodes remain fixed.  The
    projective degree is s and the normalization is P1.  The infinity delta
    is (s-4)(s-1)/2, so the total finite delta is s-1; the two cusps consume
    a+b and the remaining singularities are nodes.  This count is consistent
    but is not being used as a substitute for the incidence openness.

5.  The fixed infinity orders and line contact determine a constant
    embedded resolution tree.  The usual point-blowup/Puiseux algorithm has
    analytic centre sections: at a cusp the first nonzero odd jet is a unit,
    at a node one blowup separates the two transverse branches, and at
    infinity the fixed pair (s-3,s) together with the line contact s gives
    the same Euclidean sequence.  On a small path neighborhood the centres
    are disjoint.  Thus the successive blowups form a smooth proper family
    with a relative SNC divisor, including the labelled strict transform of
    the infinity line and the labelled branch sections.

6.  On this resolved family, the projection to the (real) path is a proper
    submersion on every SNC stratum.  Horizontal lifts tangent to all strata
    exist locally; a partition of unity preserves both tangency and
    projection to the path coordinate.  Compactness gives the flow.  Since
    the exceptional components and their crossing sections are labelled, the
    flow preserves each connected blowdown fibre.  The quotient by these
    connected fibres therefore gives a homeomorphism of

        (P2, C_q union L_infinity) -> (P2, C_qR union L_infinity),

    isotopic to the identity.  It restricts to the required homeomorphism
    of affine complements.  The infinity line is preserved as a set (and
    can be fixed pointwise in local line coordinates), so no hidden boundary
    term is introduced.  The isotopy preserves ambient orientation and hence
    positive branch meridians, normal peripheral tori, local subgroup
    inclusions, and the two endpoint branch labels.

The cited Parusinski--Paunescu PDF was inspected at the exact URL in the
candidate.  Its Theorems 2.1--2.2 justify local Puiseux-with-parameter
trivialization, while its projective algebraic Theorem 9.3 gives a relevant
stratified framework.  Those citations are not being used as a black box for
the global claim: the saturated incidence, relative blowups, tangent fields,
and connected-fibre descent above are the operative proof.

## Conditional suffix and non-claims

The ambient h is sufficient to carry the original Keller complement cover,
sheet set, retained tests, meridian orientations, and peripheral invariance
to the real target.  Applying C244--245 is therefore conditional only on
their separately reviewed actual-source interfaces; I did not promote or
re-audit those group/Euler claims here.  No deformed polynomial Keller pair,
universal member theorem, arbitrary non-coprime infinity, extra
multibranch singularity, or reducible divisor is claimed.

## Reopening condition

Reopen if a later packet replaces the saturated projective incidence by an
uncertified affine discriminant image, or if its infinity resolution only
counts contact orders without constructing labelled relative centres and
blowdown-compatible fields.  Under the present text, neither is a gap.
