# Independent audit: parity-spectral template theorem

Date: 2026-09-21

Frozen commit: `686d4f84e36af089cf7a2d71f748d5fbd4e95f26`

Candidate: `research/frontier-parallel-20260921/UNIFORM/parity-spectral/01-parity-spectral-template-theorem.md`

Candidate blob SHA-256 at that commit:
`a1b4c80b83c4e19b8b473a2f6b17549196dff4c3b9721d5ebd1048d954ba8904`

## Verdict

VERDICT: PASS (scoped to §1 and the §2 mod-2 surface input).

REVIEWED SCOPE: the all-size finite bipartite multigraph theorem under
`det(C)` odd and `rho(A(C)) <= 2`, including disconnected components,
component blocks, equality cases, and the converse; and §2's geometric/
algebraic intersection parity and mod-2 basis implication. I did not review
the cited literature, source spectra, filling construction as a source
theorem, or any polynomial producer.

FIRST BAD BRIDGE: none in the reviewed scope.

## §1 audit

1. Since `det(C)` is odd, `C` is invertible over `F_2`. Reordering rows and
   columns by connected components of the support multigraph makes the
   reduced matrix block diagonal, with each block a map from its component's
   column space to its row space. An invertible direct sum forces every block
   to be square and invertible over `F_2`; hence every component is balanced
   and isolated vertices are absent. This correctly handles a globally square
   matrix with rectangular component blocks.

2. The strict Perron argument applies to weighted and non-induced connected
   subgraphs. A double edge has radius two, so any component containing an
   edge of multiplicity at least two must be exactly the two-vertex double
   edge (multiplicity greater than two would make the extension strict).
   Its block is `[2] = [0]` over `F_2`, contradiction. Thus the support is
   simple. A cycle has radius two; equality forces the component to be the
   cycle, whose every biadjacency row has two ones and therefore kills the
   all-ones vector over `F_2`. No cycle survives, so components are trees.

3. A `K_(1,4)` subgraph has radius two with positive vector (centre `2`,
   leaves `1`). Equality would make it the whole component, but its colour
   classes have sizes `1` and `4`, contradicting the component-block
   invertibility. Hence degrees are at most three. For two trivalent
   vertices chosen with no trivalent vertex between them, the path together
   with the first two off-path edges at the endpoints has a positive
   radius-two eigenvector (value `2` on the path and `1` on the four leaves).
   Equality forces the whole component to be this double fork. The two leaves
   at one fork have the same neighbour, so their rows (or columns) agree over
   `F_2`; the component block is singular. Thus there is at most one
   trivalent vertex. A component with none is a path, and balance gives an
   even number of vertices, namely `A_(2k)`.

4. For one trivalent vertex, sort arm lengths `1 <= a <= b <= c`. Eliminating
   the positive-definite arm blocks from `2I-A` gives the necessary condition
   `1/(a+1)+1/(b+1)+1/(c+1) >= 1`, with the endpoint inverse entry
   `a/(a+1)`. The case split is complete:

   * `a >= 3` is impossible (`sum <= 3/4`);
   * `a=2` forces `(2,2,2)`, which has seven vertices and is unbalanced;
   * `a=b=1` has duplicate leaf rows/columns over `F_2`;
   * `a=1,b=2` gives `2<=c<=5`; `c=3,5` are unbalanced, while `c=2,4`
     are exactly `E6,E8`;
   * `a=1,b=3` forces `(1,3,3)`, whose colour-class sizes are `3,5`;
   * `a=1,b>=4` is impossible (`sum <= 1/2+1/5+1/5`).

   Therefore the only components are even paths, `E6`, and `E8`. The
   radius-two equality cases have all been excluded, so every surviving
   component has radius strictly below two. Conversely, each listed graph
   has a unique perfect matching, hence its biadjacency determinant is
   `+/-1`; disjoint unions give odd determinant after component ordering.
   No ADE or Smith-normal-form import is needed.

## §2 mod-2 surface input

For `g` disjoint `a_i` and `b_j` curves on a genus-`g` one-boundary surface,
the geometric crossing number `C_ij` and oriented algebraic intersection
`M_ij` have the same reduction mod 2: `C = M (mod 2)`. If the `2g` classes
are an `F_2` homology basis, the surface intersection matrix
`[[0,M],[-M^T,0]]` is nonsingular over `F_2`. Since in characteristic two
its determinant is `det(M)^2`, this forces `det(M)=1` and therefore
`det(C) = 1 (mod 2)`. This is the only implicit one-line congruence in the
packet; it is valid and requires no integral basis.

The matrix supplied to the spectral theorem is the geometric `C`, not the
signed `M`. The packet correctly does not replace the geometric spectral
bound by homological data. Any later use of a filling/two-multitwist
zero-entropy argument is conditional source/topology input, not part of this
mod-2 implication and not certified here.

## Conditional suffix and nonclaims

The theorem is a finite matrix reduction only. This review does not certify
that an actual polynomial pencil supplies the `F_2` basis, geometric
intersection matrix, or `rho(A(C)) <= 2`; it does not certify filling,
infinity monodromy, marked node meridians, connectedness, or any Keller/JC2
conclusion. The explicit `C=I_2` disconnected control is consistent with the
theorem and prevents a connectedness promotion.

REPLACEMENT ARGUMENT: none required.

UNNECESSARY DEPENDENCIES: the reviewed graph proof is self-contained; no
literature ADE classification or Smith import is needed. The §2 parity step
uses only the nonsingular mod-2 surface intersection form.

REOPENING CONDITION: reopen only if the component-block reduction, an
equality-case exclusion, or the exact geometric matrix/basis hypotheses are
changed.
