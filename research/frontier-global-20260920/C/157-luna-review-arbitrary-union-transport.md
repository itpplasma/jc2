# Independent proof audit: arbitrary ordinary graph-dual union transport v2

VERDICT: PASS (scoped to the stated finite family of fixed monic ordinary
graph-dual shapes, the finite good locus `T_fin`, and the marked-core
transport interface; this is not a verdict on the downstream source-Euler
theorem).

## REVIEWED SCOPE

I audited the repaired adapter
`/tmp/codex-arbitrary-ordinary-dual-union-transport.md`, SHA-256
`78b4c9ebd54b6e1abfdbdee5af7193bd048d378ff3b6cda135b7b7abb84133c1`.
The scope is a fixed finite ordered family `f_i`, `deg(f_i)=n_i>=4`, with
simple `f_i''`, allowing unequal degrees and unequal shapes; it includes the
infinity contact ledger, simultaneous relative resolution, the finite
ordinary locus, marked pair transport, and the actual jointly generating
separated cores. I did not audit the source-Euler ledger beyond its stated
interface, nor any product or source-action assertion.

The frozen C/149--155 packets were checked at these exact SHA-256s:

* C149 `d73aec3eb5138982cdca2934442c853ad80f43d585187e1c8068d7424d142f11`;
* C150 `0f42687df1efa07c1705980e68e056628e3ff957bb527b5e136ffd97e3ea8779`;
* C151 `22b7adfd99685402823fe4594838f085d8434f45c157216aca8955c80ba569de`;
* C152 `3aff1a9b7bf1f88c228ef7148943c3a692038e8f95e23d9e76a9d6b5e32e349b`;
* C153 `e559af44b2e0591615b32fa5cc36a485f4f431e049933f27782a946e6905b48d`;
* C154 `55099116c3ac855a243aaec85861845a1ffe6d18f17a13f995c2c7aecb9c384a`;
* C155 `5df07b78bbd4ccac640ae9fc0e0ce2fde39a45d2838710053a093973808f949a`.

## FIRST BAD BRIDGE

None in the reviewed scope. The two gaps identified in the preceding review
are now supplied explicitly: the mixed-degree jet/separation calculation
and proper residual-intersection/no-escape argument, and the affine
normalization needed for non-depressed `f_i`.

## EVIDENCE

1. At `[0:1:0]`, `V=g_i(U)` has order `n_i`, with nonzero leading term, and
vertical shift changes the graph first at order `2 n_i`:
`g_{i,b}-g_{i,0}=(n_i-1)b a_i^2 U^(2 n_i)+...`. Thus unequal-degree
branches have contact `min(n_i,n_j)`. For equal degree `n`, C/86--89 is used
only for its exact finite-length identity
`n(n-2)+k_ij`, where `k_ij=deg(f_j-f_i)` after the shifts; hence the
infinity contact is `2n-k_ij`. Constant-difference classes separate at
order `2n` precisely off the coincidence hyperplane. Contact with the line
at infinity is `n_i`. These orders are constant on the stated `T_0`, and
the equality-of-dual-images argument correctly reduces coincidence to
equality of the effective polynomials.

2. The common-jet partitions are therefore fixed on `T_0`, including the
line branch. The successive blowup centers can be chosen as holomorphic
labelled sections; a coefficient collision would increase a pair contact
order, which is excluded on `T_0`. This gives a genuine relative SNC
boundary, not merely constant abstract intersection numbers. After these
blowups the strict-transform pair intersections miss the whole infinity
divisor. Their closed projective intersection is therefore the affine
intersection scheme, proper and quasi-finite over `T_0`, hence finite. The
displayed lengths
`n_i n_j-min(n_i,n_j)` in unequal degree and `n(n-2)+k_ij` in equal degree
follow from Bezout and the exact infinity contribution. This closes the
prior no-escape and finite-length gap; no flatness assumption is needed.

3. Tangency at a finite smooth mutual point has directions `(-1,t)` and
`(-1,u)`, so it forces `t=u` and `f_i'(t)=f_j'(t)`. Nonconstant derivative
difference gives finitely many forbidden shift differences; constant
difference gives no tangency at distinct effective shifts. A fixed
intrinsic singular point lies on another translate for finitely many shifts.
The finite residual pair schemes make triple-incidence images closed.
Inductively choosing each new shift outside these finite/algebraic bad sets
gives arbitrarily separated points of `T_fin`. A nonempty complex Zariski
open in the ordered affine parameter space is path connected. Thus the
claimed finite good locus has the required nonempty connected scope.

4. The relative finite charts, mixed-shape infinity SNC family, and
horizontal fields tangent to the labelled exceptional strata give transport
of the embedded pair along paths in `T_fin`; preserving the full exceptional
fibre makes descent through the infinity blowdown legitimate. The affine
blowups are isomorphisms, so positive meridians, normal/peripheral data,
branch paths, and finite presentation witnesses are transported as actual
marked data. This is a pair-isotopy argument, not a singularity-count or
guessed filling argument.

5. At a sufficiently separated tuple, apply the exact componentwise
construction reviewed in C151 to each fixed `f_i`: choose finite compact
witnesses, literal `B_(n_i)` core generators, own-centralizer loops, and
intrinsic/node labels. Properness of each fixed x-projection gives one
separation bound for the finite family, and a common generic fibre has
punctures in disjoint shifted discs. Choosing common lollipop stems puts
each fibre meridian in its corresponding actual component core. The
product of the individual monic fibre equations is still monic, regardless
of the degrees, so the common fibre group surjects onto the union complement
group. Therefore the actual component cores jointly generate. This uses no
commutation, direct product, abstract quotient, or source transport.

6. The normalization clause is correct: if
`f_i(z+c)=g_i(z)+A z+B`, then the target coordinates obey
`x=x_g-A` and `y=y_g-c*x_g+c*A-B`. This is an invertible affine map and
translates the root marking by `c`; no depressed-form hypothesis is silently
retained.

## USE OF C/149--155

C149/C150 are used only for the separately reviewed abstract source-Euler
interface. C151 is used only for its actual single-component witnesses,
common-base lollipops, and monic finite-union generation mechanism; the
unequal-shape extension is checked componentwise above, not imported as a
same-shape theorem. C152/C153 supply the reviewed relative-transport
mechanism only at their fixed-shape scope; the mixed-degree contact tree is
proved here. C154/C155 are same-shape composition checks and do not certify
the arbitrary-shape extension. No C/149--155 packet supplies a product
claim or source-action factorization.

## REPAIR / CONDITIONAL SUFFIX

No repair is required. Conditional on the separately reviewed source-Euler
consumer and its actual-source hypotheses, this adapter supplies its target
marked-core input for every tuple in `T_fin` for the fixed finite family.

## UNNECESSARY DEPENDENCIES AND NON-CLAIMS

No product decomposition, Oka--Sakamoto assertion, source transport,
singularity-count-only transport, or guessed disc filling is used. The
result does not cover nonordinary components, finite tangencies/triples or
intrinsic collisions, arbitrary reducible divisors, or a shape family whose
polynomials vary rather than being fixed. Reopen if the relative contact
tree ceases to be constant, a residual pair meets the resolved infinity
divisor, or a transported component core is only a quotient rather than an
actual marked subgroup.
