# R16-C0 contradiction and falsifier registry

17 September 2026. Checkpoint 21. F01-F178 from checkpoint 20 and its ancestry remain operative except where explicitly extended below. Rational/formal controls are never polynomial JC2 counterexamples; finite checks are never universal proofs.

| ID | Label | Exact result, control, or rejected inference |
|---|---|---|
| F179 | INDEPENDENT-PASS | Primitive `(1,2)` simple-cluster residue: for an index-one branch `z=alpha+a t+O(t^2)`, `Res(x dy)=-a/alpha`. Individual polynomial Keller exactness forces `a=0`. |
| F180 | INDEPENDENT-PASS | Arbitrary-r simple-cluster divisibility: `ord_alpha p_j>=max(0,r-floor(j/2))` for `1<=j<2r`. For a maximal-span squarefree face, even `u` forces `p1=0`; odd `u` leaves `p1=C^r z^-k T`, `k=floor((r-1)/2)`, `deg T<=k`. |
| F181 | INDEPENDENT-PASS | In the strongest even-u `(1,2)` sector, `p1=0` forces `q1=0` and `q2=(s/r) beta C^(s-r)p2`. With `p2=C^(r-1)h`, the row-4 forcing is canceled by the exact common-root particular `D4=beta*s*(s-r)/(2r) C^(s-2)h^2`; raw row 4 is not an obstruction. |
| F182 | INDEPENDENT-PASS | Pre-parameter nonsplitting: at a simple root, a first split at `nu<delta` is governed by a characteristic polynomial over `C`, hence Hensel-factors the degree-r cluster into proper factors. The residue field of a branch in a factor of degree `k<r` has degree at most `k`, contradicting the independently passed degree-r target limit. Thus all roots share a complex prefix through order `delta-1`. |
| F183 | AUTHOR-PROOF | High-degree Faber band: current main claims `c_m=0` for `s*max(u,v)<=m<=s(u+v)` and `h not|m` in a full scalar Faber/native-rectangle sum. This is stronger than F174; no complete all-index triangular proof was independently reconstructed here. |
| F184 | EXACT-COMPUTATION | `preparameter-verification.json` reports 6/6 exact symbolic checks for row-2, row-4 and coordinate-Jacobian identities. It does not prove F182. |
| F185 | OPEN | Global common-prefix adapter: the local recentering `z->z-z_*(t)` is not a polynomial source automorphism. Rootwise common coefficients have not been assembled into original-ring divisibility/support or a legal decreasing move. |
| F186 | OPEN | Terminal Newton transverse equation: `J_(t,W)(P,Q)=kappa t^(delta-2)/z` is exact after scaling, but no stronger-than-immersion consequence, target-degree drop, legal descent, or counterexample is known. |

## Scope guards retained

- Rational or formal source changes are not polynomial automorphisms.
- Fixed weights or fixed surfaces are not arbitrary-plane coverage.
- Common powers, toric recenterings or approximate roots are not coordinates without a legal polynomial map.
- Finite truncations, bounded supports and CAS certificates are not polynomiality theorems.
- Linear bracket equations do not replace decomposability of an actual pair.
- Family exclusions do not imply unrestricted JC2.
- Singular parametrization multiplicity is not normalized finite-end ramification.
- Aggregate residues do not replace componentwise original-source data; F179 uses individual zero residues.
- P2 selected finite-image and `c_E>=2` hypotheses remain mandatory.
- Any terminal inverse consumer must construct `A,B` and verify all four identities separately.

## Execution scope

Fresh GitHub refs and exact files were read. The toric individual-residue calculation, Weierstrass valuation staircase, native row-one support consequence, row-2/row-4 identities, and pre-parameter Hensel/field-degree contradiction were independently reconstructed. Exact symbolic checks independently reduced the row-2 and row-4 residuals to zero, and a separate product expansion checked the valuation bound for `r=2..5`. The producer 6/6 artifact was inspected. The high-degree Faber coordinate band remains AUTHOR-PROOF in this checkpoint. Producer-wide suites, repository-wide gate, Lean build and formal proof were not rerun.

OPEN
