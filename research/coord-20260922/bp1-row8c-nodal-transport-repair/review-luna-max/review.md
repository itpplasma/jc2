# Fresh independent review: row8c nodal transport repair

Date: 2026-09-24

Review mode: independent proof audit.  This review is read-only with respect
to the author proof and all authoritative files.

## Frozen inputs

- Base commit: `ac36b41d138a18c1bd7b271cf16a739c26e01915`.
- Candidate proof: `research/coord-20260922/bp1-row8c-nodal-transport-repair/proof.md`.
- Candidate proof SHA256: `f540e1c9d860b3f881e3bf353ed67fc0e4a489c848a39c876de6db264e807596`.
- Candidate patch SHA256: `fa544d795330e97492831148ba633e5827e6ac4089cb9beb3c0dd5f37a4b82fc`.
- `freeze.json` records the same base and both candidate hashes.  Its listed
  Theorem A, C/126, actual-source, original nodal, Kummer-control, Fable-B,
  and R25 inputs were checked against their recorded SHA256 values.
- The shared branch advanced after this freeze to `4b125c70`; that later
  commit is not a review input.  Reproduction uses the frozen base above and
  the hash-pinned files.

## Verdict

**VERDICT: PASS-WITH-SCOPE (`INDEPENDENT-PASS-WITH-SCOPE`).**

**REVIEWED SCOPE:** The repaired implication is valid under the actual Keller
normalizer/source interface, Theorem A, and the C/126 branch-separation and
local-orbit hypotheses used by the proof.  It removes the old requirement
that the node be isolated from other components.  It retains the residue-one
prime M with e=3, the exact component-knot marking, and the positive +4
framing.  It does not identify this component fibre with an arbitrary Q54
JSJ fibre, and it does not produce a global polynomial A2 Keller example.

**FIRST BAD BRIDGE:** None inside that scope.  The first unsupported broader
reading would be either to omit the actual-source/full-SNC hypotheses or to
promote the component-knot fibre to a full-link/Q54 JSJ marking.  Neither is
claimed by the candidate.  The phrase “normal completion is the cyclic cover”
also needs the qualification recorded below: it is an orbit-cover statement,
not a claim that the whole Y-germ is smooth or globally equal to that chart.

## Independent reconstruction

### 1. Source adapter and the two node branches

The actual Keller normalizer is a normal integral domain finite over the
plane, with the etale open complement and the divisorial boundary required by
C/201--202.  Thus the irreducibility/density condition implicit in the
Theorem A review is satisfied.  Theorem A supplies pairwise disjoint,
analytically unibranch missing source components, each with normalization A1.

For the residue-one component M, the finite birational map
`M^nu -> C^nu` between smooth curves is an isomorphism.  With the candidate's
normalization

    gamma(t) = (t^2, t^3 - 3t),
    f(x,y) = y^2 - x(x-3)^2,

the node has the two distinct preimages `t = +sqrt(3)` and `t = -sqrt(3)`.
Consequently these are two distinct source points q+ and q- on M.  If another
component passes through the target node, its missing prime is a different
source point by the same actual-source separation.  It therefore cannot be
silently identified with M at either q+ or q-.

### 2. Multiple and tangential intersections

At a target point p, C/126 indexes the local orbit by the source point q over
p.  For q on the missing prime M, exactly one analytic target branch is the
missing branch beta_j(q).  Meridians of every other analytic branch act
pointwise trivially on the whole orbit O_q.  This statement is branchwise and
does not assume that the other branches are transverse: C/126's local
calculation fills the other branch meridians and works for multiple points,
tacnodes, and arbitrary tangencies among the remaining branches.

At q+ and q-, fill all branches except the distinguished smooth branch of C.
The local complement then has fundamental group Z, so its finite transitive
orbit action is a single cycle.  Using the C/126 local count

    |O_q| = e_q f_q + r_q,

with `e_q=3` and residue degree `f_q=1`, and using the one-cycle calculation,
gives `r_q=0` and `|O_q|=3`.  Hence the selected orbit is exactly the
three-sheet cluster S_M.  A branch belonging to a different component may
cross or be tangent at p, but its meridian is one of the pointwise-trivial
meridians on this M-orbit.  This is precisely the hypothesis needed when a
tube disc crosses that branch.

After quotienting to this orbit cover, the local one-branch cover is the
standard cyclic order-three cover, represented in suitable coordinates by
`(s,w) -> (s,w^3)`.  This use is local and orbitwise; it does not assert a
global parametrization of Y or smoothness of every source germ.

### 3. One tube, all punctures, and the longitude

The candidate's section is

    n(t) = (1/3, t/2),    Phi(t,z) = gamma(t) + z n(t).

Direct differentiation gives `det(gamma'(t),n(t))=1` and
`det(D Phi)=1-z/6`.  A sufficiently small positive tube is therefore embedded.
The tube is punctured at the node preimages and at every finite intersection
of C with the other components.  The remaining compact parameter pieces can
be connected through one positive-real normal section, with separate small
charts near the two node preimages.  No tube chart is pushed through the
node itself.

For each deleted parameter value, the section loop bounds the image of a
small parameter disc at fixed positive normal coordinate.  The disc avoids
the distinguished smooth C branch.  It can meet other target branches, but
their meridians act identically on O_q by C/126, so the disc bounds after
passing to the selected orbit action.  This includes ordinary crossings,
multiple intersections, tangencies, and the opposite branch at each node.

The same section and connector system is used for every puncture.  Therefore
the resulting whiskered loop factors are identities on one fixed outer
cluster S_M; no independent rewhiskering or conjugacy choice is being hidden.
The product relation on the punctured A1 parameter line then gives

    rho(lambda_R)|S_M = identity,

where lambda_R is the outer component longitude.  The Fable-B control shows
why all cross-component punctures must remain in this argument; the candidate
keeps them and invokes C/126 rather than deleting them.

### 4. Exact positive framing

Substitution into the explicit defining polynomial gives the exact identity

    f(Phi(t,z)) = z*((1-z/12)t^2 - 3 + (2/3)z - z^2/27).

Thus a large t-circle at fixed positive z has component longitude degree 1,
and the normal meridian has linking/framing contribution 2.  The positive
weighted fibre representative has leading term

    ((1+eps)^2 - 1) R^6 exp(6 i theta),

with lower terms of degrees 4 and 2, so its component-knot linking is 6.
Consequently, on a thin torus chosen around this component knot,

    h_C = lambda_R m^(6-2) = lambda_R m^4.

The local order-three orbit makes `rho(m)^3=1`, hence `rho(m)^4=rho(m)`.
Together with the longitude identity this proves

    rho(h_C)|S_M = rho(m)^4|S_M = rho(m)|S_M.

The thin torus computes the stated component-knot marking.  It does not
compute a full-link or Q54 JSJ fibre marking, which remains outside scope.

### Independent algebra check

I replayed the displayed polynomial calculation independently: the two node
parameters are `+sqrt(3)` and `-sqrt(3)`, both node branches have nonzero
tangent, `det(gamma',n)=1`, and `det(D Phi)=1-z/6`.  Symbolic expansion returned
exactly the displayed formula for `f(Phi)`.  The section and weighted-fibre
leading winding degrees are 2 and 6, respectively, and the filled one-branch
orbit has cyclic order 3.  These checks are algebraic confirmations of the
framing and local-order inputs; they do not enlarge the source-qualified
scope.

## Comparison with the reviewed controls

- The original isolated-node theorem and its independent review verify the
  frame, local cyclic cover, tube, and +4 calculation.  The present repair
  replaces node isolation with the actual Theorem A/C126 same-prime orbit
  separation and keeps the extra intersection punctures.
- The Fable-B crossing control invalidates dropping a cross-component
  puncture merely because a retained inverse curve is etale away from its own
  branch.  The candidate does not make that move; it proves triviality on the
  selected M-orbit using C/126.
- The Kummer node-meeting control realizes the local two-branch incidence and
  e/f data, but has no actual Keller source, Theorem A, or C/126 labels.  It is
  therefore a target control, not a refutation of this source-qualified repair.
- The R25 target-only control still blocks a Bezout/conductor isolation claim;
  the present proof uses source separation and local monodromy instead.

## Scope and conditional suffix

The result is conditional on the actual Keller source interface, the full
C/126 boundary hypotheses, and the supplied Theorem A application.  If any
of those hypotheses is removed, this review does not transfer the conclusion
to an arbitrary plane divisor or an arbitrary topological cover.  The valid
conditional suffix is the exact component-knot action identity above; no
global A2 polynomial realization, JC2 conclusion, or Q54 identification
follows.

## Unnecessary dependencies and reopening condition

No claim here requires a new projection-degree argument beyond the retained
degree-(2,3) normalization and residue-one hypothesis.  The Kummer and R25
files are useful hostile controls but are not proof inputs.  The decisive
inputs are the actual-source interface, Theorem A, C/126, and the explicit
local/tube calculation.

Reopen this verdict if the author changes the distinguished branch, drops a
cross-component puncture, uses a different connector for different deleted
loops, asserts a full-Y smooth cyclic chart rather than the orbit quotient,
or claims Q54/full-link marking.  A change to any of those bridges requires a
fresh frozen review.
