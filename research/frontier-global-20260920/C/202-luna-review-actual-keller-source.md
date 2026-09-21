# Independent audit: actual Keller source boundary interface

VERDICT: PASS (scoped actual-source applicability; no converse or filling
model)

## Frozen inputs and exact hypotheses

Candidate:
`/home/ert/proj/jc2-scratch.WuqWEE/codex-keller-source-boundary-interface.md`,
SHA-256
`1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`.

Reviewed consumers:

* C31 `31-local-retention-and-source-euler.md`, SHA-256
  `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`;
* C126 `126-luna-review-t123-branch-separation.md`, SHA-256
  `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`.

C31 requires an actual smooth connected affine source `X`, dominant etale
map, connected finite complement cover of degree `mu`, finite normalization
`Y`, and `X=Y\M` with all omitted components divisorial. C126 additionally
requires the actual retained labels, a full reduced SNC boundary in a smooth
completion, connected plumbing boundary with rational `H_1=0`, and no
isolated omissions. The candidate addresses exactly these inputs.

## Finite normalization and the affine open

For a polynomial Keller map `F:A^2 -> A^2`, the constant nonzero Jacobian
makes `F` etale and hence quasi-finite. Algebraic independence of the two
coordinates makes it dominant, and the induced function-field extension is
finite of degree `mu`. The integral closure of the target polynomial ring in
`C(x,y)` is finite, giving a normal affine finite cover `Y -> A^2`.

Zariski's Main Theorem factors the actual normal quasi-finite source as the
open immersion `X=A^2 -> Y` followed by this finite map. The no-isolated-point
argument is valid in dimension two: if `y` were an isolated point of `Y\X`,
choose a normal affine neighborhood `V` containing no other complement. Then
`V\{y}=X intersect V` is affine (the ambient finite normalization is
separated), while normality gives

    Gamma(V\{y},O)=Gamma(V,O)

because `y` has codimension two. The open immersion would therefore induce
an isomorphism of affine coordinate rings and could not omit `y`.
Consequently `Y\X` is the union of its missing prime divisors, with no
isolated omitted points.

One compressed point is harmless but should be explicit in the consumer:
over `V=A^2\D`, the definition of the complete nonproper set makes `F`
proper; etale plus quasi-finite makes it finite. Localizing the normalization
then gives `Y|_V=X|_V`. Thus every missing divisor maps, under the finite map,
onto a component of `D`, rather than merely onto an unspecified affine curve.
The intended statement should also say that `D` is the reduced plane curve
(or invoke the standard purity/nonproper-locus fact); this is satisfied by
the Chebyshev pair and is not a source-converse assumption.

## Completion from the same source

Extend `F` to a rational map from the source `P^2` to target `P^2`. Its base
locus is contained in the source line at infinity because `F` is regular on
the whole affine `X`. Resolve it by point blowups over that line, with any
further SNC blowups also outside `X`. The resulting smooth projective `S`
contains the original affine plane unchanged, and the full reduced total
transform

    E=S\X

is a connected SNC divisor. Every omitted finite-normalization branch and
every exceptional curve over a finite missing point lies in this same `E`.

For the Stein factorization `S -> T -> P^2_target`, the middle surface is
normal finite with function field `C(x,y)` and is the normalization of the
target projective plane in that field. Its inverse image over the target
affine plane is the finite normalization `Y`. The proper birational map
`S -> T` is an isomorphism over the open source `X`: it is already locally
the Zariski-Main open immersion there, and a proper birational map to a
normal target has connected fibres, so an extra exceptional component cannot
coexist with that isolated local-isomorphism point. Hence no resolution step
changes the actual affine source.

## Boundary plumbing and `H_1`

A small tubular neighborhood of the source line at infinity in `P^2` is the
disk bundle of normal Euler number `+1`; its oriented boundary is
`L(1,1)=S^3`. Blowing up a smooth boundary point and retaining the strict
transform plus the full exceptional curve changes the plumbing by the usual
`(-1)` leaf move; blowing up a crossing decreases both weights and inserts a
`(-1)` vertex. These local blowup moves preserve the outer three-manifold.
Induction over the actual resolution and SNC blowups therefore gives

    partial N(E) ~= S^3,
    H_1(partial N(E);Q)=0,

with connected boundary. This is a genuine source-plane construction, not a
chosen filling or a zero-framed disc-cap assertion.

## Actual finite complement cover

Over `A^2\D`, the restriction is proper and etale; proper quasi-finite maps
are finite. Its source is a nonempty Zariski open of the irreducible plane,
hence connected, and its degree is the generic field degree `mu`. Therefore
it is precisely the connected finite etale cover and actual sheet set used
by C31/C126. Retained labels are limits of these actual source sheets in
`X`; no abstract fixed sheets or reconstructed filling are introduced.

## Audit conclusion

FIRST BAD BRIDGE: none in the reviewed actual-source interface. The standard
normalization, Zariski-Main, surface-resolution, Stein-factor, and plumbing
claims have the required hypotheses and give the exact C31/C126 boundary
premises. The only requested exposition repairs are to state explicitly
`Y|_{A^2\D}=X|_{A^2\D}` and that `D` is a reduced plane curve; neither changes
the mathematics in the intended complete Chebyshev application.

CONDITIONAL SUFFIX: this PASS supplies prerequisites only. It does not prove
the Chebyshev marking, source Euler contradiction, transitivity, support
obstruction, a reconstructed source, or any Keller exclusion.

NON-CLAIMS: no converse from boundary data to a polynomial map; no arbitrary
filling model; no claim that the normalization or missing divisors are smooth
or mutually disjoint beyond what a later C126 argument proves.

REOPENING CONDITION: reopen if a consumer drops etaleness, the complete
nonproper-set hypothesis, full reduced SNC total boundary, connected actual
complement cover, or the no-isolated-omission conclusion. No repository/Git
state was edited or promoted.
