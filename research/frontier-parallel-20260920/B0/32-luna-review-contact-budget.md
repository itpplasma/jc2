# Luna review: degree-one cusp components and unit lattice

**Base:** `3c4ac79a` (20 September 2026). **PASS-WITH-SCOPE / REPAIRED.**

Assume `J(P,Q)=1`, coprime `r,s>1`, `beta != 0`, the target origin in the
finite-etale open, and squarefree
`T=Q^r-beta^r P^s=c product_i T_i`. In the all-`f_i=1` branch, the normalized
component has parameter `z`, affine normalization
`P1 \ ({infinity} union M_i)`, and completed cusp ring `C[[z^r,z^s]]`.

For the gap set of `<r,s>`, the unit map is correctly

    A_i^*/C* -> L_i,
    L_i={ (n_lambda): sum_lambda n_lambda lambda^(-k)=0 for every gap k }.

Log/exp gives completed-local membership and faithful-flat descent gives the
actual affine ring membership after the standard Noetherian completion check.
If `|M_i| < min(r,s)`, the first gap equations are a nonzero Vandermonde
system, so `A_i^*=C*`.

For `mu>1`, a maximal-total-degree factor must carry a nonconstant
cross-component unit. Otherwise every other factor is `a_j T_i+c_j`, so
`T=Phi(T_i)`. A root `eta` of `Phi'` makes the level curve
`V(T_i-eta)` satisfy `dT=0`, contradicting

    dT=r Q^(r-1)dQ-beta^r s P^(s-1)dP,
    dT=0 iff P=Q=0,

whose zero set is finite. Consequently every such component has at least
`min(r,s)` finite missing parameters, and the injective cusp parametrization
gives `#(A_F cap C_beta) >= min(r,s)`.

The note must say “the level curve `V(T_i-eta)`,” not “the component `C_i`.”
The localized Jacobian-one pair in the note and the non-Keller `F_m` controls
show that the unit lattice alone does not close B0.

**First unsupported implication:** the literal RNS/Keller equations force
`L_i=0` for some maximal factor, or otherwise provide an upper finite contact
bound contradicting the new lower missing-point count. No B0 or JC2 closure
follows.
