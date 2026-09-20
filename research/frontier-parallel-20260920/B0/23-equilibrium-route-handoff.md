# B0 — Equilibrium-route checkpoint and corrected gap

20 September 2026. **Integration handoff; B0 remains OPEN.**

## Progress

This continuation pivots from face-only tests to a global polynomial invariant of the SAME canonical field.

- Packet 20 derives the exact ideal identity between the canonical equilibrium equations and the target-zero fibre, plus the determinant congruence.
- Packet 21 catches and removes an overstrong uniqueness claim in packet 20. Constant Jacobian does not imply that the target-zero fibre has one point.
- Packet 22 gives the corrected theorem: the equilibrium fibre is a finite reduced set, every equilibrium has eigenvalues r,s, and its cardinality is the finite part of an exact projective intersection calculation.

The correction is load-bearing. Any use of packet 20's unique-equilibrium sentence is invalid and is superseded by packets 21--22.

## Exact reusable theorem

For an actual polynomial Keller eigenpair,

    I_X=(S_x,S_y+(r+s)x)=(P,Q),

and

    det Hess(S)-(r+s)S_xy-rs in I_X.

The quotient is a finite product C^N, with N the number of preimages of target zero. At every one of those N source points the canonical field has the same positive spectrum r,s.

This is independent of S in C[P,Q] and therefore can be used before the reviewed finite-orbit endpoint.

## New first gap

Use the complete RNS edge/row equations to control the local intersection multiplicities at infinity of

    S_x=0, S_y+(r+s)x=0,

strongly enough to force either a bad finite equilibrium or failure of the determinant class in the finite fibre algebra.

Raw Bezout degree is insufficient because the common northeast monomial can absorb large intersection multiplicity at infinity. This route is compatible with the Kummer edge recurrence and negative-face resonance classification, but requires their actual infinity branch algebra rather than another face passport.

## Commits

- packet 20: a19233cb600cc5577ca77788201cf765bafc6523
- packet 21 correction: b759b02d8318f3f64f4da2061fc314ea049d3fc0
- packet 22: a4fef00bc89d283216a54a451c831efa3a437730

No force push or shared-dashboard edit is performed.

## Evidence limits

All three new mathematical packets are AUTHOR-PROOF pending fresh Luna review. No CAS, gate, Lean build, or independent review is claimed. No full proof is claimed: the red B0 parent is narrowed to a global intersection/determinant incompatibility or the pre-existing finite-orbit forcing implication.