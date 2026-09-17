# Chunk 5 — exact norm pole versus the last H10 moment

Date: 2026-09-16
Current main re-fetched unchanged at `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Moved sibling: R12-04 now at `8f55a41f3c13a302c0c5d25437ac7cfadceb493d`, adding the exact binomial-defect norm and exact descent criterion. R12-01 remains `39e33fe4faa96de370ff17f57253df5a8c3da988`.

**INVENT NEW PATH**

## New input

R12-04 now proves, at AUTHOR-PROOF scope, that the canonical algebraic terminal
eigenfunction has a target-field norm

    Norm(Yhat)=C/Delta^s,
    Delta=Q^m-Lambda P^n,
    s>0.                                                  (1)

Thus every derivation `D` gives the exact rational trace identity

    Tr(D(Yhat)/Yhat)=-s*D(Delta)/Delta.                   (2)

The right side has a genuine logarithmic pole along the reduced binomial
divisor.

## Next executable target

Reconstruct the collapsed H10 moment system and determine whether its last
sourced functional `I_1` is, after the established unit-triangular transform,
the trace/determinant connection coefficient in (2), or a fixed nonzero scalar
multiple plus an explicitly regular term.

A positive result of the form

    complete H10 compatibility => trace connection regular on Delta=0

would contradict (2) immediately and would explain H9 and H10 as the same
ramified-connection obstruction. It would also feed R12-01's Fitting/stable-
order theorem without first constructing an arbitrary lattice.

## Controls

1. The R11 Euler-potential identity alone differentiates to the OLD moment
   recurrence; no new equation may be claimed from exactness of `dS`.
2. The trace in (2) is taken in the finite algebraic eigenfunction extension,
   not in the original Keller extension. The two differents must not be mixed.
3. A residue of a logarithmic derivative can be nonzero even when the
   underlying source functions are polynomial; regularity must come from the
   COMPLETE H10 marked module, not from polynomiality by itself.
4. If `I_1` is not this trace, preserve the mismatch explicitly and pivot.
