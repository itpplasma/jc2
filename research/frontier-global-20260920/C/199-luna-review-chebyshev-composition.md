# Final composition v2: actual Keller sources with a quadratic nodal pair

Date: 2026-09-21.  Independent composition audit; scratch only.

## Frozen inputs

The prior composition report is preserved at
`luna-review-chebyshev-final-composition.md` (SHA-256
`91aceb669309439fbddc043ff5df7fcb0212047086c14c354944d5bb7af316bd`).
This v2 report incorporates the following new frozen evidence without
overwriting that report:

* actual-source adapter `codex-keller-source-boundary-interface.md`, SHA-256
  `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`;
* its independent review `luna-review-keller-source-boundary-interface.md`,
  SHA-256
  `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`;
* target review `luna-review-chebyshev-marking-v2.md`, SHA-256
  `c6a5ea405353b36a3aecbec85a3462390db585b373440214666538d741d2e03e`;
* immutable target repair
  `sol-chebyshev-node-marking-v3.md`, SHA-256
  `8725ba645d802c1a7f0a5ce1b1526c1183bf7a4de6d7a87bdf053f42aa081ea9`.

The original geometric adapter remains frozen at SHA-256
`9488e94a7890527b14ddf86cb1bb729a46472d851d3ea46322df8af84f3f842b`, and
the source/action consumer at SHA-256
`cf3977ef57bec66cb4cde32a53e207ffeb2eefafd4884b633ff98ef98a675ee0`.
C31 and C126 remain the exact blobs at research commit
`ea95f6789564ec3080c00603566768da4533685e`, with SHA-256 values
`426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0` and
`6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`.

I independently diffed v3 against v2.  The changes are exactly the reviewed
indexing correction (`X_{i+1}` is the left endpoint), the statement that
both endpoint stems give the same word, and the fibre-line wording.  No group
formula, section, positivity, or hypothesis was changed.

## Verdict

**PASS, at the stated family scope:** an actual polynomial Keller map whose
complete reduced nonproper support is a disjoint pair of irreducible nodal
curves with a common degree-two parameter coordinate and odd parameter degree
at least three is excluded.  The proof now uses the actual-source boundary
adapter, the corrected v3 target marking, and the frozen C31/C126 interfaces;
it is not merely conditional on abstract cover data.

This is not a claim about arbitrary Keller maps or arbitrary nodal unions.

## Exact hypothesis and transport chain

Let `F:A2 -> A2` have nonzero constant Jacobian, and let `D` be its **complete
reduced nonproper support**. Assume `D=C_1 union C_2`, where the components
are distinct irreducible affine curves with disjoint affine supports, both
have polynomial parametrizations in one common target coordinate system

    (p_i(t),q_i(t)),   deg p_i=2,
    deg q_i=r_i odd,   r_i>=3,

and every finite singularity is an ordinary node.

The quadratic adapter independently gives a polynomial target automorphism
`Phi`, a common odd `r>=3`, and the exact equality

    Phi(D) = D_+ union D_-,
    D_+={W^2-T_r(X)=1},
    D_-={W^2-T_r(X)=-1}.

There is no extra component in this equality.  For `F'=Phi o F`, polynomial
invertibility gives

    Nonproper(F')=Phi(Nonproper(F))=D_+ union D_-.

The generic field degree is unchanged, as is the nonzero-constant Jacobian.
The finite complement, its actual sheet set, normalization, retained labels,
and based meridian paths transport through the target isomorphism.  Thus the
source/action consumer and the v3 marking are in the same target frame; no
abstract quotient or reconstructed source has been inserted.

## Actual-source hypotheses are discharged

The fresh source-boundary adapter applies directly to this polynomial Keller
map.  Its reviewed chain supplies all previously conditional prerequisites:

* the Jacobian makes `F` dominant, etale, and quasi-finite;
* normalization in the source function field gives a finite normal `Y` and
  Zariski Main gives the actual open immersion `X=A2 -> Y`;
* affine Hartogs/normality excludes isolated points of `Y\X`, so the omitted
  locus is divisorial;
* over `A2 minus D`, completeness of the nonproper set gives
  `Y|_{A2\D}=X|_{A2\D}`, and the restriction is the connected finite etale
  cover of degree `mu` used by C31;
* resolving the same polynomial source at infinity and retaining the full
  reduced SNC boundary gives a plumbing boundary diffeomorphic to `S3`, hence
  connected with rational `H_1=0`, exactly the C126 boundary input.

The C126 tree argument then supplies finite missing-branch separation and the
actual retained-label complement disjointness.  These are not inferred from
the Chebyshev group presentation.  The target pair is reduced, so the
reduced-plane-curve condition in C31 is met.

### Degree-one edge case

The source consumer is stated for generic degree `mu>1`; this is not an
unproved omission in the final family claim.  If `mu=1`, the normalization
`Y` is the target `A2` itself.  The actual open immersion has no isolated
omissions, so if its complement were nonempty it would be a union of curves
`V(g)` for a nonconstant polynomial `g` (the target `A2` is factorial).
Then `g|_{Y\V(g)}` is a unit.  Under the isomorphism
`Y\V(g) ~= A2_source`, it is constant; density forces `g` to be that same
constant on all of `Y`, contradicting `V(g) != empty`.  Hence `Y=X`, and the
map is an isomorphism with empty nonproper set.  A nonempty complete pair
therefore forces `mu>1`, so the consumer's degree hypothesis is discharged
for the family under review.

## Original-source Euler identity

Write `r=2nu+1` and `m=r-1=2nu`.  Each Chebyshev component has normalization
A1 and exactly `nu` ordinary nodes.  For the affine curve and its smooth
stratum,

    chi(D_i)=1-nu,
    chi(D_i minus its nodes)=1-2nu.

The two supports are disjoint, so

    chi(A2 minus (D_+ union D_-))=2nu-1.

These are affine Euler characteristics; no projective infinity point is
counted, and the normalized value `1-nu` is not used for the smooth stratum.

Let `d_i` be the actual retained degree on the smooth locus of `D_i` and
`d=d_++d_-`.  C31 gives branch-retained sets of size `d_i`.  C126 gives
disjoint complements at each node, so its exact local fixed-sheet formula is

    n_(i,j)=2*d_i-mu.

There are `nu` nodes on each component.  C31 Euler additivity on the original
source `X=A2` is therefore

    1=(2nu-1)mu+(1-2nu)d+nu(2d-2mu)=d-mu,

and hence

    d_+ + d_- = mu+1.                                  (E)

The source complement is connected because it is a nonempty open subset of
the irreducible source plane, so the degree-`mu` monodromy action is
transitive.  No source-fibre connectedness or quotient-cover Euler count is
being assumed.

## Corrected target marking and action contradiction

The v3 packet gives the actual based presentation

    pi_1(A2 minus (D_+ union D_-))
      = F(q_1,...,q_m) semidirect F(s,t),

with `q_0=q_(m+1)=1` and the parity Nielsen actions required by the source
consumer.  It also gives the actual positive local branch pairs

    (s,q_i^(-1)s) for odd i,
    (t,q_i^(-1)t) for even i.

Since `m` is even, the four endpoint pairs are exactly

    (s,q_1^(-1)s), (t,q_2^(-1)t),
    (s,q_(m-1)^(-1)s), (t,q_m^(-1)t).

The independent target review found only the v2 prose/index defect and v3
repairs it.  Its infinity chart, fixed boundary section, holomorphic local
model, and same-frame stem calculation certify that these are actual
positive branch meridians, not merely outer-action words.  For `m=2` the
pairs repeat exactly as the consumer allows.

Applying C126's disjoint moved-support conclusion at the four actual nodes,
the endpoint recurrence and same-component conjugacy partition the transitive
`mu`-sheet set at both ends.  Thus

    |Fix(s)|=|Fix(t)|=mu/2.

The retained sheets for `D_+` lie in `Fix(s)`, and those for `D_-` lie in
`Fix(t)`, giving

    d_+ + d_- <= mu,

contradicting (E).  This uses no free-subgroup quotient claim, braid
classification, Nori inequality, or extra singularity sector.

## First bad bridge, surviving suffix, and non-claims

**FIRST BAD BRIDGE:** none within the frozen family statement.  The formerly
conditional C31/C126 source interface is supplied by the reviewed actual-
source adapter, and the v2 target repair is incorporated byte-identically in
the frozen v3 input.

The result does not cover extra nonproper components, intersecting curves,
nonordinary finite singularities, curves without the common degree-two
coordinate, or arbitrary nodal unions.  It does not assert unrestricted JC2.
It also does not import Suzuki or any source reconstruction/filling model.

Reopen only if the v3 target hash changes its endpoint words/frame, the
complete nonproper set is weakened to containment, the source map ceases to
be an actual polynomial Keller map, or a consumer drops the reduced-curve
and complete-boundary hypotheses.
