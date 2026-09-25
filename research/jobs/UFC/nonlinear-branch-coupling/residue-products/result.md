# Stacking finite-fibre Smith residues on one source

25 September 2026. **Exact arithmetic reduction with scope; no UFC_SIGN conclusion.**

## Claim and carrier

Fix one actual Keller pair, one smooth projective resolution of its (P)-pencil, and one marked finite-valued horizontal divisor (D_0). For any finite set of distinct finite values (p_1,\ldots,p_s), use the complete support of each fibre on this same model. The coefficient (k=k_{D_0}=\operatorname{ord}_{D_0}(dP\wedge dQ)) is one integer shared by all those fibres.

For fibre (p_j), write its complete vertical-column system as (b_j=M_jc_j), with integer (c_j), and let (U_jM_jW_j=\operatorname{diag}(\sigma_{j,1},\ldots,\sigma_{j,\rho_j},0)) be a Smith form. After separating (D_0)'s horizontal contribution, each nonzero Smith row has the form

\[
  \sigma_{j,i}\mid T_{j,i}-a_{j,i}k.
\tag{1}
\]

Here (T_{j,i}) retains the remaining horizontal terms, every pole, the adjunction terms, and the full-fibre incidence; (a_{j,i}) is the transformed complete incidence of (D_0) with that fibre. The zero Smith rows remain equalities (T_{j,i}=a_{j,i}k), not congruences.

## Exact cross-fibre arithmetic

For one row (1), put (g_{j,i}=\gcd(\sigma_{j,i},a_{j,i})). It is solvable exactly when (g_{j,i}\mid T_{j,i}). If solvable, set

\[
 n_{j,i}=\sigma_{j,i}/g_{j,i},\qquad
 r_{j,i}= (a_{j,i}/g_{j,i})^{-1}(T_{j,i}/g_{j,i})\pmod {n_{j,i}}.
\]

The inverse exists because the reduced coefficient is coprime to (n_{j,i}). Thus each row says (k\equiv r_{j,i}\pmod {n_{j,i}}). Across the finite collection of fibres, the nonzero Smith rows are simultaneously solvable exactly when every pair satisfies

\[
 r_{j,i}\equiv r_{j',i'}\pmod{\gcd(n_{j,i},n_{j',i'})}.
\tag{2}
\]

When (2) holds, the generalized Chinese remainder theorem gives one class (k\equiv r\pmod N), with (N=\operatorname{lcm}_{j,i}n_{j,i}). The complete set of integer solutions is that class, so it is infinite unless an independently established equality row or source bound further restricts (k). In multiplicative-character form these are compatible equations for roots of unity; multiplying such equations only produces another character in the subgroup they already generate and does not add a bound.

The same-source feature matters: treating the fibres as having separate (k_j)'s discards the common marked coefficient and misses the compatibility test (2). Conversely, the shared coefficient does not itself make the congruences contradictory. An actual contradiction would require source-derived values (T_{j,i},a_{j,i},\sigma_{j,i}) that violate single-row divisibility or cross-row compatibility, or a separately controlled zero-row equality.

## Scope and first gap

This proves the full arithmetic rule for stacking the torsion parts of the complete (VS) systems on finitely many finite fibres of one fixed model. It does not assert that any prescribed matrices or right-hand sides come from a Keller source. It also does not eliminate the zero-row equalities: those are the rational left-kernel projections already isolated in the vertical-left-kernel result, and require their own same-source comparison. The congruences can vary under boundary blowups, so a resolution-independent assertion needs an invariant model or a source theorem controlling that change.

**Disposition:** finite-fibre modular stacking alone is a scoped no-go for bounding positive (k_{D_0}): it either rejects a proposed arithmetic profile or leaves an infinite progression. The next useful step is to derive the actual cross-fibre Smith data from one source and show incompatibility, or prove a nontrivial zero-row equality / uniform source bound. No source sign restriction, exclusion, or JC2 conclusion follows.

## Controls and provenance

The fixed-fibre Smith criterion and its distinction between rational equalities and torsion are from `research/jobs/UFC/nonlinear-branch-coupling/congruence-budget/continuation-20260925/result.md`; its matrix illustration is explicitly not source-realized. `research/jobs/UFC/nonlinear-branch-coupling/two-fibre-comparison/result.md` rules out subtracting smooth Abel defects (both vanish) and notes that singular components have no canonical cross-fibre Picard identification. The reviewed vertical-specialization identities retain the full fibre but their multiplicity-weighted sum recovers RH-P. These controls motivate the exact arithmetic stacking above; none supplies actual-source Smith data at two critical values.

This is a worker derivation for `UFC/nonlinear-branch-coupling/residue-products`; it has not received fresh independent review and changes no graph, queue, plan, or promotion state.
