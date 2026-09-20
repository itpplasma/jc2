# B0 source/face continuation integration

20 September 2026. **Integration note. B0 remains OPEN.**

This checkpoint integrates the three author packets added in this continuation without modifying shared PLAN/graph/ledger files.

## Added packets

1. `14-kummer-edge-recurrence-and-arithmetic-normalization.md`
   - complete all-order eigenfunction recurrence in the potential Kummer frame;
   - polynomial edge ODE `A a V'-a'V=Aa`;
   - RNS leading-coefficient linkage and the effective-gcd restriction;
   - lawful simultaneous affine edge normalization;
   - first gap: complete recurrence plus both finite supports has not been shown to terminate.

2. `15-binomial-dominant-face-classification.md`
   - exact necessary-and-sufficient localized rational-time classification for
     `h=x^A y^B+alpha x^k`;
   - for `B>=2`, survival iff
     `nu=(A-k+(k-1)B)/(kB)` is a positive integer;
   - explicit rational time on every resonant survivor;
   - conditional consumer of the AUTHOR-PROOF B0/13 source-to-face theorem.

3. `16-equilibrium-algebra-and-all-face-formal-control.md`
   - global necessary ideal condition
     `det Hess(S)-(r+s)S_xy-rs in ((r+s)x+S_y,S_x)`;
   - explicit polynomial potential for which every strictly dominant face has a localized rational time and the formal Keller eigenpair exists to all orders, but an actual finite zero violates the determinant condition;
   - therefore face compatibility plus formal compatibility cannot close B0.

## Concurrent work incorporated

The live repository supplied B0/17 `invariant-line-and-nonlinear-ray-exclusion.md` while this continuation was in progress. Its invariant-line/axis consumer duplicated an independently derived local lemma, so the duplicate was dropped rather than pushed. The concurrent coordinate-curve transport correction was read and retained.

B0/15--16's special angular-family theorem and Luna review were also read. The review passes the restricted family and explicitly rejects the unsupported arbitrary-RNS application. None of the new packets assumes that application.

## Evidence status

The reviewed B0 endpoint remains:

    exact finite Euler annihilator of canonical S
      <=> S in C[P,Q]
      <=> polynomial invertibility.

The new packets are AUTHOR-PROOF pending fresh Luna review. In particular, the RNS part of packet 14 consumes the still-author-level B0/01 full potential rectangle/corner statement. Packet 15 consumes packet 13's author-level source-to-face producer. Packet 16 is an exact mathematical control, not a Keller counterexample.

No CAS replay, repository gate, Lean build, or independent review of these three new packets is claimed in this integration note.

## Exact remaining red implication

The terminal B0 obligation is still to prove, for the same centered literal polynomial RNS source,

    complete native equations and finite supports
      => exact finite X-orbit of canonical S,

or to derive an independent literal support/global-source contradiction.

The continuation narrows plausible mechanisms:

- nonresonant binomial negative faces are excluded exactly;
- potential outer-edge multiplicity is arithmetically restricted;
- lawful affine edge normalization is available in the pure-edge branch;
- but even all dominant-face rational times plus all-order formal Keller compatibility do not force a polynomial source.

Therefore the next useful theorem must couple the surviving resonant face/edge data to the complete finite polynomial source, or exploit the global equilibrium ideal (or another genuinely global invariant) to force a contradiction.

## Connector synchronization

These files were pushed sequentially through the GitHub connector to `main`, refreshing the live branch before each write and without force-pushing or editing shared dashboards. Remote verification should be performed by fetching each path and then requesting fresh Luna review of the changed dependency set.