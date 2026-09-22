# Independent audit of the paraboloid square-root cover

VERDICT: PASS with scope.

REVIEWED SCOPE: the frozen `cover.md` construction of the smooth irreducible
surface S, its etale map to A2, nonsquareness of x in C(S), and its connected
finite etale degree-two normalization T with the entire boundary retained.
FIRST BAD BRIDGE: none.

Frozen base: `9f978f7a148acc15d3d644db056768df38f4ac76`.
Candidate SHA-256: `74394cd94a73e75aadb4fb6bf1d73d72fd4a83f763e3d8d03cce3e7471a2c15b`.
Addition-patch SHA-256: `fb826b34e8b11e0e95a2e9b15407304f501db676bd3b05544a59390882cbcec9`.
The supplied patch digest was reproduced before review. No continuation text
was used. The explicit original map in `docs/control-normalization.md` and
unchanged affine-slice review were read; no literature theorem is needed.

EVIDENCE: the coordinate change (a,b,c) -> (a,b,c-b²) has determinant one.
Its composite Jacobian is -2, so base change along the coordinate plane gives
smooth S and etale (a,b). On x invertible, the displayed substitution in the
original b gives b_original-b = -G/x², where
G=3b²h²+bx²-4xh-2x. The original c becomes b². This proves the chart
presentation in both directions. Its quadratic is primitive over
C[x,x^-1,b] (its constant coefficient -2x is a unit). The discriminant has
x-adic order one over C(b)(x), proving irreducibility. The omitted x=0 locus
has underlying dimension one, so cannot contain a surface component.

Writing a putative square root of x as u+v sqrt(D) proves the quadratic-field
criterion directly. Both x and D/x have an odd valuation (respectively at
x=0 and at the simple root of (4-3b³)x+6b²). Hence the extension is genuinely
degree two.

On S, b²=xK and (x,K) generate the unit ideal since K=2 modulo x.
On D(x), r is invertible and q=b/r; on D(K), q is invertible and r=b/q.
The resulting monic quadratic algebras are finite free rank two and etale,
and their overlap identifications agree. They are smooth and normal.
Their generic algebra is the field C(S)(sqrt(x)), so there are no extra
components. A finite normal algebra in that field containing the naive
cover is its integral closure: an element integral over the naive cover is
also integral over this algebra and hence belongs to it.

The boundary ideal is exactly (x,y,r,q²-2), giving two reduced disjoint
z-lines. For the naive cover, the Jacobian rows of (F,r²-x) have rank one
at x=y=r=0, while local dimension is two in ambient dimension four.
Its singular locus is a divisor, so it is not normal there. This verifies
the normalization claim rather than silently substituting the naive cover.
The lifted chart equation and all three displayed collision points check
exactly. No residue-form formula is displayed in this frozen candidate.

The independent oracle uses rational polynomial arithmetic, direct
substitution into the original map, a boundary Groebner basis, and a
mutated inverse-chart constant which correctly fails. The final command
exited zero:

`/Users/ert/proj/proof-dependencies/audit-venv/bin/python research/autonomous-20260922/nonlinear-c3-paraboloid/review-astra/independent_oracle.py`

An initial checker run failed because Python structural equality compared
an expanded discriminant with a factored expression; replacing that test
with expansion of their difference resolved this checker-only issue.

REPLACEMENT ARGUMENT: none required.
CONDITIONAL SUFFIX THAT SURVIVES: an etale plane parametrization would
supply a constant nonzero pulled-back volume coefficient, but neither its
existence nor collisions in its image follow here.
UNNECESSARY DEPENDENCIES: the C3 finite normalization, generic degree three,
and affine-slice exclusion are unnecessary for this cover theorem.
NON-CLAIMS: polynomial domination or parametrization by A2, a logarithmic
obstruction, novelty, or a plane Keller counterexample.
REOPENING CONDITION: changes to the slice, cover equations, or a new plane
source application require fresh review. No author or authoritative file,
index, commit, branch, or remote host was changed.
