# Chunk 4: boundary residues, selectors, and Cech gluing

2026-09-16. Status: OPEN discovery packet.

Current main re-fetched: `4e547206fa4cb54efb3dbe521851959da1bd8575`.

Sibling refresh:

- `worker/r12-03-h10-allstrata-separator-20260916` has completed its current run: universal H10 remains OPEN; it supplies a whole-polynomial positive-weight adjoint but proves by an actual automorphism control that the mixed-sign H9 source cannot be reduced to that family.
- `worker/r12-10-sourceclass-saturation-20260916` has completed its current run: it supplies split-source ideal transport, nilpotent separator saturation, and Fitting consumers, but the universal H9/H10 witness producer remains OPEN.
- `worker/r12-01-unified-stable-lattice-20260916` supplies exact different-growth/stable-order consumers but no marked-system producer.

## CHUNK DECISION

**PIVOT** from trying to identify H10 `I_1` literally with a local logarithmic residue. Replace it by a multi-chart Cech gluing problem in which a local residue can only become a global marked functional after paying the sheet-selector/descent cost.

## NEXT EXECUTABLE TARGET

At an ACTUAL finite-Q ramification place, derive the local relative-de-Rham residue class and prove it is horizontal for the transverse `D_P` connection. Then prove the naive globalization is invalid whenever the same target value has affine sheets: `1/(Q-c)` is not regular on the affine generic fibre. Record precisely the selector required to isolate the missing sheet and connect its necessary pole order to the already proved selector-budget theorem.

If an exact globally defined selector can be constructed within the H6/U1 mark allowance, its residue gives a positive place-preserving obstruction. If not, this identifies the selector/gluing cost as the same missing Layer-II/III data rather than a new free cohomology class.

## FALSIFIERS

1. A local Kummer branch where the claimed residue is not horizontal under `D_P`.
2. A finite target value with an affine preimage showing `1/(Q-c)` has a forbidden affine pole.
3. The B16 two-sheet selector family, where exact M-jet isolation provably costs degree `2M-1`.
4. A disconnected normalization where a constant component selector has zero cost; all selector claims must be componentwise.

## FORBIDDEN INFERENCES

- local residue class => global class on the affine generic fibre;
- one missing sheet can be selected without poles elsewhere;
- different length counts unramified missing punctures (`e=1` contributes zero);
- a deck character supplies the selector for free;
- ordinary de Rham exactness preserves the original polynomial support/marks;
- residue sum positivity implies a contradiction without accounting for infinity/opposite-chart terms.

## FALLBACK AFTER THIS CHUNK

If the selector cost exactly reproduces the known R10 pole-budget no-go, return to the new transverse-bijection theorem and formulate the missing universal statement as finite generation/regularity of Friedland's module. Attempt a direct H9 terminal Kummer-exponent obstruction there rather than another sheetwise residue sum.
