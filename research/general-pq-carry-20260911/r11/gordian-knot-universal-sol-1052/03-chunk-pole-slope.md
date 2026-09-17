# Chunk 3 — affine pole slope versus Euler weight

Date: 2026-09-16
Main re-fetched unchanged at `4e547206fa4cb54efb3dbe521851959da1bd8575`.
New sibling inputs inspected: R12-04 finite algebraization/affine branch packet at `a48d2722f04e2d59cf5e8779d091c6c874b8d532`; R12-02 pole-centre saturation at `0e83364d024ccdfec5781c6ba155f6a55c63eec0`; R12-15 response diagonalization at `4823b672328a45217266dad3b6ee08f77d852df3`.

**FOLLOW THROUGH**

## Next executable target

Compute the exact valuation of the algebraic normalized eigenfunction `Yhat`
at the affine branch prime over

    Delta=Q0^m-Lambda*P0^n=0

identified by R12-04, and compare the least polynomial power of `Delta`
needed to remove that pole with the Euler-weight shift from multiplication by
`Delta`.

If some pole-clearing multiple `Delta^N Yhat` remains of negative V-weight,
then `02-integral-negative-eigenfunction-theorem.md` gives an immediate
contradiction and closes terminal H9. If the weight necessarily becomes
nonnegative before the pole is cleared, record this as a sharp negative
control and pivot to the two-derivation/different or marked-resonance route.

## Prediction before calculation

R12-04 gives the mixed-fibre infinity index `rho=(m+n)E-1` and the radial
factor `R0` with `ord_infinity R0=-E`. For `c=H/D`, the divisor slope of the
normalized branch should be

    pole(Yhat) / pullback(Delta) = c*E/rho.

Since `V(Delta)=mn*Delta`, clearing a pole with `Delta^N` changes eigenvalue
from `-c` to `-c+N*mn`. Because `mnE>rho`, the naive integer clearing power is
expected to cross zero before integrality is reached. If confirmed, this
falsifies the one-divisor pole-clearing shortcut but identifies the exact
slope any stronger marked argument must beat.

No inference from this prediction will be used until the valuation tower is
written with all ramification indices.
