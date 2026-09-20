# Independent Luna review: A0 frame-contraction determinant index

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.** This reviews the finite
frame-contraction calculation in A0/20. It is a negative control for a
contract-then-restore-duality route, not an A0 or JC2 closure.

Frozen repository base: `40a66423e7844376ee5374ec577c54ceb4ee00af`.
Reviewed packet hash:

    research/frontier-parallel-20260920/A0/20-astra-frame-contraction-index.md
      5a5de69cb9896ffe182721a029bde07708ace9d5257735cc3865dad2a9ab6848

The independent exact controls are in
`research/frontier-parallel-20260920/A0/check_frame_contraction_index.py`
(SHA-256
`cb7b2710a14268de010b4bbef0c1b8a49f4fdab60302cf00c3dab1ef28240938`).

    PYTHONDONTWRITEBYTECODE=1 python3 research/frontier-parallel-20260920/A0/check_frame_contraction_index.py
    PASS: independent A0 frame-contraction index controls

## Rank-one specialization and determinant order

Let `M(tau)` be the change-of-frame matrix for the contracted polynomial
sections, with `M(1)=I`. Evaluating each contracted section at `tau=0`
produces a scalar in the constant field. The dual-frame identity
`sum_i g_i h_i=1` ensures that not all those constants vanish, so the
specialized matrix has rank exactly one (or less; the nonvanishing makes it
exactly one). After constant row and column operations it has one nonzero
entry and a `(mu-1)`-dimensional zero block. Every determinant term therefore
uses at least `mu-1` entries vanishing at `tau=0`, giving

    ord_(tau=0) det M >= mu-1.

The diagonal sharp controls for `mu=2,...,8` and a non-diagonal constant
conjugate replay agree with the bound.

## Restored dual and logarithmic trace

If the original frame is represented as a row/column pair with the usual
trace-dual contraction, restoring duality uses `M(tau)^(-1)`. The parameter
connection contraction is

    Tr(sum_i hhat_i d_tau g_i) = tr(M^(-1) M') d tau
                                  = d_tau log det M.

The independent symbolic control verifies this identity for a non-diagonal
polynomial matrix and gives residue equal to the determinant order. The local
model `diag(1,tau,...,tau)` realizes equality `mu-1`, matching the packet's
cyclic example.

The calculation is invariant under constant changes of frame; it is not an
assertion that every polynomial section family has a prescribed higher-order
normal form beyond the rank-one specialization.

## Scope and first unsupported bridge

The packet correctly refutes the proposed shortcut

    collapsed polynomial frame -> restored full frame with zero curvature

because restoration necessarily contributes the reciprocal parameter sector
`d log det M` whenever `mu>1`. The same index occurs in non-Keller finite
extensions, so it is not by itself a Keller contradiction. The packet does
not identify this parameter residue with the target A0 curvature class, show
that target denominators disappear, or decompose the transgression into the
`Hsat_0`-valued bracket/boundary span.

The first unsupported implication remains exactly the source-global one:
that the full frame admits a deformation with determinant index zero and a
curvature transgression in the restricted primitive span. No trace-regularity
or JC2 status is promoted.
