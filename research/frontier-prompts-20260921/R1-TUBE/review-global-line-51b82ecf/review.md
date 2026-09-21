# Independent proof audit: global missing-line reduction

Date: 21 September 2026. Reviewer: fresh Luna Max reconstruction.

## Frozen input and source passport

The review was frozen at jc2@51b82ecfd4c577a14b622ad4ccfa2c08cd68f9e0
(origin/main agreed at review start). The worktree had unrelated dirty paths
scripts/README.md, scripts/gate.py, and
research/r24-common-prefix/global-prefix-verification.json; none was edited.
No PLAN, graph, route ledger, or author packet file was edited.

Reviewed mathematical files and SHA-256 digests:

* source-equality-04b870fa-astra/proof.md:
  14e7c4bd0d3a7f244e71eb03786586ff81fe31119c5c58e9ad540e8ca67eaa52
  (Git blob a8558e4c9406377d6f2f6934d29f9a583833ccaf; Sections 5--7
  were new to this review, while Sections 1--4 were checked against the
  existing scoped review).
* global-line-reduction.md:
  f0e220e640a72a384d3e4cd0aa27bb039020efd0be15866141af447f6768cf45
  (Git blob f45135d96a8eb8c921cbe779a37d6ff9f3c587cf).
* local-normalizer.md:
  3e0c56e5fe563281174f782cae1d661588ec4e3d21b22236d8e35ecdf0ac2ced
  (Git blob cd9bb273768f1a657691c8fcca858b40a0bf8102).
* global-control.md:
  d5e446916d148946b4ba63d59304f8b06c939623443e12210bc58c40bbac5acc
  (Git blob 3aad35f9563cb763d0f2ee2487cd8b13ca688ac8).

The direct reviewed dependencies were read at their current repository blobs:
C31 426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0,
C126 6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065,
C201 1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be,
C202 ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb723d,
and C287 0cdd83ccdd375743d361b5ec4d14ff4182b9513d, together with its C288
reviewed Sections 2--4 scope. The existing review of proof.md Sections 1--4
was also read and its exact scope was preserved.

The external theorem was read in the primary PDF A. Borisov, O. Gabber and
A. Vasiu, On endomorphisms of affine spaces and the Jacobian problem,
arXiv:2609.05746v1, Theorem 11.2(5), pp. 52--54, and Corollary 11.4(1),
p. 55: https://arxiv.org/pdf/2609.05746. The theorem is imported, not
claimed as an original or novelty result.

## VERDICT

**PASS, with the exact scope below.** I found no unsupported load-bearing
bridge in the requested imported-theorem, equality/residue-one, local-cover,
or nonclaim audit. The result is a valid source-native reduction of the
odd-\(v\) equality residual to \(v=1\), conditional on the actual-source
equality premises in proof.md Sections 5--7 and the actual local-cover
identification in local-normalizer.md. It is not a universal R1 producer or
a JC2 proof.

## REVIEWED SCOPE

The audited implication is

    actual Keller source
      + complete irreducible A1-normalized divisor
      + N >= 1 ordinary nodes and one multiplicity-two unibranch point
      + Sections 1--4 source identity and C126/C31/C287 hypotheses
      -> mu=2e, one residue-one missing prime, local cusp exponent (2e-1)v
      -> actual local normalizer germ (C^2, z^2=u^v)
      -> missing curve is A^1 by the affine-normal-surface theorem
      -> v=1 and h=e-1, mu=2h+2.

The global permutation-image, Picard/canonical, and graph-complement controls
were checked as conditional suffixes and nonclaims; they are not needed for
the v=1 deduction.

## A. Imported affine-line theorem and actual-source adapter

The primary source states, for a connected affine normal surface over K with
an open embedding A^2_K -> Y whose complement is irreducible, that the
complement is isomorphic to A^1_K (Theorem 11.2(5)). Its componentwise
version (Corollary 11.4(1)) states that every connected component of the
complement is irreducible and isomorphic to A^1_K. The paper's hypotheses
are satisfied over K=C; no Jacobian-conjecture conclusion from that paper is
being imported.

For the intended source, put R=C[P,Q], S=C[x,y], L=Frac(S), and let A be
the integral closure of R in L. The nonzero constant Jacobian makes S -> R
dominant and etale, hence quasi-finite. Zariski's Main Theorem gives the
actual open immersion X=Spec(S)=A^2 -> Y=Spec(A), and normalization
finiteness gives a finite map Y -> Spec(R). Since A is a domain, Y is
connected, normal, affine, and two-dimensional.

The C201/C202 actual-source interface supplies the needed no-isolated-omission
statement and the literal equality X=Y minus the reduced missing divisor.
In the equality case there is exactly one missing prime M, so the reduced
complement is irreducible. Thus Theorem 11.2(5), or equivalently the
one-component use of Corollary 11.4(1), gives

    M_red is an A^1 and is nonsingular as a curve.

This is a conclusion about the source missing curve. It does not say that
the ambient Y is smooth, that the finite image curve is smooth, or that a
residue map to the target normalization has degree one. Distinct complement
components are disjoint because distinct connected components cannot meet;
that stronger multi-component observation is not needed below.

No hypothesis was silently added about a coprime coordinate-degree pair, a
canonical cap, a fibration slope, or the target cusp. The required source
interface is the actual finite normalization/open plane and its no-isolated-
omission condition.

## B. Equality and residue-one audit

The existing independent review of proof.md Sections 1--4 validates, at its
stated actual-source scope, the identity

\[
  \mu-1=e+I J-L,\qquad I=1,
\]

in this one-component node-plus-one-multiplicity-two case, with
J=e-c, c=sum_j f_j >= 1, and L >= 0. Here f_j are the actual residue
degrees of the generic missing primes over the component. This is an
identity of the actual source cover, not an abstract permutation passport.

At every ordinary node the independently reviewed C284--C285 consumer gives

\[
  \#F^{-1}(\mathrm{node})=2d-\mu=d-e\geq0,
\]

so d >= e. Substitution in the source identity gives

\[
  d-1=J-L=e-c-L.
\]

Therefore

\[
  e-1\leq d-1\leq e-1,
\]

and equality forces

\[
  d=e,\qquad \mu=2e,\qquad c=1,\qquad J=e-1,\qquad L=0.
\]

The step c=1 implies residue degree one is valid because the generic source
calculation is c=sum_j f_j, with every f_j >= 1. Hence there is exactly one
missing prime and its residue degree is one; its normal index is e. This does
not use the false shortcut “one local point implies residue degree one.”

The e=1 exclusion is also valid at this scope: then the irreducible component
meridian has trivial image. Meridians of an irreducible affine plane curve
are normally generated by one smooth meridian, so the connected complement
cover would have trivial monodromy and degree one, contrary to mu=2. This
uses irreducibility and connectedness; it is not a claim for a reducible
divisor or an abstract disconnected cover.

The unique residue-one missing prime has one point over the cusp. The local
missing orbit therefore has e missing sheets and e-1 retained sheets, and
its size is 2e-1. Each of the two full-germ cusp meridians restricts to one
e-cycle and fixes the other e-1 points. Their supports cover the transitive
local orbit, so their support intersection is one point.

## C. Local analytic cover and normalizer audit

For q=2e-1, the packet's polynomial

\[
 H_e(X,Z)=c_e^{-1}\sum_{j=0}^{e-1}
 \binom{e-1}{j}(-X)^{e-1-j}\frac{Z^{2j+1}}{2j+1}
\]

has the exact identities

\[
 \partial_ZH_e=(Z^2-X)^{e-1}/c_e,\qquad
 H_e(t^2,t)=t^q,\qquad c_e\ne0.
\]

After X=u^v, the finite analytic map

\[
 (u,z)\longmapsto (u,H_e(u^v,z))
\]

has degree q, critical divisor z^2=u^v with generic normal index e, and
branch image Y^2=u^{vq}. For odd v, both source and target branch germs are
unibranch. The two positive vertical meridians have e-cycle images. Their
supports cover the q sheets because the source complement of the irreducible
ramification branch is connected; consequently their overlap is one sheet.

The actual cusp pair has the same two-cycle support data. Any ordered pair of
e-cycles with one common support point is simultaneously conjugate to

\[
 a=(1\ 2\ \dots e),\qquad b=(e\ e+1\ \dots 2e-1).
\]

The analytic cusp relation in the stated positive Artin convention is

\[
 (AB)^hA(AB)^{-h}=B,\qquad q_{\rm cusp}=2h+1.
\]

For the displayed pair ab=(1 2 ... q) and
b=(ab)^(e-1) a (ab)^(-(e-1)), this relation is equivalent to

\[
 h\equiv e-1\pmod{2e-1},\qquad
 2h+1=(2e-1)v,
\]

with v positive odd. The support-stabilizer argument in the packet is
correct: a nontrivial power of a q-cycle cannot preserve an e-element
support because gcd(e,q)=1.

The actual and displayed local covers have the same monodromy representation
on the full q-sheet orbit, not merely the same group order. A finite etale
cover over the branch complement is determined by its transitive monodromy
representation; an isomorphism over the complement is holomorphic. Finite
normal extensions are unique. The packet's integral-root bound followed by
extension across the smooth codimension-one locus and bounded weakly
holomorphic extension across the normal codimension-two locus is a valid
analytic realization of that uniqueness. Thus the actual local normalization
has germ

\[
 (Y,M)\simeq (\mathbb C^2,\{z^2=u^v\}).
\]

The checks of all other finite points are consistent with this: etale points
are smooth, smooth target branches give Kummer-plus-identity germs, and nodes
give two commuting Kummer germs on disjoint e-sheet orbits. Those checks are
not needed to infer v=1, but they do not introduce a hidden global map or a
guessed filling.

## D. The v=1 deduction and exact nonclaims

The imported theorem makes the reduced missing curve M an A1, hence its local
ring at every point is regular. In the smooth local coordinates of the actual
normalizer, the curve germ z^2=u^v has cotangent dimension two and Krull
dimension one when v>1; it is not regular. Since v is positive odd, every
excluded case has v >= 3. For v=1, d(z^2-u)/du=-1, so the curve is smooth.
Therefore

\[
 v=1,\qquad q_{\rm cusp}=2e-1.
\]

Writing the cusp as A_(2h), with type (2,2h+1), gives

\[
 h=e-1,\qquad \mu=2e=2h+2.
\]

The deduction uses the source A1 theorem and the actual local-cover
identification; smoothness of the ambient normalizer alone would not suffice.

The following claims remain conditional or explicitly outside scope:

* The global image S_(2e) for even e and A_(2e) for odd e, and the
  Picard/canonical calculation, are compatible suffixes, not a JC2
  contradiction. Their consumers still need the original finite map and its
  marked infinity data.
* The graph-complement family in global-control.md is a valid smooth
  surface/form control, but its supplied finite map has an affine critical
  point and is not Keller. It is not an actual-source counterexample and
  does not refute the v=1 reduction.
* The local Psi-map is a finite analytic control with nonconstant Jacobian,
  not a polynomial Keller source. It proves local realizability only.
* No cap slope, fibration multiplicity identification, same-tube generation,
  global source obstruction for v=1, N=0 case, multiple-bad-point case,
  higher-multiplicity case, unrestricted R1 producer, or JC2 conclusion is
  supplied.

## Execution and code-to-specification audit

I replayed the two frozen author checkers in temporary output locations under
Python 3.14.6/SymPy 1.14.0:

* check_source_equality.py: PASS, 9,286 exact finite assertions and seven
  deliberate mutation failures; source SHA-256
  53eafdd04b278ef7e12d359302b239629b30560a5b3260e449cb8807e938b22c.
* check_global_control.py: PASS, 149 exact chart/form assertions and six
  deliberate mutation failures; source SHA-256
  b350267b87c13789f7e8a301125fd2f5fc372615809ebe52ddc924f039b23223.

I audited the specification-to-code map rather than treating these runs as
proof: the first checker covers finite cycle/index, Artin-congruence,
normalizer-polynomial, and group controls only; the second covers chart,
Jacobian, primitive, and finite-map critical-point arithmetic only. Neither
checker verifies the affine-surface theorem, source realization, monodromy
extension, properness of the actual Keller map, or the global v=1
obstruction. No independent second implementation was needed for this
review, and no checker output was added to the repository.

## FIRST BAD BRIDGE

**None in the reviewed A--D scope.** The first remaining open implication is
not inside the reduction: it is the global original-source obstruction (or
same-frame generation) for the surviving v=1 finite map on the smooth
normalizer with all marked infinity data.

## REPLACEMENT ARGUMENT

None required. The precise repair to any consumer is to retain, explicitly,
the actual-source hypotheses, N >= 1, residue-one equality, and the full
local-cover identification. Do not replace them by a target permutation
passport, ambient smoothness, an unrelated finite map, or a cap/filling
assertion.

## CONDITIONAL SUFFIX THAT SURVIVES

The packet validly removes the odd parameter v>1 from the stated
node-plus-one-multiplicity-two actual-source equality residual. It leaves a
sharp residual with

    one missing prime, residue degree 1, normal index e,
    mu=2e, cusp type (2,2e-1), local germ z^2=u,
    and the original finite Keller pair still to be constrained globally.

## UNNECESSARY DEPENDENCIES

The global-control family, Picard/canonical discussion, full global
alternating/symmetric image, and the imported fibration discussion are not
needed for the v=1 reduction. They are useful controls and should remain
separately labelled rather than prerequisites for the equality theorem.

## NON-CLAIMS

No unrestricted JC2 proof, counterexample, universal R1 coverage theorem,
cap/corner theorem, or source-to-target converse is established. This review
does not promote PLAN, graph, route-ledger, or author status.

## REOPENING CONDITION

Reopen if a later application drops the actual finite-normalization/open-
plane/no-isolated-omission interface, treats a residue degree as one without
the c=sum_j f_j equality, uses only group-order/fingerprint data instead of
the full local monodromy, or imports a fibration/cap conclusion without its
marked source map.
