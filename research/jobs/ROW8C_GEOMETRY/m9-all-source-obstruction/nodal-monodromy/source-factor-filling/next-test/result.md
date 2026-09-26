# Frozen m=9 source data do not determine the filling factors or access words

26 September 2026. **PRECISE BLOCK; no actual-source character obstruction obtained.**
Consumer: `ROW8C_GEOM_CONSUMPTION`; capsule:
`ROW8C_GEOMETRY/m9-all-source-obstruction/nodal-monodromy`.

## Check against the frozen carrier

The frozen source-factor packet states its input as one hypothetical, unchanged
plane pair (F=(P,Q)) with (J(P,Q)=c\ne0) and the complete reduced divisor
(S=\bigcup V(d_\ell)), but supplies neither polynomial (P,Q), nor equations
(d_\ell) for all components of (S). The frozen m=9 data add the target pencil
(H), the two named target fibres, the rational parametrization of \(\Gamma_3\),
selected normalizer primes, their local valuations/orders at seven marked roots,
and abstract degree-216/27 permutation actions. They provide no derivation of
(P,Q) or of the complete omitted locus (\pi(Y\setminus X)). In particular,
the chart identity for (dP\wedge dQ) and the orders
\(\operatorname{ord}_{M_i}g_i(P,Q)=3\) constrain selected valuations; they are
not polynomial equations for (P,Q) and do not identify every component or
factor of (d_\ell(P,Q)).

Consequently (1) in `../result.md` is a correct formal factorization for an
actual source, but no (f_{\ell j}), component count (n_\ell), or full list of
source meridians can be computed from this frozen carrier. The local 3-cycle
calculation determines inertia type at the marked branches only. It supplies
neither common-base conjugators nor supports in a single labeled fibre.

## Exact data needed to resume

A source-specific computation requires, in one common \((x,y)\leftrightarrow(P,Q)\)
frame:

1. Exact (P(x,y),Q(x,y)), coefficient field, and verified constant nonzero
   Jacobian (or an equally explicit presentation of the same source field
   extension and embedding (\mathbb C[P,Q]\hookrightarrow\mathbb C[x,y]\)).
2. The complete reduced affine nonproper divisor (S=\pi(Y\setminus X)): every
   irreducible target equation (d_\ell(P,Q)), with all retained/missing markings
   and the full finite-normalizer decomposition that certifies completeness.
   Include the projective closures and every source/target infinity branch used
   in the chosen completion; do not infer completeness from the named roots.
3. Exact factorization of every (d_\ell(P(x,y),Q(x,y))), followed by a common
   (x_0\in\mathbb A^2\setminus\bigcup V(f_{\ell j})), its target image, and
   based access paths from that same (x_0) to all factor meridians. Record the
   induced labeled-sheet permutations (or certified analytic continuation data)
   in the one common fibre. If the intended comparison is through (W), also
   give the paths' images in its pinned target frame and compute all extra
   component meridians, rather than assuming target relators hold in (U).

With these inputs, the factor meridians normally generate the source filling
kernel. An actual-source obstruction would be a well-defined nonzero character
of the actual sheet-stabilizer quotient after **all** those actual meridians
are killed; that contradicts \(\pi_1(\mathbb A^2)=1\). To use the existing
period-one character certificate, one must first show that its abstract action
receives these actual based meridians with the computed images. The certificate
currently fills the candidate's 18 fixed nodal meridians in an abstract marked
target action. Its nonzero character rejects that descended candidate; it does
not by itself evaluate any actual (f_{\ell j}) or actual based source loop.
Conversely, zero abelianization would not prove that the filled group is trivial.

**Exact falsifier of this block.** A frozen same-source packet giving the exact
pair, complete divisor/decomposition (including infinity bookkeeping), all
factorizations, and the common based path/permutation table would falsify the
missing-data finding. A resulting nonzero character after the complete actual
filling would reject that specified source action. A source action killing the
complete filling kernel and matching all paths would remove this block, while
still requiring the separate universalization needed for an exclusion over all
admitted actions.

**Disposition.** The frozen m=9 constants and local normalizer ledgers do not
suffice for factor-by-factor filling or common-path monodromy. The current
character remains an abstract-candidate obstruction. This is a precise data
block, not an actual-source no-go or m=9 exclusion. No m=7 conclusion is
transferred; its constants require a separate adapter.
