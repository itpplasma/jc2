# Normalizer comparison: RNS versus row-8c conductor data

**Verdict: PRECISE BLOCK.** No RNS analogue of the row-8c residue-conductor mechanism is established from the reviewed B0 input. This is an evidence/scope conclusion, not a proof that no such analogue can exist.

## Claim and scope

The question is whether the row-8c conductor/residue mechanism can be transferred to the B0 literal-RNS source while preserving identical source and target normalization data. The comparison is restricted to the reviewed B0 lower-bound/strata packet and the archived conductor-companion theorem.

## Evidence

The row-8c theorem fixes one original polynomial Keller map `F=(P,Q): A^2 -> A^2`, its full finite normalization `X`, the complete reduced nonproper-value divisor `Delta`, and its normalization components `D_i^nu=A^1`. Every boundary component is an affine line `E_j=A^1` with a specified polynomial normalization map `psi_j:E_j -> D_i^nu`. For the full target conductor generator `H_i`, it constructs the actual companion ideal using

`h_j = H_i(psi_j)/psi'_j`,

proves this is polynomial and identifies the boundary scheme `C[w_j]/(h_j)`, including quotient-point corrections. The residue, scheme length, and induced Hamiltonian are all computed on that same `X` and those same maps. See archived `docs/conductor-companion-intersection.md`, §§1–6 (commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`).

The B0 review at `/tmp/jc2-low-first-20260926/B0-archived-review.md` establishes, in its generic-centred literal-RNS frame, the inequalities
`d_alpha >= m'_alpha*r*(s-1)`, `r*sum m'_alpha*kappa_alpha >= mu-1`, and `R_fin >= (s-1)(mu-1)>0`; it also gives clean-point and three boundary-stratum formulas for `Delta=ord_p(eta_i)-ord_p(H_i)`. These are valuation and ramification constraints. The packet does not specify a common finite normalization `X`, the full target divisor and its normalized components, or maps `E_j -> D_i^nu` with local degrees and retained/missing markings matching the conductor theorem. The graph-referenced working-tree evidence file `research/frontier-parallel-20260920/B0/52-luna-review-adjunction-sign-strata.md` was absent; the supplied extracted archived review was used instead.

## First gap

There is no exhibited identification of the B0 source and target normalization data with the row-8c data: in particular, no maps `psi_j`, complete target conductor `H_i`, and proof that the B0 residue is the pullback of the residue of that same complete target divisor. Without these, the key expression `H_i(psi_j)/psi'_j` is not defined for the RNS carrier, and the row-8c scheme-length and Hamiltonian conclusions cannot be transported. The B0 valuation formulas alone do not provide this missing data.

## Nonclaims

This does not refute a future RNS conductor construction. It does not challenge the B0 lower bound or boundary-stratum identities, nor the row-8c theorem on its own carrier. It gives no JC2 or global-sign conclusion and does not infer that the relevant finite ramification contribution vanishes.

## Next distinct falsifier

Produce one explicit B0/RNS carrier with the same fixed finite source normalization and full target divisor as the proposed row-8c application, list every boundary component and retained/missing mark, and give the normalization maps `psi_j` and their local degrees. Then compute the complete target conductor and compare the pulled-back residue and actual companion ideal on that carrier. A mismatch in ring, target component, map, or marking falsifies the proposed transfer; exact agreement would reopen the analogue for review.
