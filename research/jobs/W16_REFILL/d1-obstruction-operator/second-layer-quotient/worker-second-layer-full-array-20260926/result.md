# Full-array second-layer discriminator: unresolved

26 September 2026. Consumer: `W16_INTEGRALITY`. Scope: the valid `(h,k)=(2,3)`, `d>=3` slice of `second-layer-quotient`. This result does not decide that slice and gives no source-pair or W16-wide conclusion.

## Frozen inputs and scope

The current capsule reduction is `../w1-second-layer-intersection-20260926/result.md`; its freeze receipt is `../astra-xhigh-20260926T013522Z/freeze.json`. I use its fixed source frame, same unchanged polynomial pair over `C`, finite zero-padded arrays, and hypotheses. The new discriminator is exactly its stated one: impose `A1=rJ`, `A2=-F+(r/S)T`, and the forced `B1,G1,B2,G2` on the complete R/J/H system, with `kappa!=0` and both actual endpoints.

The old proposed `H^Q_2` exclusion is not an input. In that row the canonical terms include `u^6 B1-3u^8 B0`; after imposing `R1` and `H^P_1`, their leading `u^-1` terms cancel. This cancellation leaves the row to be imposed, but invalidates the claimed leading-pole contradiction. No inference below relies on that contradiction or on the superseded `d=1` exclusion.

## Full system retained

For each fixed valid first-layer datum and `d>=3`, the unresolved coefficient system is:

* `R: B^2-lambda*A^3=z^(5d-2)*G` coefficientwise across complete finite supports;
* `J: A_s*((d+2)G-zG_z)-(2d*A-zA_z)G_s=2*kappa*z*B` coefficientwise;
* every literal membership row `H^P_j,H^Q_j in C[u]` for `0<=j<=2d,3d` respectively;
* `kappa=a0'*b1-a1*b0' != 0`, `g0=b0^2-lambda*a0^3`, `G_w=B_q^2-lambda*A_p^3`, and both ordinary-index Jacobian endpoint equations;
* the stated second-layer slice, with all remaining array coefficients free and no coefficient localized except the required nonzero `kappa`.

The carrier reduction makes these constraints explicit, but neither it nor its finite arithmetic checks establishes emptiness. I have not obtained an exact elimination certificate for any specified valid first-layer fiber, nor a complete array satisfying all rows. In particular, no conclusion follows from checking a finite prefix, dropping membership rows, or treating `G2` as free independently of `R`.

## Outcome and precise block

**Scoped unresolved block.** The full `(2,3), d>=3` discriminator remains undecided. The missing mathematical input is a fiber-specific exact solution or no-solution certificate for the coupled finite coefficient ideal, after substituting the residue and every membership and endpoint row. A universal exclusion would additionally require a uniform argument over all allowed first-layer data and `d>=3`; a single feasible fiber would already disprove such an exclusion.

A decisive continuation should first name a valid first-layer fiber (including `r,S,alpha,beta,gamma,Z` and `d`), then solve that fiber's complete constrained system without dividing by any optional coefficient. Preserve the cancellation in `H^Q_2` when forming its pole constraints. This is a work target, not an assertion that such a fiber exists.

Base commit: `cad573c12911ab688aa21afc9cea734e9539237a`.
