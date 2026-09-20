# Luna review: HK thickening candidate

20 September 2026. **PASS WITH SCOPE.** Frozen at
`origin/main@8a916097323698338fd126b6eeff6f7d84e905f7`; candidate digest
`ff6239c6b8dfd8aacdf5ccd7c659cfd54f4e0b6968867142d7a15074caf907d2`.

## Passed construction

- The reviewed surface is sound and `alpha` is in `Omega^1_{S/C}`. Hence
  `Phi_HK=[Pbar dQbar-alpha_bar]` is well-defined in the vector-space quotient
  `Omega^1_T/dT`, with `T=S/(HK)`; `dT` is not claimed to be a `T`-submodule.
- Near `E`,
  `H=s^2/A`, `K=st/A`, and `HK=t s^3/A^2`. Generically
  `T^ = C[t,t^(-1)][[s]]/(s^3)`; at `V=0` it is instead locally
  `C[[t,s]]/(t s^3)`. The third-order thickening is real, but its full
  normalization/conductor/infinity presentation is not yet supplied.
- Primitive descent gives `J=1 => P dQ-alpha=dR` with `R in S`, hence
  `Phi_HK=0` at the stated scope.
- Exact local replays give nonzero `Phi_HK` for the non-Keller controls
  `P_c,Q_c` and `P_*=L,Q_*=H`; these do not test the Keller implication.
- The Gelfand--Leray identity and commuting Hamiltonian derivations are correct
  under `J=1`, but no global period or `S`-preserving saturation theorem is
  derived. Localized/formal, node/cusp, boundary-unit and `F_m/G_N` controls
  remain scoped controls; automorphism claims should be restricted to the
  reviewed triangular class.

## Failed bridge and scope

The first unsupported implication remains exactly
\[
J(P,Q)=1,\quad (P|_E,Q|_E)\text{ nonconstant}
\Longrightarrow
\Phi_{HK}(P,Q)\ne0
\]
in a global conductor/infinity quotient. No proof of global nonvanishing,
normalization at infinity, or a uniform coefficient lemma is supplied. The
collision stratum `V=0`, residual `C/C_H` data, other missing components and
target infinity require separate treatment. No JC2 closure follows.

## Finite Luna tasks

Compute the full `T` normalization/conductor including `V=0` and residual
curves; derive a uniform coefficient nonvanishing lemma for genuine Keller
pairs; and replay `Phi_HK` on formal/localized controls without promoting finite
recurrences.
