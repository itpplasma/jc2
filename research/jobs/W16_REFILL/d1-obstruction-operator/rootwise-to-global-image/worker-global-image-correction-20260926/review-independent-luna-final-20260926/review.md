# Independent review: final corrected membership and residual system

**VERDICT: PASS.** The exact v2 candidate corrects the `H^Q_2` exponent, lists all seven literal membership rows correctly, and states the remaining fixed-profile test as one coupled finite-array system. It claims neither a full-array solution nor an exclusion.

## Freeze and scope

The base commit `075839cf83adaedef6a47540453b9ad72e1af460` equals `HEAD` and exists. The v2 result hash equals the freeze. The strict-membership source, full-array cut, endpoint-overlap note, and finite-image audit hashes each match both the worktree and the frozen base. The prior v1 candidate hash matches its worktree file; that input is part of this uncommitted packet and is not present in the base commit. See provenance for exact hashes and this distinction.

I reconstructed the claims from the canonical membership formula and the frozen source packets, without relying on the earlier review. Scope is only `d=1,p=2,q=3,deg(r)=3` under the stated unchanged-pair setup.

## Membership reconstruction

The source formula is

```text
H_j(u)=sum_(ell=j)^n (-1)^(ell-j) binom(ell,j)
                    u^(2*ell+j) c_ell(1/u) in C[u].
```

For `P=X+A1*t+A0*t^2`, its three rows expand as

```text
H^P_0 = X - u^2*A1(1/u) + u^4*A0(1/u),
H^P_1 = u^3*A1(1/u) - 2*u^5*A0(1/u),
H^P_2 = u^6*A0(1/u).
```

For `Q=B3+Y*t+B1*t^2+B0*t^3`, its four rows are

```text
H^Q_0 = B3(1/u) - u^2*Y(1/u) + u^4*B1(1/u) - u^6*B0(1/u),
H^Q_1 = u^3*Y(1/u) - 2*u^5*B1(1/u) + 3*u^7*B0(1/u),
H^Q_2 = u^6*B1(1/u) - 3*u^8*B0(1/u),
H^Q_3 = u^9*B0(1/u).
```

These signs and exponents follow termwise from the formula; the seven rows in v2 are exact. In particular, the previous `u^4*B1` transcription for `H^Q_2` is wrong: for `ell=2,j=2`, the exponent is `2*2+2=6`.

The leading-coefficient cancellation also checks. From `H^P_1`, with `deg(A0)=6`, polynomiality forces `deg(A1)=4` and `lc(A1)=2*alpha*rho^2`. R1 and `A0=alpha*r^2`, `B0=beta*r^3` give `B1=(3*beta/(2*alpha))*r*A1`, hence `deg(B1)=7` and `lc(B1)=3*beta*rho^3=3*lc(B0)`. In `H^Q_2`, the degree-leading terms both have exponent `u^-1` and cancel; every lower-degree term has nonnegative exponent. Thus this row gives no separator.

## Residual-system check

The exact residual description agrees with the frozen endpoint and full-array inputs. It retains R0--R2, defines the same `G0,...,G3` through R3--R6 (including `G3=B3^2-lambda*X^3`), retains K1--K2 after K3--K4 are consequences of the leading forms and R1, and imposes all seven rows above. It also retains the low endpoint `X'Y-A1*B3'=kappa`; after substituting the endpoint-overlap parameterization of `X,Y`, this is exactly the stated E0 cut. The same scalar `T` and polynomial `B3` remain coupled across these constraints, and polynomial termination is still required. This matches the finite-image audit's warning that layer-two local-to-global compatibility does not by itself solve the later same-array rows.

The candidate accurately leaves the residual system undecided. It does not infer an extension from the layer-two image, nor infer emptiness from the corrected membership row.

**FIRST BAD BRIDGE:** none in the revised candidate. In the superseded cut, the `H^Q_2` exponent was transcribed as `u^4*B1`; the resulting `u^-3` contradiction fails.

**REPLACEMENT ARGUMENT:** the exact `u^6*B1-3*u^8*B0` row and leading cancellation above repair that step; no argument deciding the full residual system is supplied or claimed.

**CONDITIONAL SUFFIX THAT SURVIVES:** the leading-degree consequences of `H^P_1` and R1, the corrected polynomiality of `H^Q_2`, the full R/J/H endpoint residual test, and the layer-two result at its exact stated scope.

**NON-CLAIMS:** no full-array pair, no empty-fiber proof, no source admission, and no transfer beyond the fixed profile.

**REOPENING CONDITION:** exhibit a common polynomial tuple satisfying every stated R/J/H row and endpoint, or prove that fixed-data fiber empty using the corrected rows.
