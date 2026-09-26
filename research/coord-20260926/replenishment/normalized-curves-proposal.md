# Low-priority new-mechanism proposal, 26 September 2026

Read-only strategy and author mathematics; no controller promotion. Base inspected:
`8d79d4c75b1371c08145689836c485408e20c8ab`, tracked patch SHA256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Read target, lead synthesis, mathematical contract, current status, and the
25 September strategy synthesis. Read the archived iteration packet at
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.
This is not a literature novelty claim. No bounded-degree hypothesis is used.

## A. Exact candidate lemma: no degree loss on an A1-normalized curve

Let F:A2_C -> A2_C be polynomial and étale, and let C be an irreducible
closed curve whose normalization is A1. Let D be the reduced closed image
F(C). Then the induced morphism C^nu -> D^nu is an isomorphism.
This DOES NOT say C -> D is injective: distinct points can acquire a node.

Author proof:
1. Write the normalization parametrization gamma=(a(t),b(t)). At least
one coordinate of F gamma is nonconstant, since F is quasi-finite. A
nonconstant polynomial p(t) makes t integral over C[p(t)]; therefore
F gamma:A1 -> D is finite and surjective. The induced normalization map
h:C^nu -> D^nu is finite and surjective.
2. Put E=F^{-1}(D)_red. Since E -> D is the base change of the étale map
F, E is already reduced and étale over D. The component C is a component
of E (both have dimension one).
3. The finite morphism E x_D D^nu -> E is its normalization: its source
is smooth, because it is étale over the smooth curve D^nu; it is finite
and birational on every component, checked over the dense smooth locus
of D. The component C^nu -> D^nu is consequently étale. Component
selection occurs AFTER normalization, so crossing components of E cause
no open/closed-component mistake.
4. D^nu is a smooth affine rational curve dominated by A1. Its smooth
projective completion is P1. It has exactly one point at infinity: it
has at least one because it is affine; if it had two or more, its ring
would have a nonconstant unit, pulling back to a nonconstant unit of
C[t]. Thus D^nu is A1.
5. The finite étale map h:A1 -> A1 is given by a polynomial with no zero
of h'; in characteristic zero h is affine linear. This proves the claim.

Independent audit targets: step 1 finiteness after normalization; step 3
componentwise birationality when E is reducible; step 4 the unit argument.
An alternative proof of step 4 uses extension A1 -> D^nu to a surjective
map P1 -> smooth completion and the fact that every point at infinity
must have all preimages in the singleton infinity of A1.

Difference from archive: the archived equation a(C)=r*a(F(C)), with
 a(C)=1+deg gcd(a',b'), proves only bounded products of normalization
degrees and eventual r=1. The normalization-base-change argument proposes
r=1 at EVERY step. The stronger statement requires fresh review. It may
be standard; it is still a concrete sharpening of that packet's interface.

## B. Exact candidate conductor increment

For a reduced affine plane curve Z define delta_aff(Z) as the sum of
lengths of O_(Z^nu)/O_Z over finite singular points. With C,D as above,
identify their normalization parameters using h. For each z in D and
branches beta of C at points of F^{-1}(z) cap C, F takes beta isomorphically
as an analytic branch germ onto a DISTINCT branch of D at z. Then

 delta_aff(D)-delta_aff(C)
 = sum_z sum_{unordered pairs beta,beta' lying over distinct source points}
       I_z(F(beta),F(beta')) >= 0.                         (B1)

Proof skeleton: the plane-curve formula delta(union branches) equals the
sum of individual-branch deltas plus all unordered pairwise intersection
multiplicities. Étaleness preserves each branch germ and pairwise contact
for branches based at the SAME source point. The normalization isomorphism
makes every target branch appear exactly once. Subtract. The surviving
terms are precisely the newly identified branch pairs. All sums are finite.
No infinity contribution is silently included in delta_aff.

Iterating C_n=F^n(C) gives an EXACT nondecreasing affine-conductor sequence.
Equality holds precisely when F:C_n -> C_(n+1) identifies no distinct
points. This is more data than the derivative gcd, scalar curve degree,
or a prescribed local jet: it remembers the global equivalence relation
on the common normalization A1 and every contact between equivalence classes.

Hard gap: nonproperness of F does not yet force ANY collision on a specified
nonproper-value component or its orbit. Even unbounded positive increments
need an independent upper bound before giving a contradiction. Hénon
iterates can move degree/genus defect to infinity; degree growth alone is
not such a bound. Do not announce this as a JC2 obstruction.

## C. Six screened pivot cards

1. **Normalized forward-curve rigidity** — VALUATIVE_DYNAMICS.
Claim and maps: lemma A for every actual A1-normalized nonproper component
and every iterate F^n. Source admission: entire polynomial F, étaleness
on every finite point, actual normalization parametrization. First bridge:
fresh audit of normalization/base change. Quick falsifier: explicit étale
polynomial F and primitive polynomial curve with normalization map degree>1.
Control exclusion: rational H7 and torus T omit affine points and do not
supply an étale map on the entire parametrized A1. Require the exact
removed parameters, not merely the label 'nonpolynomial'. Novel delta:
strengthens the archived eventual-degree-one interface; no scalar growth
or local volume identity can prove componentwise normalization étaleness.

2. **Collision-conductor cocycle** — VALUATIVE_DYNAMICS.
Claim: B1, with every finite analytic branch retained. First bridge after
B1: prove a collision on an actual escaping component, or exhibit a carrier
where no such collision is forced. Quick falsifier of a claimed forcing
lemma: an explicitly marked carrier with zero new pair identifications.
Tests: compute both sides on polynomial curve maps with an intentional
node merger, a cusp, a tacnode and pre-existing multiple branches. These
non-Keller tests validate the formula only when the local map is étale at
every relevant point. Difference: nonlinear partition/contact data, not
only number of branches or degree. Admission status: exact identity may
survive; collision forcing is OPEN, not a queued theorem claim.

3. **Periodic-curve equivalence-relation rigidity** — VALUATIVE_DYNAMICS.
Scoped claim: if F^m(C)=C set-theoretically, B1 implies no new point
identifications anywhere in the finite orbit; F^m|C is an isomorphism.
The induced normalization automorphism t -> at+b preserves the complete
finite singular-parameter set and all branch contact data. If that set
has at least two points, some further iterate fixes its points (finite
permutation), and an affine automorphism fixing two points is the identity.
First bridge: no evidence forces periodicity of a nonproper curve; do not
assume it. Quick falsifier: construct a singular periodic-curve control
satisfying the same map data; determine whether fixed restriction provides
any additional source consequence. Difference from scalar dynamics: this
is a pointwise curve identity conditional on a finite orbit. It is a
narrowing, not a universal finite-orbit theorem.

4. **Finite branch-identification data before infinity budgets** —
G14_GLOBAL_INPUT / B0_NEW_GLOBAL_INPUT, separate consumer jobs only.
Task: on an ACTUAL source curve, form the finite equivalence relation on
its normalization, with complete local conductor ideals and pairwise
contacts. Ask whether the G14 fold comparison or B0 factor gluing needs
this algebra rather than only its total length. Exact datum:
 O_C subset nu_*O_(C^nu), with its multiplication and conductor, transported
by the original F; not a freshly chosen finite length module.
First bridge: identify the actual curve and prove its map is a restriction
of F; the G14 normal-section map is not automatically such a restriction.
Quick falsifier: two realizations with identical complete conductor algebra
and distinct permitted fold values. The card stays deferred until that
adapter exists; no new scalar discriminant rewrite is admitted.

5. **Transported-mark groupoid instead of pointwise stabilizers** —
SOURCE_AUTOMORPHISM.
Exact task: for phi in Aut(A2), compare marked source (F,M) with
(F composed phi, phi^{-1}M), transporting actual valuations, branches,
residue maps and consumer equations. Establish a naturality square for
ONE named consumer; then state exactly which of its marks must remain
literal and which are intrinsic. Quick falsifier: a consumer equation
whose literal R-subring or chosen projection cannot be transported.
First gap: a useful one-sided canonical selection after lawful transport;
no decrease on every bidirectional move is claimed. Difference: the old
full-chart stabilizer is zero and finite-jet stabilizers cycle; here the
object is a groupoid of marked presentations, not a larger stabilizer.
This may remove an artificial restriction but supplies no normal-form
exclusion. Avoid seven cosmetic variants of 'change the coordinates'.

6. **Two-coordinate polynomialization certificate on one resolution** —
NEWTON_SOURCE_MARKS / OPEN_SURFACE, separate consumer jobs only.
Exact task: retain on ONE smooth completion the morphisms x,y to P1,
all blowup centres/proximity relations, the original open A2, and the
pullbacks of P,Q. Their generic fibre classes satisfy L_x^2=L_y^2=0,
L_x.L_y=1, but the certificate must include actual sections and their
basepoint clusters, not just this intersection matrix. Reconstruct both
zero-fibre links and the complete nonproper support from this same data.
First gap: deriving a restricting effectivity/section condition not already
encoded by polynomiality. Quick falsifier: run H7 and T through a full
resolution and locate their exact affine pole divisor; an infinity-only
certificate accepting them is rejected immediately. H5 must fail actual
two-coordinate polynomialization, not merely a numerical rank check.
Difference: explicit algebraic sections and proximity centres; equal dual
graphs or ledger entries are insufficient. This is a certificate/interface
pilot, not a proposed proof of algebraicity from a negative-definite graph.

## D. One coherent seven-job package worth fresh screening

Package `normalized-curve-collision`, consumer VALUATIVE_DYNAMICS.
All jobs keep the original unrestricted Keller source; there is no degree
cutoff, surrogate source, priority score, or worker self-promotion.
Do not split this into seven packages or count routine coefficient variants
as distinct ideas. Jobs 1-4 are useful theorem/audit capsules; 5-7 explicitly
probe the still-open producer rather than presuming it.

1. `normalization-basechange-proof`: independently prove/refute A for
reducible E=F^{-1}(D), singular C,D and every finite branch. Return the
first invalid bridge or a complete proof; negative oracle is a degree>1
map on normalized A1 curves. Check the archive for prior stronger scope.
2. `rational-control-adapter`: for H7 and T, take explicit parametrized
curves whose images are nonconstant and compute where the rational map
is undefined or not étale; identify the exact removed finite parameter
preventing the finite-étale-A1 argument. Also use an everywhere polynomial
nonconstant-J map such as (x^2,y) on the x-axis to force normalization
degree2 and verify the derivative/étaleness hypothesis detects its failure.
3. `conductor-cocycle-proof`: independently derive B1 using the complete
normalization algebra and the plane-branch delta formula. Treat nodal,
unibranch and mixed multibranch germs; distinguish contact from intrinsic
branch excess. Reject any expression counting only derivative gcds.
4. `periodic-source-curve`: prove the precise conclusion in card3,
including isomorphy of the singular curve, not merely its normalization.
Determine the residual with zero or one singular normalization parameter.
Do not infer periodicity or import a line theorem for a singular curve.
5. `escaping-orbit-collision-producer`: for an actual nonproper component
D with normalization A1, determine whether mu>1 forces any pair of
normalization parameters to merge under some F^n. If not derivable,
isolate the missing intersection of the off-diagonal fibre product with
D_n x D_n; dimension counts alone do not force intersection in affine space.
6. `infinity-compensation-control`: compute exact degree and finite/infinite
delta for a fixed cuspidal curve under a Hénon automorphism, parametrized
symbolically by the iterate recurrence. Use it to refute any alleged
finite-conductor bound based only on plane degree or invariant branch
semigroups. Find a different bound only if it uses mu>1 and actual source
nonproperness. This is a uniform recurrence target, not a large numeric run.
7. `same-source-consumer`: combine only proved outputs 1-6 and state the
weakest additional producer that would exclude one surviving dynamical
class. Compare with the archived r-product bound and retire duplicates.
A result of 'degree-one orbit with no forced collision' is a precise
narrowing/block, not an inverse theorem. Fresh independent Luna review
is required before any controller promotion of A or B1.

## E. Bank screening and anti-duplication schema

Every idea record should contain:
 id, lane, consumer, mechanism_family, exact_claim, source_objects,
 maps_and_directions, hypothesis_used, first_unsupported_bridge,
 quickest_falsifier, hostile_controls, nearest_retired_inference,
 difference_from_that_inference, next_information_target,
 scope_if_successful, nonclaims, admission_state.
No numerical ranking, success probability, job score or per-lane quota.
Idea-bank entries are not ready jobs and do not count as mathematical
progress. Suggested admission states are `unexamined`, `control_failed`,
`duplicate`, `adapter_missing`, `bounded_test_ready`, `fresh_review_needed`.

Use a semantic duplicate key:
 (consumer, source object, claimed implication, missing hypothesis,
  distinguishing observable).
Changing theory names, coefficients, projection direction, contact order,
review role or software is not a new mechanism if this key is unchanged.

For hundreds of candidate entries, meaningful diversity axes are:
- source object: an actual curve, its normalized branch partition, complete
  normalization algebra, original polynomial pair, paired coordinate
  pencils, or full finite-map/source inclusion;
- operation: pullback, image, normalization, conductor comparison,
  transported coordinate change, finite base change, actual contraction;
- output: exact lemma, source adapter, excluded subclass, scoped no-go,
  explicit control, or one named missing external theorem;
- lost datum being restored: finite affine poles, analytic branch identity,
  pairwise contacts, retained/missing labels, multiplication in a conductor
  algebra, source sections, or a full nonabelian attaching map.
Cartesian products are prompts for brainstorming, not automatically
independent ideas. A strong entry has a specified equation and falsifier;
a weak entry just names a mathematical domain.

Immediate bank rejection: another local volume recurrence, scalar
norm/Fitting rewrite, degree sequence, arbitrary finite-jet stabilizer,
one-prime theorem applied to many primes, infinity-only topological battery,
or a carrier with no exhibited polynomial source map. Revive only if the
entry names a new prerequisite defeating the exact recorded obstruction.

Result: six pivot cards, ONE mathematically concrete package. The first
three share one developing mechanism and should not be counted as three
independent proposed proofs. No universal obstruction or terminal result
is claimed. Cards4-6 remain adapter/interface candidates, not ready proof
packages. The important new test is whether normalization rigidity plus
the COMPLETE finite branch-identification cocycle can force a collision
on the actual nonproper orbit; if it cannot, retire that producer rather
than manufacture hundreds of conductor-named variants.

### Explicit hostile control separating the new lemma's hypothesis

For T(x,y)=(x^10/y,y^2/x^9), J_T=11 on (C*)^2, take the primitive
polynomial curve gamma(t)=(t,t^10). Its source normalization is A1.
For t != 0,

 T(gamma(t))=(1,t^11).

Thus the extended parametrization of the image line has normalization
degree ELEVEN. The sole missing source parameter is t=0: T is undefined
at gamma(0)=(0,0). The map t -> t^11 is étale on C* and ramifies at precisely
the removed finite parameter. This is an exact control, not merely the
observation that T is rational. It preserves constant Jacobian on its
actual open domain and defeats any attempted extension of lemma A from
whole-plane étaleness to étaleness only on a dense open of the curve.
It also shows why transporting only generic divisorial data misses the
normalization-base-change obstruction. No software calculation is needed:
the exponents are 10-10=0 and 20-9=11, and gamma is primitive because its
first coordinate is t. Record this control in the eventual review packet.
