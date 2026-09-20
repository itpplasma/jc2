# Luna review: nodal-cubic all-degree calibration

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**

The cubic geometry, plumbing presentation, and all-degree Fox calculation in
`03-nodal-cubic-all-degree-calculation.md` were reconstructed at
`origin/main=e575aa42`. The curve has one affine node, one infinity branch with
the stated tangency, and the displayed graph and height vector are consistent.

The stable-letter presentation accounts for the graph cycle. The Fox reduction
and exact Smith checks give

    H_1(M_infty; Z) = Lambda/(t-1)^2 direct_sum Lambda/(t^2-t+1),

and therefore

    H_1(M_n; Z) = Z^2 direct_sum Z/n direct_sum coker(B^n-I),

with `B=[[0,-1],[1,1]]`, for every `n>=1`. The replayed rows and divisibility
identities pass at the stated scope.

The rank comparison in the source-exterior discussion is conditional on the
cover actually being a plane-complement source exterior; it is not automatic
for an arbitrary smooth affine surface. The complete cubic complement is
cyclic and its meridian acts as an `n`-cycle, so degree `n>1` already violates
the retained-fixed-sheet condition. This is a calibration/control, not a
universal nonabelian C theorem.

**First external bridge:** applying this cyclic calculation to an arbitrary
Keller nonproper divisor. No such adapter is supplied. Retain the node as
`INDEPENDENT-PASS-WITH-SCOPE` with the cyclic/non-source boundary explicit.
