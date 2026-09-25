# Independent review: polar-gap contact ledger and infinity refinement

25 September 2026. **PASS WITH SCOPE** for the conditional identities (1)–(10) and the stated resolution-dependence no-go. `UFC_SIGN` and JC2 remain open.

## Freeze and inputs

The candidate SHA256 matches `freeze.json` (`d73e7eef…cadef3928`). Every listed pinned input exists and matches its recorded SHA256. The frozen base commit resolves to `559294b3d840adee4f2121a7bf7b14e092650826`. The verdict below is conditional on the cited LC, RH-P, branchwise-contact, coefficient, and incidence adapters, as the result itself states.

## Checks

- **(1)–(3):** Summing the divisor of the relative differential over the geometric generic fibre of `P` gives RH-P, with pole coefficients `-(q_E+1)` and component genera as displayed. Equation (2) is its exact isolation of `D_0,E_*`. The lower bound `q_*+1=M_*+delta_*+1>=3`, together with `k_D<=mu-1`, gives (3); no term is omitted.
- **(4)–(6):** Intersecting the complete fibre with `D_0` gives (4). Intersecting (LC) with an affine component and using adjunction gives (5), including the `+A^2` correction; the same calculation for a vertical component gives (6). Multiplicity-weighting the complete component equations cancels vertical intersections by `F_p dot V=0` and recovers (1).
- **(7)–(8):** At a generic smooth point of `V`, write `P-p=u^m a`, `w=u^n b` with units at the center. Then `ord_V(dP wedge dw)=m+n-1+epsilon_V`, and the factor `dQ=-w^(-2)dw` gives `c_V=m-n-1+epsilon_V`. A point blowup away from other boundary curves retains the orders `m,n`; the relative canonical divisor gains the exceptional divisor, so `c_V'=c_V+1` and `epsilon_V'=epsilon_V+1`. The new exceptional meets only the strict transform of `V`, has arithmetic genus zero, and misses horizontal divisors, hence `R_V'=c_V+2=m-n+epsilon_V+1`. Iterating proves the claimed linear growth.
- **Marked data and scope:** The blowup centers can be chosen away from the strict transforms of `D_0,E_*`. Thus their maps and restriction degrees, `k_D0`, the polar orders and source-coordinate orders on `E_*`, the gap, and the affine open source are unchanged. The `mu` cap is a source-normalizer datum, not a claim that new completion valuations are added as membership tests. The result correctly limits the unboundedness claim to arbitrary allowed resolutions; it does not infer unboundedness on a fixed minimal model or on a vertical component meeting `D_0`.
- **(9)–(10):** The finite-point coefficient `c_V=m_V+n-1+epsilon_V^fin`, inserted in the complete incidence identity, gives the nonnegative complete residual because `Theta_V>=0`. Rearranging that identity yields (10), where other horizontal terms, polar terms, and neighboring vertical coefficients remain. This sign does not bound an individual marked summand. The polar gap is over target infinity, so no transfer to a finite target-point sign is supplied.

The Keller identity gives `Q|_A` nonzero differential along the smooth affine fibre, hence nonconstant; its projective normalization has a pole over `(p,infinity)`. Boundary blowups there are available without changing the affine source. The stated finite-fibre contact budget keeps vertical-only incidences in its vertical summand.

## Disposition

No invalid bridge found within the stated conditional scope. The identities establish a complete ledger and show that the raw target-infinity excess and neighboring residual depend on the chosen resolution. They do not yield a pointwise `Gamma_A` sign, a source-uniform bound on a specified minimal or canonical model, a positive-gradient source, a G09 exclusion, or a JC2 conclusion. The explicit nonclaims are appropriate.
