# R12-06 working packet: Keller nonproperness and retained sheets

Date: 2026-09-16. Assigned branch:
`worker/r12-06-keller-nonproperness-line-20260916`.
Controller base: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Evidence policy: new deductions are AUTHOR PROOF, pending independent review;
quoted results remain explicit dependencies. No terminal status is promoted.

## Terminal claim

For every complex plane polynomial Keller map Phi, construct a geometric
line/pencil certificate forcing Phi to be a polynomial automorphism, with all
four inverse identities. First audit the proposed certificate consisting of
an affine target line disjoint from the nonproperness set S.

## Established inputs to audit and use

- The read controller PLAN, proof graph and R11 integration note keep
  unrestricted JC2 open. Fable 21 Theorem 1.1 is a conditional consumer.
- The relevant Fable prerequisites read are 01 Lemma 3.2, 18 Sections 2b-2e,
  04 Theorem 5.1.4, 08 nonproperness/sheet-loss material and 20 external inputs.
- Primary literature: Jelonek polynomial parametrization of nonproperness
  components (also explicitly stated in Chau math/0408048); Chau's exclusion
  of an A1 component (same paper, remark on preprint p. 6); Gwozdziewicz's
  injectivity-on-one-source-line theorem (alg-geom/9305008, Theorem 1.1).
  These inputs are not to be replaced by unproved stronger statements.
- A Keller map is etale, generically finite, and every nonzero affine-linear
  combination of its two components is a polynomial submersion.

## First gap and pivot

An affine line avoiding a nonlinear polynomially parametrized curve would
pull back to a nonzero constant polynomial, forcing that curve to lie in a
parallel affine line. Thus the special nonproperness geometry points AGAINST
avoidance under the hypothetical nonautomorphism assumption. This is not a
counterexample to JC2 and does not refute its equivalent universal LINE
statement unconditionally.

Pivot: retain only one inverse sheet across every puncture of a target line.
Prove an exact proper-component/retained-sheet consumer and an effective
sufficient bound using actual fibre-cardinality losses, not just monodromy.
Then attack existence through intersection multiplicities, ramification,
constructible Euler characteristic and the central pencil.

## Falsifiers / controls

- Parabola and cusp: every affine line intersects.
- Hyperbola: an avoiding line exists despite two places at infinity; the
  tangent/one-place equivalence in Fable 21 Section 3 needs correction.
- C* -> A1 open immersion: a fixed monodromy sheet need not have a finite
  source limit at the missing value.
- Open immersion (C*)^2 -> A2: overlapping nonproperness components require
  inclusion-exclusion in the Euler identity; this is a control for an
  additivity step, not a plane Keller counterexample.
- Numerical pencil data must not be promoted to realizable Keller geometry.

## Forbidden inferences

Rational curve does not imply an avoiding line. One point at infinity is not
one place. Tangency is not total Bezout contact. Ordinary monodromy triviality
is not properness. Distinct-point fibre loss is not intersection multiplicity.
An Euler integral is not integration against a positive measure. A conditional
consumer is not a construction of its hypothesis.

## Predictions before computation

1. Pullback-degree and homogeneous intersection calculations agree: if a
   birational polynomial parametrization has degree d and a line pullback has
   degree k, its finite intersection multiplicity is k and its infinity
   multiplicity is d-k.
2. For each smooth inverse-line component, Riemann-Hurwitz gives
   chi = degree - total ramification-weighted finite-image boundary loss.
3. The elementary retained-set union bound is valid for every finite set;
   tests check finite calibrations only, not universal geometric existence.
4. The scalar pencil pattern mu=3, generic loss=5, four special losses=3 has
   Euler integral 2=mu-1 although no line has loss below mu. Its realizability
   as a Keller map is NOT asserted.
5. Generic irreducibility of the central pencil follows from a degree-one
   exceptional section over any simple Keller base point; no irreducibility
   of all special fibres is predicted.

## Verification contract

Supply complete written arguments and an independently formulated exact
regression checker. Check YAML/JSON and content digests. The existing global
gate must be assessed against the current compact graph schema; report actual
execution or a reproducible blocker, never an invented gate PASS. Commit and
verify the remote branch head. The exact remaining existence obligation must
stay visible if the proposed universal construction is not established.
