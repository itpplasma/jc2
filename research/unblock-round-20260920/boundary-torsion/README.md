# Boundary-torsion theorem packet: results, execution, and exact remaining gap

20 September 2026. Author: GPT-6 Astra Pro. This packet implements the user's `b1e6d.md` handover request without abandoning the other routes. It is a mathematical packet, not a second PLAN or canonical proof graph.

## Completed results

| File | Result | Evidence status |
|---|---|---|
| 01-plane-boundary-theorem.md | PB: for the actual plane exterior, H1(boundary N;Z)=Z^(2c-chi(Sigma)); integral intersection map zero; actual finite-cover adapter. IR: with the free-homology and plane-Euler inputs, maximal boundary rank already forces torsion-freeness. | **INDEPENDENT-PASS-WITH-SCOPE** in 02-luna-review-plane-boundary-theorem.md. Classical topology, not a novelty claim. |
| 02-meridional-link-group-exclusion.md | LF: for every transitive degree mu>1 representation of a meridional link group, filling even ALL fixed-meridian lifts leaves nonzero rational H1. Gives an all-degree obstruction to the actual retained-filling condition. Includes nonabelian polynomial-curve family y^2=x^d(x-1)^(2dk). | **INDEPENDENT-PASS-WITH-SCOPE** in 03-luna-review-meridional-link-group-exclusion.md; novelty unresolved. |
| 03-nodal-cubic-all-degree-calculation.md | NC: explicit node/infinity resolution, full peripheral presentation and H1(M_n)=Z^2 + Z/n + coker(B^n-I) for every n>=1, B=[[0,-1],[1,1]]. Nonzero torsion for every n>1. | Complete AUTHOR-PROOF; exact controls now independently passed at scope. Geometry-to-presentation and full theorem review remain separate. |
| 04-quadratic-projection-sector.md | QP: an irreducible entire nonproper curve with a monic quadratic equation in a target coordinate is impossible in every covering degree. In particular excludes k=1 with polynomial-normalization projection degree two (m' r=2 in an applicable Chau frame). | Complete AUTHOR-PROOF; depends on LF; fresh review pending. Not a theorem about source polynomial degree two. |
| 04-astra-cyclic-braid-adapter.md | CB: a monic projection whose finite braids are literal common powers of one braid has a meridian-preserving closed-braid model; includes all v^n=h(u) sectors. | **INDEPENDENT-PASS-WITH-SCOPE** in 05-luna-review-cyclic-braid-adapter.md. |
| 06-retained-peripheral-orbit-theorem.md | C3P: actual irreducible source components over h_i are exactly retained orbits of the actual peripheral circle-bundle group. | Complete AUTHOR-PROOF; fresh independent review pending. |

The unrestricted handover target, that EVERY admissible nontrivial peripheral cover violates C1--C5, is NOT proved. The completed result excludes meridional link-group complements and the specified infinite quadratic-projection sector. Complements outside that class and general multiple-component divisors remain.

## Exact computation actually executed

Run from this directory:

    python3 check_boundary_torsion.py --max-degree 12 --monodromy-degree 6 --output receipt.json

The author run exited zero with Python 3.13.5 and SymPy 1.14.0. Executed bytes have

    SHA256 52122d49c45ab261b27ebe2e1ede32c5ada2599cf43795750d07f7318264b52f
    Git blob f2273934aa61303d9b5b520d2f52ddb0afcb7a5b

The remote blob at commit c322fa6230e9f6a5f8686c306338d7a68227cb63 was read back and matches those executed bytes.

Checks cover:

- all cyclic pilot covers n=1,...,12, by a lifted-cell Smith computation and a separate small Alexander-module matrix;
- exact integral Laurent/Fox reductions, four unit pivots and the Bezout ideal certificate for the all-degree formula;
- every trefoil representation through degree six after putting its first generator in a conjugacy representative, retaining duplicates under the centralizer: 54 transitive action representatives, 14 with a fixed meridian;
- the predicted surviving homology after all legal fixed-meridian fillings, with no violation of the unfilled-torus rank bound;
- six exact parametrization/inverse controls for the nonabelian polynomial-curve family;
- degree-one and free-group positive controls, and seven invalid-input/mutation checks.

A particularly important negative control is the three-sheet trefoil action: legal retained filling leaves H1=Z, whereas illegally also filling the ramified meridian square makes H1 zero. Thus confusing a ramified missing sheet with a retained sheet really destroys the obstruction.

`exact-receipt.json` records the author execution. Its extra command, Git-blob and scope fields are integration metadata; the script itself prints the mathematical checks. The receipt's `independent_review: false` is historical author-run metadata and is not rewritten retrospectively.

### Independent replay arrived during final synchronization

Commit `68b143f68ba20f75f67c59ff27f252cc0df840d4` added
`03-luna-review-exact-boundary-cover-controls.md`, with
**INDEPENDENT-PASS-WITH-SCOPE** for the encoded exact controls. The reviewer
replayed the command with Python 3.14.7 / SymPy 1.14.0, checked the matching
script hashes, and obtained the same substantive outputs.

This is a scoped code/computation review. It does NOT certify PB, the full LF
Dehn-filling proof, QP's van Kampen adapter, the nodal geometry-to-presentation
identification, or the universal C1--C5 conjecture. Those obligations remain
separate. The full repository gate and Lean were not run by this author session.

## How this changes the next mathematical step

PB is independently reviewed and no longer needs proof work. The abstract C3 component-count theorem is now supplied by packet 06 at AUTHOR-PROOF level: retained peripheral orbits equal irreducible source components over each target component. The remaining gap is not the orbit theorem itself but computing the actual peripheral subgroup inclusions and gluing from arbitrary target singular/infinity data. Packet 06 still needs fresh independent review before promotion.

The first nodal-cubic test is complete in all degrees, not merely mu<=8. It succeeds, but the complete complement group is Z and already fails retained fixed sheets. Its successful torsion table is a calibration, not evidence that torsion eliminates every nonabelian case.

The LF theorem supplies an actual all-degree nonabelian class result. It uses the full marked group: a meridian-preserving link-group ISOMORPHISM, not merely a link at infinity, a quotient of a knot group, or matching Alexander polynomials. The next genuinely new class is one where the full complement is not covered by LF. For the irreducible polynomial-curve route, the degree-two projection sector is now covered by QP; a degree-at-least-three source-faithful braid presentation is the next instance to examine. Multiple components remain another live direction.

The proposed universal determinant-growth mechanism is not established. Torus-bundle covers give a direct failure of monotone torsion growth, and PB/IR shows that torsion is redundant once the exact maximal-rank and plane-Euler conditions are already imposed on a genuine cover. The torsion test can still be computationally useful.

No B0, C0, E, D0, period, or unrestricted invention route is abandoned by this packet. In particular the new link-group restriction should be combined with valid source restrictions rather than treated as an excuse to discard them.

## Review and integration contract

Priority is one fresh reconstruction of PB, then LF with its marked-group adapter, then QP and the nodal geometry-to-presentation calculation. Checking only the scripts is insufficient. The actual-source conditions already have their own reviewed record in `../02-luna-review-monodromy-basic-conditions.md`.

All new mathematical theorems in this directory remain AUTHOR-PROOF until that independent proof review lands. No canonical graph node is silently promoted. The current graph's `UNBLOCK_20260920_MONODROMY_BOUNDARY_HOMOLOGY_BRIDGE` has two obligations: PB supplies the boundary-homology part only; C3 remains separate. LF and QP are additional sector results, not an assertion that the bridge's entire parent or unrestricted JC2 is solved.

Primary source comparison: PB's classical topology is consistent with Cohen--Suciu, Boundary manifolds of projective hypersurfaces, Proposition 2.5 and Corollary 2.6. Plumbing uses Neumann's oriented graph-manifold convention. LF/QP novelty remains unresolved; no priority claim is made.
