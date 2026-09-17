# Chunk 9 — minimal-polynomial coefficient descent

Date: 2026-09-16
Current main re-fetched: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Moved sibling inspected: R12-04 is now
`86ca2cb2940ddd8d839c0fd479baa4ebed050c3c`, adding exact angular scalar and
completion-constant descent. R12-03 remains
`76d028e0002e61e0c7551604ab64c0503727bae6`.

**INVENT NEW PATH**

## Next executable target

Let `Yhat` be the R12-04 finite algebraic terminal eigenfunction with

    V(Yhat)=-c Yhat,       c=H/D>0.

Its monic minimal polynomial over `L=C(x,y)` has coefficients

    f(T)=T^d+a_1 T^(d-1)+...+a_d,
    V(a_i)=-i*c*a_i.

Every nonzero coefficient is therefore an ORIGINAL rational negative-weight
Euler eigenfunction. Determine the terminal leading datum of the first nonzero
`a_i`. If some `a_i` necessarily retains a nonzero power of the angular
terminal factor `R0`, then the independently reviewed R12-05 same-fibre
pole/unit theorem may exclude that rational coefficient directly, bypassing
integrality and the H10 sheet projector.

The calculation must use the explicit R12-04 Kummer algebraization and all
conjugates. In particular, do not assume `a_1` (the trace) is nonzero: Kummer
symmetry can kill every intermediate elementary symmetric function.

## Predictions / hostile controls

1. The constant coefficient `a_d=(-1)^d Norm(Yhat)` is known explicitly from
   R12-04 as `C/Delta^s`; it is a perfectly legitimate rational negative
   Euler eigenfunction. Therefore the R12-05 theorem cannot exclude arbitrary
   negative-weight rational eigenfunctions; it excludes the specific terminal
   leading angular datum.
2. In a pure Kummer extension `T^D=A`, the minimal polynomial of `T^H` may be
   binomial, so `a_1=...=a_(d-1)=0`. This is the primary falsifier.
3. Any surviving coefficient argument must distinguish the constant-cover
   conjugates of `Z` from the root-of-unity conjugates of `T`.
4. If all nonzero coefficients are invariant norms/traces that average away
   the single mixed branch, record that exact no-go and pivot to a global
   horizontal-line gluing/topological route; do not repackage the norm pole as
   the Sol contradiction.
