# Independent Luna review: side branches of the short boundary stub

VERDICT: INDEPENDENT-PASS-WITH-SCOPE for the source-side lattice and branch-removal theorem, conditional on the frozen short-stub coordinate theorem and the actual smooth projective completion hypotheses stated in `branch-extension.md`. The theorem does not establish target-map descent for a reducible branch, nor does it produce the short stub for a general row-8c source.

## Frozen inputs

- Base: `0e45682c7cd22def94ad3639b283b066cdb3e710`.
- Candidate patch SHA-256: `14c17cf71c9d625b082d19893ffbbfccdf040e087dee55653d1228307f5770fb` (matches `branch-frozen.patch`).
- Candidate SHA-256: `066bb497b06edb50d4af0d3d38a93d3c597fea9283d26e8ff229ce49011a1719` (matches `branch-freeze.json`).
- The short-stub dependency is reviewed separately; I rely on its stated conclusions and do not promote them here.

## Lattice claims: pass

The full boundary classes form an integral basis of the Néron–Severi lattice, so the intersection matrix is unimodular of signature `(1,n)`. The nonzero class `Z=M+E1` is isotropic. Each side-branch span is orthogonal to `Z`, and its intersection with the line `R Z` is zero because the full boundary classes are independent. In a Lorentzian space the restriction to `Z-perp` is negative semidefinite with radical `R Z`; hence each side-branch matrix is negative definite and nonsingular.

The determinant factorization is also valid for all branches at once. Eliminating their nonsingular blocks by Schur complements changes only the `E2` diagonal, since each branch attaches to `E2` by a single edge and distinct branches have no edges between them. The remaining matrix on `(M,E1,E2)` has determinant one for every value of that diagonal: its `M,E1` block has determinant zero and direct expansion gives one. Thus `det(B)=product_i det(B_i)`. Since `det(B)=±1` and every `det(B_i)` is an integer, every branch determinant is `±1`. This does not imply blowdown structure; the negative E8 Cartan lattice is indeed a valid lattice control.

## Actual-pencil geometry and the E8 control: pass

The reviewed short-stub theorem supplies a morphism `q:S->P1` with reduced infinity fibre `M+E1` and section `E2`; all other boundary curves are vertical. No branch can lie over infinity, since the full infinity fibre is exactly `M+E1`. For a finite value, connected fibres and the section imply that at most one connected component of the boundary away from `E2` lies in that fibre: each such component attaches to `E2`, and the section has only one point above that value. The affine fibre is a coordinate line by the short-stub theorem. Its projective closure is the unique retained integral component `R`, with multiplicity one. Accordingly the fibre is `F=R+sum m_C C` with positive integer multiplicities.

For a nonempty branch, connectedness makes `R` meet it. Since `F.R=0`, and all other fibre components have nonnegative intersection with `R`, this gives `R^2<0`; adjunction yields `K.R=2p_a(R)-2-R^2>=-1`. The fibre is a genus-zero fibre, so `K.F=-2`. If all branch curves had square at most `-2`, they are original smooth rational boundary components and adjunction gives `K.C=-2-C^2>=0` for each. The weighted sum would then give `K.F>=-1`, a contradiction. Therefore an actual nonempty side branch contains a `(-1)` curve. This excludes an entire negative E8 tree as such a branch on this source, although E8 satisfies the lattice-only constraints.

## Iterative contractions and source preservation: pass

After contracting a branch `(-1)` curve, the intersection matrix of the remaining branch is its Schur complement and stays negative definite. The descended pencil still has connected fibres and the retained fibre component has multiplicity one; when the branch remains nonempty the same intersection and adjunction argument applies. Thus `K.F=-2` and `K.R>=-1` force some remaining integral component `C` to have `K.C<0`. Because `C^2<0`, adjunction gives `2p_a(C)-2-C^2<0`, which is possible only for `p_a(C)=0` and `C^2=-1`. An integral curve of arithmetic genus zero on a smooth surface is a smooth rational curve, so Castelnuovo contraction applies. This avoids assuming every unselected component remains smooth or the intermediate boundary stays SNC.

Each selected curve is vertical, so the morphism to `P1` descends under its point contraction; the usual `pi_*O=O` local descent argument applies. The contraction centre lies on the boundary, and every curve contracted is disjoint from the affine open, so the original `X` remains exactly the same open surface. Noncontracted boundary components are unchanged near their generic points, preserving their divisorial valuations, including marked components on other branches. The remaining path to `E2` keeps the contracted point in the image of the boundary. Once the branch vanishes, the fibre is the reduced retained curve `R`; it has square zero and canonical degree `-2`, so adjunction makes it a smooth rational curve. Its intersection with the section is transverse, yielding the asserted local SNC boundary. The sequence does not alter other fibres.

The statement about retaining a plane completion is valid at the level needed here: every step is a smooth boundary `(-1)`-contraction, and the open surface remains the original `A2`; alternatively, the final SNC completion can be viewed through the standard boundary-blowup description of completions of this same plane. No target morphism is needed for these source assertions.

## Target-map condition and scope: pass as explicitly conditional

For the composite contraction `pi`, constancy of the actual target morphism on the contracted connected branch is necessary and sufficient for it to factor through `pi`. Necessity is immediate. For sufficiency, constancy gives a single image point; choose an affine target neighbourhood of it and shrink around `pi(T_i)` using properness, then descend target coordinate functions by `pi_*O_S=O_{S0}` and glue away from the contraction point. This is the standard morphism descent argument. The proof correctly leaves this condition unproved for a general reducible branch. The example with weights `(-2,-1)` and canonical orders `(-1,0)` demonstrates that the singleton order argument does not extend componentwise; it is a valid warning, not a refutation of descent.

The three-dimensional normalization control is outside the carrier: none of its data supply a smooth projective completion of the original plane with this rational pencil and boundary lattice. Nothing in the argument proves a dimension-free invertibility claim or the unrestricted JC2 statement.

No invalid bridge found within the stated conditional source theorem. The remaining upstream limitation is exactly as stated: general row-8c admission needs a producer for the short stub. Target descent for reducible branches also remains open and is not part of the source-side contraction conclusion.
