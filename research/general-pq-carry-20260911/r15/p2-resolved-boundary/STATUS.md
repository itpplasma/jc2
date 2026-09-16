# R15-P2 resolved-boundary lane: final status of this run

Date: 2026-09-16. Owner: GPT-6 Astra Pro.
Writable ref: worker/r15-p2-resolved-boundary-20260916.
Base main: 2918f53dd669cb0c0dabb99a2375e3bd8958d2f0.
All new mathematical claims below are AUTHOR-PROOF; independent review pending.

## Terminal verdict

The requested arbitrary-Keller-counterexample contradiction was NOT obtained.
There is no new unrestricted degree-one theorem, JC2 counterexample, complete
classification of actual finite-image boundary configurations, or Gate-F claim.
The four-inverse consumer is supplied with its degree-one premise explicit;
that premise has not been established for an arbitrary Keller pair.

## Substantive results committed

1. **Fixed minimal original-source model** (01-fixed-model.md): simultaneous
   P,Q,G resolution, SNC only near the unchanged A2 boundary, a precise minimum
   blowup count relative to the fixed source P2 and specified valuations. The
   complete boundary lattice is unimodular of signature (1,N), not negative
   definite. Selected proper fibre subconfigurations are distinguished.

2. **Joint divisor and actual-puncture dictionary**
   (02-divisor-and-puncture-theorem.md):

       div(dx wedge dy)=-2 P_inf-2 Q_inf+R_phi,
       a_E=ord_E(dx wedge dy)+1.

   For P-horizontal components, finite-Q missing points have ramification a_E>0;
   Q-pole points have a_E=-pole_order<0. A label-one component is an unramified
   missing component and is explicitly retained. No zero label is P-horizontal.
   The R14 individual principal-part summands are indexed by these same geometric
   boundary points, including different points with the same Q-value.

3. **All resolved zero-fibre corner indices and positive exits**
   (03-index-and-exit-balance.md): CS=-m_neighbor/m_E at invariant zero corners,
   and zero at a corner with a G-horizontal component. The sum is the fibre
   intersection equation, not a second independent equation once multiplicities
   are known. For a finite-image component with a_E=m_E,

       sum_neighbors(a_B-m_B)=c_E+val_D(E)-2.

   Thus c_E>=2 forces a positive exit. For a leaf, putting t=-E^2 gives
   m_B=e*t-c_E and a_B=e*t-1; adjacent-label coprimality is automatic, not a
   further contradiction.

4. **Unbounded reduced forced-minimal counterfamily to the broad lower bound**
   (04-forced-minimal-resolution-control.md): for e>=1, k>=2, ell=e*k,
   lambda transcendental over Q, and h=xy-1, take the identity Keller pair and

       G=x^e*((y^e*h)^ell+lambda)+h.

   On a genuinely forced minimal simultaneous resolution there is a component
   with a_E=m_E=e, E^2=-k, c_E=ell, and infinity index zero. It satisfies the
   joint divisor equation and saturates the upper bound for every k. NO arbitrary
   extra blowups are used. Its exact source chart is
   x=t, y=t^-1+t^(e-1)w.

   Essential scope: this E maps to the POINT (0,infinity), not a finite target
   curve, and d is not the identity map's nonproperness polynomial. This is not
   a Keller counterexample and not a refutation of a genuinely finite-dicritical
   theorem. It refutes obtaining a uniform lower bound from minimality, the
   source tree, the polynomial frame, reduced d, a_E=m_E, and these indices alone.

5. **Finite-image pivot and scoped fallback audit**
   (05-finite-image-pivot-and-terminal-consumer.md): when d contains all finite
   boundary-image curves, the required positive exit must be contracted by
   (P,Q), either to a finite point of d=0 or to a point at infinity. Neither
   class was excluded. Boundary-only modifications preserve R14's native mixed
   ramification on D(PQ), so no finite-etale torus globalization is supplied.
   R12-05 was read at its exact same-translated-pair scope; no normalized rational
   eigenfunction in original L was constructed. The polynomial first integral
   of X_G is not confused with an eigenfunction of the different Euler field.

## Verification and limitations

Command: python check_boundary.py > boundary-results.json
Result: exit 0; 6897 exact assertions; Python 3.13.5 / SymPy 1.14.0.
There are 56 forced-cluster calibrations (e=1..7, k=2..9), rational determinant
elimination, canonical/gcd/sign checks, literal source-chart substitutions,
resultants, individual finite/pole punctures, and four separately checked
inverse identities for a nontrivial two-shear automorphism.

The proofs are unbounded; the finite tests are regression evidence, not proofs
of a terminal theorem. test-summary.json records all counts, the command, and
script/output digests. The remote script blob was independently read back and
matches the executed local file:
12483dc1f222a3914c4ce9cdda3ff59d6db6a3f4.

No full checkout, whole-repository gate, Lean/Isabelle build, independent review,
or formal promotion is claimed. Shell git DNS failed; all repository commits
were written directly to the assigned branch through the authorized connector.
main, max, and sibling worker refs were not written. No force-push was used.

## Commit ledger before this status commit

375c25c2ba1d23164f520a3cdcc7476f7df8e94c -- fixed model and pins
f870d101320542488530920537da3b17aad17d29 -- joint divisor and puncture theorem
fb78996fa9f917fd73b132d1acc011768f7a7787 -- indices and exit identity
8b6ca0c8f4fd165babf05bcaf68cc052412af192 -- forced minimal-resolution falsifier
df856e8eb3ae27b839605dacc6be2636b1078859 -- exact checker
f74738d54aeb2873a3c7d7d720a26b83fc6d2bdf -- contracted exits and fallbacks
697e442ceeacbcb5ac0c8d03681935e1f1b26f5c -- validation summary and hashes

The precise surviving mathematical failure is elimination of the contracted
attachments adjacent to a G-zero component that ACTUALLY maps to a finite target
curve. Nothing in this status relabels that unsupplied implication as a proved
producer or as terminal success.
