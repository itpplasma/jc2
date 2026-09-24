# Independent Luna Low review: higher projection Chebyshev frame

## Frozen input

- Base commit: `b0664dfa4bbebcf6901dc052053bd4692778b660`.
- Proof SHA-256: `64609102d8865b746fae33116b4fdd14eb2b739f1a2f7b5692c765878d8f6c6d`.
- Sage checker SHA-256: `17ccfe6e42362a0bc5ba95169724c4481c1f04dc30aa20a36fc1343ac194d4c7`.
- Independent SymPy oracle SHA-256: `71c193686f0e124aab02c5ef5232549e0ba4be091e5c41d04daaad001d5ff296`.
- Both recorded output-log hashes match `freeze.json`.

## Verdict

**PASS WITH SCOPE.** For `r>=5`, positive cusp exponents, `s>=2A+2r+1`,
and `gcd(r,s)=1`, the exact-cusp coefficient carrier has a nonempty
connected nodal locus. Its Chebyshev anchor gives one full affine
complement frame with `r` meridians and all `r-1` cusp groups on consecutive
edges of a path. Thus every transitive finite action satisfies (5). The
same-original-action source contradiction follows conditionally under the
stated original-normalizer branch-separation and saturated-source contracts
and admission of the complete active support to this carrier. This does not
prove that a general Keller source is admitted to the carrier or prove JC2.

## Reconstructed audit

1. **Cusp jets and nonempty carrier.** At each simple critical point,
`p-p(c_i)=k_i z_i^2` with `k_i!=0`. The formal change from `u=t-c_i` to
`z_i` is invertible on each truncated jet ring. Removing the even analytic
part of `q` leaves its odd series, so the vanishing of the first `a_i` odd
coefficients and nonvanishing of the next is exactly `A_(2a_i)`. Hermite
interpolation modulo the pairwise-coprime ideals of lengths
`2a_i+2` prescribes these coefficients independently; the combined
vanishing map has rank `A` at every labelled base point. This proves the
claimed vector bundle, rather than merely its expected dimension.

   For `p=T_r`, the critical points `cos(i*pi/r)` are real and simple.
   Hermite interpolation realizes prescribed distinct real cusp values
   `beta_i` and exact odd jets. Adding `R h`, where
   `R=product_i(t-c_i)^(2a_i+2)`, preserves those jets and values. Since
   `deg h>=3`, cubic Hermite interpolation sets two arbitrary first jets;
   degree-two interpolation sets three arbitrary values. These give
   codimension two for nontransverse pairs and triple images over their
   one-dimensional parameter loci. Regular points over critical values
   avoid cusp values by proper affine hyperplanes. The degree-`s` condition
   is a nonempty open condition.

2. **Incidence boundary and transport.** The fixed-p collision argument
   applies over the one-dimensional regular equal-`p` pair/triple loci.
   Regular diagonals cannot be limiting bad pairs by local injectivity of
   `p`; critical diagonals are excluded by the fixed first nonzero odd cusp
   coefficient. At infinity, if `z/t -> xi` with `xi^r=1`, the leading
   `q(t)-q(z)` term is nonzero for `xi!=1`, since `gcd(r,s)=1`. Thus no
   collision escapes. The exact-cusp bundle is smooth irreducible and the
   nodal conditions form a nonempty Zariski open, hence a path-connected
   locus. Along it, the finite singularity types and the infinity Puiseux
   pair `(s-r,s)` with marked line contact `s` are fixed. The labelled
   simultaneous resolution therefore transports the embedded marked pair
   and its local inclusions together.

3. **Chebyshev frame for arbitrary `r`.** For `x_0` in `(-1,1)`, the `r`
   roots of `T_r(t)=x_0` are real and ordered. The critical point `c_i`
   over `(-1)^i` joins two consecutive roots; in the order of the generic
   fibre its edge is `(g_(r-i),g_(r-i+1))`. As `i=1,...,r-1`, these are
   exactly all path edges, in reverse order. Repeated critical values do
   not identify the plane cusp points: their `q(c_i)=beta_i` are distinct,
   so simultaneous local disks are disjoint. Real node crossings along
   the corridor are handled in two-puncture disks; their actual node
   commutators trivialize the corresponding Hurwitz changes. Affine
   van-Kampen for the finite projection makes this fibre generate the full
   affine complement. Thus (4) is a common marked full-complement frame,
   not only a collection of local tube groups.

4. **Action inequality.** Since the edge groups generate the full group,
   the supports of all `g_i` cover a transitive action's letters. Consecutive
   edge-group supports share the support of their common meridian, of size
   `w`. Repeated union bounds give
   `mu <= |A_1|+sum_(i>1)(|A_i|-w) = w+sum_i delta_i`, exactly (5).

5. **Embedded-`B2` quotient and source adapter.** At every noncusp
   two-smooth-branch contact, both normalization parameters are regular for
   `p`; the two branches are graphs in a pair disk. The disk can be chosen
   disjoint from all other points of that fibre, including cusps; distinct
   contacts in the same critical `x`-fibre have disjoint disks because
   triple images are excluded. The embedded two-strand braid lies in this
   disk inside `B_r`; its one external connector is transported with the
   deformation. A contact of order `n` has boundary braid `sigma^(2n)`;
   its `n` nearby nodal crossings have the same boundary braid. The
   reviewed embedded-`B2` calculation (used in the quartic arbitrary-cusp
   and all-contact source reviews) identifies the local complement change
   as quotienting by the based commutator of those same two branch
   meridians. Disjoint disks allow these quotients simultaneously, without
   changing the cusp inclusions or the rest of the marked frame. This
   argument only uses the two-strand disk and connector, so its embedding
   in `B_r` adds no spectator braid.

   In the original finite-normalizer action, the imported branch-separation
   contract gives disjoint sheet supports to the two smooth branch factors;
   their based permutations commute. Therefore the *original* action
   factors through (6), preserving its image, transitivity, `mu`, `w`, and
   the marked cusp subgroup images. The saturated Euler ledger is evaluated
   on that same original normalizer: smooth contacts contribute zero local
   defect, cusp defects are the `delta_i`, and index-one omissions remain
   counted by `u`, giving (7). Comparing (5) for the factored action with
   (7) is valid. The deformation is not asserted to be a Keller map.

## First bad bridge and limits

**First invalid bridge:** none found in the frozen scope. The bounded exact
checks are corroborative: Sage verifies one `r=5`, `A2^4`, `s=19` Hermite
anchor and endpoint edges through `r=10`; a separate SymPy construction
checks degree, divisibility, cusp jets and repeated-end separation for one
`r=5` anchor. The general endpoint-edge assertion follows from the
Chebyshev root ordering above, not from extrapolating those finite checks.

The source-qualified exclusion remains conditional on the cited
original-plane branch-separation and saturation contracts and on carrier
admission. No source-admission result for arbitrary higher projection degree,
no multiactive exclusion, and no unrestricted JC2 conclusion follows.
