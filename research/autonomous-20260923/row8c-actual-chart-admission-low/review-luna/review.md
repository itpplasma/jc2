# Independent Luna review: removing one extra boundary leaf at E2

23 September 2026. **INDEPENDENT-PASS-WITH-SCOPE** for the single-leaf contraction and Keller target descent under the stated full-boundary hypotheses. The specific bb2/NQ chart consequence is conditional on the additional corridor, self-intersection, valence, and marked-pole hypotheses stated in the corollary. This does not produce those hypotheses from abstract row-8c cable data and does not establish universal chart admission.

## Frozen input

- Base: `5808ce0a0fff3be9221cfc5b51e5dbba77f22382`.
- Candidate patch digest: `e7df6b027253236bc5bff92203954db6a3befb6c8475004338dc8b347be5a203`, matching `single-leaf-freeze.json` and `single-leaf-frozen.patch`.
- Candidate proof SHA-256: `e9e8adf57ab2b43ff94ffa1f39280e80fddf3479d85e55c77ccf5f701441ba03`.
- Source hashes in `source-pins.json` match the cited C/201, C/202, bb3 review, and E1 transfer dossier.
- First invalid bridge: none within the conditional theorem's stated scope.

## Full boundary lattice and sign

For a completion obtained from `P2` by boundary point blowups, the class of the line and the total-transform exceptional classes give an integral basis of `NS(S)`. Replacing total transforms by strict-transform boundary components is an integral triangular change of basis with diagonal entries one. There is one boundary component for the initial line and one for each blowup, so the full boundary classes are a basis. The intersection form is unimodular and has signature `(1, |D|-1)` by the blowup description of `NS(S)`.

Order the full matrix with `H` last and let `A` be the matrix after deleting `H`. Since `H` meets only `E2`, expansion gives `det(B)=H^2 det(A)-det(A without E2)`. In `A without E2`, the `M,E1` block is `[[−1,1],[1,−1]]` and is disconnected from all other vertices; its determinant is zero. Hence `det(B)=H^2 det(A)`. Both determinants are integers and `det(B)=±1`, so `H^2=±1`. The class `Z=M+E1` is nonzero, isotropic, and orthogonal to `H`; it is independent of `H` because the boundary classes form a basis. In signature `(1,n)`, the orthogonal complement of a nonzero isotropic vector is negative semidefinite with radical its span. Thus `H^2<0`, giving `H^2=−1`.

This argument does not assign a determinant or filling to a selected subgraph; the zero minor follows from the actual full boundary and the exact leaf incidence.

## Contraction and target map

Castelnuovo contraction of the smooth rational `(-1)` curve `H` gives a smooth projective `S0`. Because `H` is a leaf, the image point lies on the image of `E2` away from other boundary components, and contracting it preserves SNC. The complement remains exactly the same open `X`; every other boundary valuation is unchanged and only `E2^2` rises by one.

For the actual Keller pair, `dP wedge dQ` is a nonzero constant multiple of the source volume form on `X`, so its divisor on `S` is supported on the full boundary. Intersecting this divisor with the boundary curves and using adjunction gives, successively, `kappa_E1=1`, `kappa_E2=−2`, and `kappa_H=−1`, from `kappa_M=2`, `M^2=E1^2=−1`, the stated incidences, and adjunction `K_S.C=−2−C^2`.

At generic points of divisors the residue field extensions are separable in characteristic zero. If `H` maps dominantly to an affine target curve, the pullback volume form has order `e−1≥0`; if it maps dominantly to target infinity, whose volume form has order `−3`, the order is `−3e+(e−1)=−2e−1≤−3`. Both contradict `kappa_H=−1`. Thus `phi(H)` is a point. A morphism constant on the fibers of the proper blowdown descends: locally around its image, properness lets one choose a neighborhood whose full inverse image maps into an affine target chart, and `pi_*O_S=O_S0` descends its coordinate functions; away from the contracted point `pi` is an isomorphism. This establishes a morphism `phi0:S0→P2_target`, not merely a topological plumbing simplification.

## Chart scope and controls

Under the stated extra corridor conditions, contracting `H` changes `E2^2=−3` to `−2` and leaves the marked `M,N` valuations and all other data in place. With `E3^2=−4`, `E3` valence two, no other extra neighbor at `E2`, and the remaining reviewed NQ marked-pole hypotheses, the resulting full twig is the one in the reviewed bb2/NQ reconstruction. That reconstruction is for the same unchanged `X=A2`, so its `C[f,u]` coordinates and lawful beta normalization are global polynomial coordinates on the original source; the cited E1 degree-transfer result then applies at its reviewed chart scope.

The initial four-curve hypotheses alone do not imply the extra corridor or markings in that NQ corollary. This theorem repairs the one-free-leaf obstruction recorded in `findings.md`: an arbitrary extra free blowup at `E2` can be reversed when it is the only stated extra leaf. It does not prove that all branches, arbitrary plumbing modifications, or cable-cover data can be reduced to the desired corridor. The explicit bb2 Morrow/Ramanujam model has Jacobian zero, so it is a boundary control and not an actual Keller counterexample to target descent. The dimension-two input is the full surface intersection lattice, adjunction, and contraction of a rational boundary curve. The three-dimensional normalization control in `docs/control-normalization.md` has no such boundary curve configuration; this result supplies no implication that would force that control to be invertible.

The cited C/201–202 interface supplies an actual full SNC source boundary with S3 plumbing boundary. The present proof uses that provenance only when the surface is an actual resolution of the original source; the determinant/contraction argument itself is a conditional surface theorem. No computation is load-bearing.

## Iteration over several leaves

The same determinant argument iterates for any finite set of pairwise distinct boundary leaves `H_i`, each adjacent only to `E2`, while `M-E1-E2` remains as stated. For each `H_i`, delete it and then delete `E2`: the resulting principal minor still has the disconnected `M-E1` block of determinant zero, regardless of the other leaves or the rest of the tree. Thus `H_i^2 det(A_i)=±1`; the isotropic vector `M+E1` is orthogonal to every `H_i`, and each `H_i` is independent of it, so every `H_i^2=−1`. They can be contracted successively; each remains a boundary leaf and only raises `E2^2` by one. The target-map descent applies at each step. In particular, if initially `E2^2=−2−k` and there are exactly `k` such leaves, contraction of all `k` yields `E2^2=−2`.

This iteration does not cover leaves with additional neighbors, a branch meeting another member of the corridor, or a configuration where contraction ceases to leave SNC. Nor does it prove that every non-corridor component can be removed. The initial single-leaf theorem is therefore valid as stated, and this finite star-of-leaves extension is a direct consequence under the exact incidence conditions above.
