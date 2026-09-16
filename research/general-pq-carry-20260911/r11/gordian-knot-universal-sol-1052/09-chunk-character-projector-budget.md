# Chunk 6 — character-resolved projector versus exact pole budget

Date: 2026-09-16
Current main re-fetched unchanged at `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Relevant sibling heads rechecked: R12-04 `8f55a41f3c13a302c0c5d25437ac7cfadceb493d`; R12-01 `39e33fe4faa96de370ff17f57253df5a8c3da988`.

**INVENT NEW PATH**

## Input sharpened in the previous chunk

The ordinary norm trace of the algebraic terminal eigenfunction is deck
invariant and therefore cannot equal the H10 `I_1` character moment. Any
bridge must insert a nontrivial character projector.

R10-05 and R10-09 independently prove sharp pole costs for such projectors:

- a one-sheet M-jet selector on a connected r-sheet orbit costs at least
  `M(r-1)` total pole order, with a differential bound as well;
- a whole-orbit character-d projector on the rational cyclic cover costs
  exactly `r(M-1)+d` degree, and in general at least
  `M*gcd(d,r)` plus the differential bound.

R12-04 supplies an exact invariant defect pole

    Norm(Yhat)=C/Delta^s,
    s=H0*n_H/(mn)>0.

## Next executable target

Determine whether the H10 `I_1` branch character can be represented by a
canonical character projector whose REQUIRED jet precision `M` and cover
orbit size `r` are fixed by the same terminal data `(m,n,D,E,H)`; then compare
its sharp unavoidable pole order with the exact binomial-defect exponent `s`
and the finite adjoint polar allowance.

The desired contradiction would be quantitative:

    minimal pole cost of any character projector
        > maximal pole allowance of a legitimate complete marked adjoint.

This would kill the final H10 source while simultaneously excluding the
auxiliary H9 eigenfunction branch.

## Falsifiers / discipline

1. `r` is NOT automatically `m`, the toric deck order `h`, or the angular
   degree. The actual connected coefficient/source-root cover and stabilizer
   must be identified.
2. The required `M` must come from the actual pole order of the paired form,
   not an arbitrary high-jet choice.
3. A constructed projector's artificial pole cost is not itself a
   contradiction. A separate proved upper bound on legitimate adjoint poles
   is required.
4. Nilpotent/rank-drop coefficient strata cannot be replaced by generic
   smooth fibres; any curve-level conclusion must be pulled back to the
   literal finite adjoint atlas before claiming all-strata H10.
5. If the available upper allowance grows at least as fast as the sharp lower
   budget, record the quantitative no-go and pivot immediately.
