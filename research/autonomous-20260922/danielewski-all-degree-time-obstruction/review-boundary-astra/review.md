# Independent Astra audit: boundary-line obstruction

22 September 2026. Frozen input: commit
`028f36e592eafa998160ecd98f3747bb053f52ce`, specifically
`boundary-line-obstruction.md` and `check_boundary.py` in the parent directory.
The worktree diff against that commit for these files was empty. This is an
independent Low-first review; no author files or authoritative state were edited.

VERDICT: PASS

REVIEWED SCOPE: For every complex `a != 0` and every regular pair in
`B_a` with bracket a nonzero constant, both retained-line restrictions are
noninjective; each component has restriction degree at least two on each
line. Consequently either component lying in `C[x,v]`, or having normal-form
`w`-degree at most one, is impossible. These conclusions persist under
polynomial target automorphisms. The simultaneous boundary hostile control
and the distinction from rational-mate exclusion also pass.

FIRST BAD BRIDGE: none in this scope.

## Reconstruction and source applicability

I read the reviewed two-chart packet and its scoped review. Both charts are
polynomial and birational, with inverse parameter respectively `v/x^2` and
`(v-a)/x^2` off `x=0`. At the retained line these expressions extend via
`u=w/(v-a)` and `q=w/v`, respectively. Thus these are actual plane charts,
with boundary parameter `w=-au` or `w=aq`, rather than replacements by
abstract curves. Their coordinate Jacobians give exactly the stated bracket.

Each chart ring strictly contains the image of `B_a`. For example at the
generic point of `L_a`, `v` and `v-a` behave as a unit and a function of
order two in the uniformizer `x`; hence `v/x^2` has order minus two there.
The analogous statement holds for `(v-a)/x^2` at `L_0`. The surface is smooth:
at `x=0`, its derivative in `v` is nonzero because `a != 0`, and off that
fibre its derivative in `w` is nonzero. The valuation argument is legitimate.
Birational injectivity of pullback means a regular surface element cannot
have that same rational function as its chart pullback.

I independently retrieved [Gwozdziewicz, arXiv:alg-geom/9305008v1](https://arxiv.org/pdf/alg-geom/9305008v1)
and read the extracted text of Theorem 1.1 and its two-page proof. Its
hypotheses are precisely a polynomial plane map over an algebraically closed
field of characteristic zero, constant nonzero Jacobian, and injectivity on
an affine source line. All hold here if a retained-line restriction is
injective. A screenshot attempt timed out; no visual reading is claimed.
The proof uses the embedded-line theorem and Newton polygons, so the
dimension-two input is explicit. Its source rectification formula has an
inverse missing in the extracted display; the following Jacobian and final
composition specify the inverse correctly. This does not affect the exact
statement or the adapter. I did not independently reprove its cited
Abhyankar--Moh and Newton-polygon theorems.

The imported theorem would make the chart composite an automorphism, hence
its two components generate the entire chart polynomial ring. Since both
belong to the proper image of `B_a`, that is impossible. This proves the
noninjectivity claim without any assumption on the degrees of either output.

A degree-one component on a retained line makes the line map injective.
For a constant component, restriction of the Keller determinant is a product
of its transverse derivative and the other component's tangent derivative
(up to sign). A product in `C[u]` equal to a nonzero constant has both factors
constant and nonzero. The other boundary component is therefore affine
linear, giving the same contradiction. This includes zero restriction
polynomials and avoids any convention concerning their degree.

The normal form is unique by division by the monic relation
`v^2-av-x^2w`. Substitution `x=0,v=0` or `a` never increases `w`-degree.
Thus the two announced algebraic classes are excluded exactly as claimed.
Target automorphisms have constant nonzero determinant; their outputs are
still regular elements, and the proof applies with any nonzero bracket
constant. No descent into one of these classes is established.

## Computation and controls

The author checker passed on replay. The independent `oracle.py` uses only
ordinary plane Jacobians after the actual chart substitutions, with symbolic
parameter `a`; it does not reuse the intrinsic bracket formula. Starting
with an unknown coefficient in `G`, it solves the full boundary determinant
equation and obtains `-3/2`. It checks collisions, immersion over `Q(a)`,
failure at an actual global point, an actual target shear, and a deliberately
wrong coefficient. It returned:

```text
PASS: chart-only boundary equation, forced coefficient, collision, immersion, global failure, shear and mutation
```

Oracle SHA-256:
`d65f440d16a84f7a311889e3ab8707e870a5fd9fcd0ea277e9a7b128fbf544aa`.
The first oracle run failed because the default multivariate gcd retained
a parameter factor; using the specified coefficient field `Q(a)` corrected
that test. No theorem changed. These computations verify the control, not
the universal line theorem.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: Section 3's additional leading-coefficient
restriction is a valid logical conjunction with Theorem A of `proof.md`,
conditional here on that separate theorem's review. This audit independently
establishes the restriction-degree and normal-form-degree assertions only;
it does not promote the rational-time theorem by reference.

UNNECESSARY DEPENDENCIES: The cubic decoder, Orevkov degree bound,
completion hypothesis (BD), and the rational-time theorem are not needed
for this boundary exclusion. Only the explicit charts and the classical
plane-line theorem are load-bearing imports.

NON-CLAIMS: No exclusion of arbitrary regular bracket pairs, no universal
target normalization, no JC2 solution, and no novelty certification. The
rational pair `x,v/x^2` remains valid: its second component is regular in
one plane chart and has a pole on the other retained line. The boundary
argument cannot exclude rational mates or justify regularity of traces.
No higher-dimensional line-injectivity implication is asserted.

REOPENING CONDITION: A changed chart, source theorem hypothesis, or decisive
map needs renewed review. The remaining mathematical task is a new producer
of a forbidden target coordinate or an exclusion of the surviving mixed
regular pairs; this review supplies neither.
