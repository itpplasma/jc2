# Independent review: fixed delta-one profile

**Disposition: the scoped narrowing is correct as stated.** I found no discrepancy in the profile arithmetic, zero-J control, exact membership/power checks, tangent first-order no-go, or first nonzero-J compatibility. The calculation gives no existence or impossibility verdict for the complete `kappa != 0` coefficient system.

## Provenance and reproducibility

The frozen base resolves to `770d870f66b58c6869f3ddec12554760425113af`. SHA-256 values match `freeze.json` for `candidate.patch` (`61f830c6a0da7cf6af89eeb3e7500e67738f915e8b6f6e9cf275057b4146353c`), `result.md` (`0665e01eaf23926caf274469feb15cf98dd805d72e7d6fda47f9886d8c4df748`), and `verify_profile_control.py` (`cb66bee558c2ccd0f5fb67f737ce3b249aad8878b846b444c5b80095ad9078eb`). I ran the advertised verifier independently; it exits successfully and reports five P, seven Q, and five W membership rows, a full control power identity, zero-J coefficient rows for `kappa=0`, and first-row compatibility for symbolic nonzero `kappa`.

## Mathematical reconstruction

For `d=h=2,3` respectively (`d=2,h=2,k=3`), `L=hk-h-k=1`; hence `p=dh=4`, `q=dk=6`, `w=dL+2=4`, and `D=dhk-w=12-4=8`. These also satisfy `D=d(h+k)-2=8`. After dividing by the nonzero leading scalars, `A_0=r^2`, `B_0=r^3`, and the normalized common-power relation is `B^2-A^3=z^8G`.

The change `z=t^{-1}` gives `P=t^4A`, `Q=t^6B`, `W=Q^2-P^3=t^4G`. Differentiating the latter relation in `(s,t)` and substituting `J(P,Q)=kappa` yields

`A_s(4G-zG_z) - (4A-zA_z)G_s = 2 kappa z B`.

Expanding `A=sum_{i=0}^4 A_i z^i`, `G=sum_{j=0}^4G_jz^j` gives the stated `E_m`; its maximum potentially supported index is 8 and the `m=8` left side is zero since only `i=j=4` contributes with both weights zero. The power coefficient prescription correctly retains all coefficients through degree 12, with `G` determined by the same `A,B`.

For the control, put `X=r t^2`, `P_0=X^2+1`, `Q_0=X^3+3X/2`. Direct expansion gives `Q_0^2-P_0^3=-3X^2/4-1`, which has exact t-degree 4, while the leading terms are `r^2t^4,r^3t^6`. For `r=s^3(s-1)`, each summand of `X^n` has the form `s^a t^{2n}` with `a>=3n`; its membership row is a scalar multiple of `u^{4n+j-a}` and therefore has nonnegative exponent (including all rows `0..2n`). Constants also satisfy the rows. This proves P,Q membership; W is in the ring by closure, and the script independently checks its five literal rows. Since P,Q are both polynomials in X, their Jacobian vanishes identically. Thus it is a complete zero-J control only.

The tangent calculation is correct: for arbitrary polynomial perturbations of P and Q, the linear Jacobian term is `J(X, 2XV-(3X^2+3/2)U)`. For every polynomial T, `J(X,T)=r't^2 T_t-2rt T_s` is divisible by t. It cannot be a nonzero constant, so the first-order no-go applies to all polynomial directions, including the larger space before imposing membership constraints.

For the nonzero-`kappa` compatibility, the stated assignments are polynomial because `s^2|r^2` and `s^2|r^3`. Substitution gives `2B_0B_1-3A_0^2A_1=0` (the `z^1` power row), `E_0=0`, and `E_1=2kappa B_0`. They yield `Z=G_1/G_0-A_1/A_0=-kappa/(c_0s^2)` and satisfy the displayed ODE. The top two membership combinations are `U_P=U_Q=0`, `U_W=-kappa r^2`; the relevant degree bounds hold. This verifies compatibility through the claimed rows only.

## Scope boundary

The first-row assignment has not been extended to `z^2,...,z^7` of the power identity, `E_2,...,E_7`, or all remaining membership rows for a single nonzero-J pair. The zero-J control does satisfy the complete identities, but cannot witness `kappa != 0`. Consequently this packet establishes neither existence nor impossibility for the full nonzero-J system, and it supplies no claim outside the selected fixed profile/carrier.
