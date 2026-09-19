# SC-4 source-labelled tube-transfer adapter

19 September 2026. `EXACT-COMPUTATION-SCOPED`; independent Luna review
required. This packet refines the negative controls in notes 149--150 and the
source-cohomology interface in SG07. It gives one conditional transfer lemma
and a behavioral adapter screen. It does not supply its source hypotheses for
an arbitrary Keller map.

## Exact conditional lemma

Let F:X -> Y be a morphism of smooth complex surfaces, D a smooth divisor in
Y, and sigma a compact oriented real one-cycle in the smooth locus of D. Let
T be a closed normal disk tube around sigma, with boundary tau = boundary(T)
lying in Y minus D. Thus tau is a closed real two-cycle.

Assume the following data are supplied, not inferred from a target
normalization graph:

1. A compactification with a proper map over T, so the complete preimage of T
   is compact.
2. Every component C_j of the complete preimage of tau is a closed oriented
   source two-cycle, and its map to tau is finite of positive degree m_j. All
   components are included.
3. The C_j are source-labelled by a compactification of the actual source;
   no target branch or normalization component is silently substituted for a
   source boundary component.
4. A closed target two-form/class eta on the tube complement with
   lambda = integral_tau(eta) nonzero, whose pullback extends to a closed
   source class omega on the full source cycles.
5. A separate source-end certificate that C_tilde = sum_j C_j is a closed
   full-source cycle whose class is being tested in full-source homology, for
   example a dual relative class or intersection functional not supported
   solely in the deleted complement. This certificate must not be supplied
   merely by the target tube period.

Then the chain-level degree calculation gives

    F_*[C_tilde] = (sum_j m_j)[tau],
    integral_C_tilde(F^*eta) = (sum_j m_j) lambda != 0.

Consequently [C_tilde] is nonzero in full-source H_2. If the source is A2,
this is impossible because H_2(A2; C) = 0. The contradiction is therefore
conditional on the complete source-labelled adapter, not on the target tube
alone.

The pushforward identity is elementary: each finite oriented cover C_j -> tau
pushes its fundamental class to m_j[tau]. Once the source-labelled cycle is
identified in the full source and the pullback class extends, the nonzero
period itself witnesses that its full-source homology class is nonzero. The
separate source-end certificate is still a required adapter input: it prevents
silently replacing a complement cycle by a full-source cycle.

## Why this is stronger than the prior negative screen

Notes 149--150 showed two independent failures:

* local etaleness does not imply a closed lift over a tube; and
* a complement tube can die after filling A2.

The present adapter separates these failures into explicit gates:

    complement transfer
        -> source-labelled full-cycle transfer
        -> nonbounding source obstruction

Only the last arrow contradicts an A2 source. A target period and local etale
lifting alone stop at the first arrow.

## Behavioral controls

The checker replays the exact Jacobian/inverse identities for the three named
controls and evaluates the adapter gates.

### Triangular Keller automorphism

For T(x,y) = (x, y + x^2), the target divisor uv = 1 has a nonzero complement
tube, and the automorphism transfers it with degree one. After filling,
however, the tube bounds in H_2(A2) = 0; there is no source-at-infinity label
or nonbounding certificate. The adapter reports
`COMPLEMENT_TRANSFER_ONLY_NO_SOURCE_CONTRADICTION`.

### Finite-sheet control

For G(x,y) = (x^2, y), the map is finite and etale away from x = 0. One
target meridian around u = 0 exchanges the two sheets, so the closed lift is
one connected degree-two torus, not two individually closed degree-one
meridians. The adapter records pushforward degree two but reports no source
obstruction. This preserves the sheet bookkeeping demanded by note 149.

### Localized control

For L(x,y) = (x, xy), the inverse (u, v/u) exists only over u != 0, and
J(L) = x. This packet does not supply or certify a proper closed-tube lift
for the chosen source-labelled data, so complement transfer is not certified
and the adapter reports `TRANSFER_NOT_CERTIFIED`. (A sufficiently small tube
in the locus u != 0 may itself be an isomorphism; that local fact is not the
missing full-source adapter.)

An abstract positive contract with all source-labelled/nonbounding hypotheses
is included only to test the logic: it certifies a nonzero source class for a
non-A2 source, without pretending to realize that contract by a Keller pair.

## First unsupported bridge

The first missing implication remains:

    actual arbitrary Keller source
        -> proper closed tube + complete source-labelled lifts
           + extended nonbounding source class.

SC-3 target tube periods and SG07 source cohomology are currently supplied at
different instances. The packet does not identify them for the same source,
and it does not construct the required full-source closed cycle for a general
minimal Keller source. The source-labelled adapter is therefore a precise
conditional consumer, not an SC-4 closure.

## Replay

    python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/157-sc4-source-labelled-transfer/check_sc4_source_labelled_transfer.py

The receipt records the exact control outcomes, hashes, conditional
requirements, and nonclaims.
