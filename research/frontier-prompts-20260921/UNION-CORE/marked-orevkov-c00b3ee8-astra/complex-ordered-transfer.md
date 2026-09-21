# Complex continuation across finite contacts in the immersed ordered family

21 September 2026. **AUTHOR-CONDITIONAL: uses the frozen author-level real
endpoint below.** This is a complementary marked-quotient handoff, not a rewrite
or an independent review of the concurrent ordered-multicore proof.

## Exact statement and evidence split

Fix h>=2, r>=2 and complex numbers a_1,...,a_h satisfying

    a_i != 0,           a_i^2 != a_j^2 for i!=j.                (A)

Let the ACTIVE support B of an original Keller source be exactly the union
with actual finite birational normalizations

    x=a_i+t^r,      y=t*(t^r+(1+1/r)*a_i).                      (1)

The remaining complete nonproper components may be inactive with arbitrary
geometry, within the original C/287 A1-normalized source interface.

**Conditional conclusion.** Accepting only the geometric Theorem A of the
frozen ordered-multicore author packet at strictly positive real centres and
k=1, the original source has degree one and all four polynomial inverse
identities. This covers every complex parameter satisfying (A), including
finite intrinsic/mutual contact collisions. It is not obtained by making the
original centres real through a target coordinate change.

The new argument (sections 1--4 below) proves the marked Orevkov continuation
and its original-source composition. The real endpoint's ordinary generation
is a separate AUTHOR-PROOF dependency, not an independently reviewed theorem.
Failure of that dependency must not affect `proof.md`, which does not use it.

Frozen incoming dependency, read in full at main
`663c97d4ea4dd23cf8ffb4f0befede356b5a90ad`:

    research/frontier-prompts-20260921/UNION-CORE/
      ordered-multicore-c00b3ee8-astra/proof.md

Theorem A and sections 3--5 construct ordinary generation by the local groups
at (a_i,0) for nonnegative ordered real centres and general coprime r>k>=1.
Here only STRICTLY POSITIVE centres and k=1 are consumed. Its node-crossing
case, optional zero-centre case, source Euler application and any independent
complex-centre assertion are not needed. The file's exact blob is recorded in
review-freeze.json after the connector read; its pending review is preserved.

## 1. The entire allowed family is finite birational and immersed

Writing (1) as y=t*(x+a_i/r), its reduced equation is

    y^r=(x-a_i)(x+a_i/r)^r.                                  (2)

The parameter is integral by t^r=x-a_i; in the function field

    t=y/(x+a_i/r).

This division is solely a function-field proof of birationality, not a source
coordinate change. Normalization is therefore A1. The derivatives of (1) are

    r*t^(r-1),       (r+1)*t^r+(1+1/r)*a_i.

They never vanish simultaneously under (A). Every analytic branch is smooth,
including those at the intrinsic ordinary r-fold point (-a_i/r,0). No smoothness
of the WHOLE reducible divisor at an intersection is claimed.

The coefficient of x^(r-1) in the polynomial on the right of (2) is
-(r+1)*a_i^2/(2r). Thus a_i^2!=a_j^2 also proves that the component equations
are distinct. These arguments hold at all intermediate parameters satisfying
(A), with no coprimality, coefficient genericity or finite test assumption.

## 2. Proper continuation with a negative first separation

The allowed parameter space is the complement in C^h of the finitely many
complex hyperplanes

    a_i=0,       a_i-a_j=0,       a_i+a_j=0.

It is path connected. More explicitly, between two allowed points a complex
line through them meets each excluded hyperplane in at most one point unless
parallel to it; it cannot be contained in a forbidden hyperplane because the
endpoints avoid them. Choose a path on that line bypassing the finitely many
intersection points. Its compact image admits finitely many analytic deformation
segments. In particular every (A) parameter can be joined to the strictly
positive endpoint a_i=i, with global component labels retained.

This path is not presumed to preserve infinity merely because it preserves
labels. Its tails are calculated as follows. The r roots over a large x are

    y_(i,zeta)=zeta*x^(1+1/r) (1-a_i/x)^(1/r)(1+a_i/(r*x)),
    zeta^r=1.

Let alpha=1/r. The binomial expansion gives

    (1-a/x)^alpha (1+alpha*a/x)
       =1-alpha*(alpha+1)*a^2/(2*x^2)+O(x^-3).               (3)

All nonnegative parts are IDENTICAL for matching zeta on different components.
For the same zeta and i!=j the first difference has exponent 1/r-1<0 and
coefficient -zeta*(r+1)*(a_i^2-a_j^2)/(2*r^2). Along a compact path in (A),
these coefficients are uniformly bounded away from zero. Different zeta roots
already differ at the positive leading exponent 1+1/r. Therefore, for large
|x|, every pair is separated by at least

    c |x|^(1/r-1),        c>0 uniform on the path.             (4)

The root parameter velocities are bounded by C|x|^(1/r-1), since both the
leading term and the cancelled next term in (3) are parameter-independent.
Use disjoint fibre disks of radius epsilon|x|^(1/r-1), with epsilon<c/3,
and cutoff vector fields having the actual root velocities at their centres.
This gives the literal proper tail isotopy used in the main paper. The disks
SHRINK at infinity, but the velocities shrink at the same rate; their ratio is
uniformly bounded. Horizontal velocity is zero and the vertical field is
bounded over the compact path. It has complete flows there. The sum of the
fields is well defined when x monodromy permutes the roots. No disk is replaced
by another solely on the basis of the punctures it encloses.

Over bounded x the finite monic equations bound t and y uniformly. The unchanged
normalization domains and finite birationality give local-component preservation
at every finite singularity, as in `proof.md` section 5. Thus the whole path is
an LCP deformation with proper exterior isotopy, even at finite contact walls.
The marked NN01 boundary-pushout argument proves a component-meridian preserving
isomorphism of Orevkov quotients between the original complex union and the
positive real endpoint. It does NOT prove a whole-complement-group isomorphism.

## 3. The exact real-endpoint input and the source composition

At the strictly positive endpoint, the incoming Theorem A supplies full local
groups at (a_i,0) which ordinarily generate the complement. For k=1 those points
are smooth and belong only to their respective components: the other factors
(a_i-a_j)(a_i+a_j/r)^r are nonzero for positive distinct centres. Each local
group is cyclic, generated by a positive component meridian. The endpoint
complement, and hence its Orevkov quotient, is therefore generated by h such
meridians, one per component.

Transfer THAT WHOLE tuple back by the marked quotient isomorphism. By section 1
the original active components are immersed, so `proof.md` Lemma 2.1 proves
that the original source action factors through this quotient. The tuple images
are conjugate to the original component meridians, with the original support
sizes s_i. They ordinarily generate the original transitive permutation image.
The ORIGINAL C/288 ledger gives sum s_i<=mu-1, forcing a common fixed sheet and
contradicting mu>1. `proof.md` section 8 then supplies each inverse identity.

Neither source fibres nor a plane Euler characteristic are assigned to any
intermediate parameter. Extra inactive components are handled by identity-
meridian deletion on the original source before using the quotient. The argument
needs no continuation of an entire normal-tube diagram from the real endpoint.

## 4. What this adds and what remains

This family violates the NS condition of the main theorem: matched roots have
identical nonnegative parts. The quantitative negative-tail calculation (3)--(4)
replaces that hypothesis for this explicit path. The original centres may be
arbitrary nonreal complex numbers and can have finite coincidences such as

    a_i=-a_j/r,

where one component's selected point meets another component's intrinsic
multiple point. Condition (A) permits this for r>=2. It is no longer necessary
to construct isolated selected cores at those ORIGINAL points: the marked
quotient transfers a generating meridian tuple, and only the original support
cardinalities enter the consumer.

Opposite-centre walls a_i=-a_j are NOT included. At those walls the coefficient
in (3) vanishes and the first separation moves to a later exponent; no proper
continuation through that infinity change is proved. A zero centre also makes
the normalization nonimmersive and invalidates the source factorization used
here. Values k>=2 are not silently included: their selected branches can be
cusps with nonabelian local source images. The A5 control in `controls.md`
shows why zero defect alone cannot supply the missing factorization.

All r>=2 and h>=2 and every parameter satisfying (A) are treated by the formulas,
not by finite enumeration. The scope remains a structural class; no arbitrary
normalization or universal branch-support theorem is supplied. Fresh review of
both the marked continuation AND the incoming real endpoint is required.

## Execution and review notes

`check_complex_transfer.py` checks the derivative/resultant, finite Puiseux
coefficients, allowed finite-contact collision, opposite-centre higher contact,
zero-centre failure and ordinary local-generator implication in exact finite
samples. It does not certify topology, the incoming endpoint or universal source
applicability. The main NS theorem remains logically independent of this appendix.
