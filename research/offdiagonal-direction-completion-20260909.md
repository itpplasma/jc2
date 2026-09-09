Independent Sol review passed on frozen SHA-256 `d18473f30940b9d3f4423291c317daa8585b9285cee845f9e0c4ab4a6f7c7a4b`. The proof below establishes the adapter only; no vanishing is inferred.

# Finite completion of off-diagonal difference directions

9 September 2026. Author proof with independent review.
No claim of a JC2 proof.

Frozen input: jc2 `e4162aba3b2a54e775dd722d2d7252054a47085f`, clean.
Empty worktree-patch SHA-256:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Statement

Let F:U=A²_C→Y be a dominant étale map to a smooth affine surface.
Let π:X→Y be the full normalization in C(U), containing its original
open U. Put E=X\U. There is a finite set T0 in the source line at
infinity, and a normal surface Z_off finite over U, whose open part is

    V=(U×_Y U)\Δ_U,

with these properties:

1. The source difference extends to a morphism
   Δbar:Z_off→P²\{[0:0:1]}.
2. Its direction is a morphism ρ:Z_off→P¹. The whole boundary
   Z_off\V maps into T0.
3. For v outside T0, the closed fiber ρ^−1(v) lies in V, and both its
   projections to U are finite. Each nonempty surface component of
   Z_off has nonconstant ρ.

The construction uses the full normalization and does not assert that
X→P² is proper. In the Keller application Y=A² and all hypotheses are
automatic. The proof below also explains the dimension-two step.

## 1. Why the source projective morphism exists

Embed the affine Y into an affine space and express F by its polynomial
components F_i on U. Let Γ be the reduced graph closure in Y×P²_source.
It is integral and projective over Y. Its source-affine part is exactly
the original closed graph.

At source infinity its points satisfy every equation (F_i)_top=0.
At least one F_i is nonconstant. Thus the common zero set T0 of the
nonzero top forms in P¹_source is finite. The geometric fibers Γ→Y
have finite support: the affine part is finite because F is étale and
quasi-finite, and the infinity part is contained in T0. A proper
quasi-finite morphism is finite. The normalization of Γ is the SAME X:
its coordinate ring and C[Y] have the same integral closure in C(U).

Projection of this normalization to the source gives

    p_X:X→P²,
    p_X|U=[x:y:1],
    p_X^−1(A²)=U,       p_X(E)⊂T0.

The inverse-image assertion uses that normalization is an isomorphism
over the normal source-affine graph U. This is also the checked input
in `jc2/research/source-cross-direction-20260909.md`, §1. It supplies
a morphism, not a proper source completion or a contraction theorem.

## 2. The diagonal is open and closed in the finite base change

Set Z=U×_Y X, and write q1:Z→U and q2:Z→X. The map q1 is finite,
being the base change of π. The map q2 is étale, being the base change
of F; hence Z is normal, since X is normal.

There is a section s:U→Z, x↦(x,j(x)). It is closed because q1 is
separated. It is open as well: over the open q2^−1(U), the map q1 is
the étale map U×_Y U→U, and the section of an étale map is an open
immersion. Its image is therefore open in q2^−1(U), hence in Z.

Consequently

    Z=s(U) ⊔ Z_off

is a decomposition into open and closed subschemes. Z_off is normal
and finite over U, with generic degree deg(F)−1. Its original open
part is precisely V. Its full boundary B is q2^−1(E)∩Z_off; no
component of B is removed from this construction. Normal indices and
residue extensions are those of this same finite étale base change;
the argument makes no replacement of them by geometric point counts.
Every nonempty component of Z has dimension two because q2 is étale
over the integral surface X. Since E has dimension at most one, B
does also. Thus V is dense in every component of Z_off.

## 3. Difference and direction extend

Translation gives the morphism

    U×P²→P²,
    ((x,y),[A:B:C])↦[A−xC:B−yC:C].

Apply this to (q1,p_X q2) on Z_off. On V the result is
[u−x:v−y:1]. It cannot equal [0:0:1], since V omits the diagonal.
On B it lies on the source line at infinity, where translation acts
trivially. It again cannot equal [0:0:1]. This proves the stated global
map Δbar without treating the affine difference functions as regular
on B.

Projection from the excluded point gives

    ρ=[A−xC:B−yC]:Z_off→P¹.

Its boundary values belong to T0. If a direction v is outside T0,
C_v=ρ^−1(v) is a closed subscheme of the finite U-scheme Z_off and
has no boundary points. Thus C_v⊂V, and q1|C_v is finite. Interchange
of the two source points is an involution on V preserving the
projective direction (the difference changes sign). Its restriction
to C_v is an automorphism. Therefore q2|C_v is finite as well.

## 4. The direction is not constant on a surface component

For any affine line L⊂U, the restriction F|L is a polynomial
parametrization with derivative never zero. It is finite onto its
affine image: one nonconstant coordinate polynomial already makes
C[L] integral over the image ring. Normalize that image. Its smooth
projective completion is dominated by P¹, hence has genus zero; the
finite map from A¹ has only one point lying above infinity, so the
normalization of the affine image is A¹. Write the factorization as

    A¹_z --h--> A¹_w --> F(L),

where h is a polynomial. Its derivative divides every component of
(F|L)′. Those components never vanish simultaneously, so h′ has no
zero and h has degree one. Thus F|L is birational onto its image.
Its off-diagonal fiber product is finite, supported over the finitely
many points where that image is not normal.

If a surface component of V had constant direction v, both of its
source points would lie on the same line of the parallel v-pencil.
The transverse line parameter would then have finite fibers on that
surface, by the preceding paragraph, which is impossible for a
two-dimensional variety mapping to A¹. Every component of Z_off meets
V densely, so the same conclusion holds for Z_off. This does not
assert that the curves C_v are finite over that transverse parameter.

## 5. Dimension gate and the specified controls

The finite-set argument in §1 is a surface argument. For the actual
three-variable control, its three top forms are proportional to

    X³Y³Z,   X³Y²Z,   X³Z.

Their common zero set in the source P² is {X=0}∪{Z=0}, two projective
lines. Thus containment in their common zero set does NOT imply that
the projective graph fibers are finite. No three-dimensional source
projective morphism is inferred from the surface proof. The conormal
frame alone is dimension-independent and would not supply this gate.

The finite surfaces X_(m,d) retain their actual finite target maps and
the original A² ruling, but their target map has an interior critical
curve. In particular the diagonal section need not be open in the
corresponding whole base change. They do not satisfy the étale
hypothesis used in §2.

The smooth noncoordinate τ control also has a genuine full finite
normalization, namely y²=1+4rs, with original source x,z mapping by
r=x, s=z+xz², y=1+2xz. Its target map is ramified at y=0 inside the
original source, so it likewise fails §2. Its τ-generic fiber is
additionally A¹ minus two points, not a ruling by affine lines. A
finite target map on the normalization is not being confused here
with finiteness or étaleness of the original source map.

The direct incidence-conormal axis obstruction is separately frozen in
`stafford-conormal-axis-control-max.md`. Its automorphism has empty
Z_off and does not refute the present repair.

## 6. First groupoid obstruction; no terminal theorem

The original relation U×_Y U is an actual finite-orbit equivalence
relation. Composition is defined when the middle source point lies
in U. The finite completion above permits its second point to lie in
E. Therefore composition of the original off-diagonal relation does
not automatically extend to Z_off: a boundary second point is not
an allowed first point of its second factor.

Passing instead to X×_Y X does retain all triples and composition,
but loses the disjoint diagonal decomposition at ramification.
Already the normal form r=u^e gives the relation u^e=v^e; its
off-diagonal branches u=ζv, ζ≠1, meet the diagonal at u=v=0. This
is precisely permitted at the actual missing boundary, not an affine
Keller critical point. Removing the diagonal and taking the full
finite groupoid completion cannot be interchanged without a new
argument.

The finite projections of C_v establish no properness to its
transverse A¹ parameter and no componentwise target saturation.
No closed fiber-conical off-diagonal support with Stafford's required
fiber-only transverse polynomial has been constructed. The remaining
obligation is a constraint using the finite-orbit composition together
with the original affine-line geometry that survives this boundary
intersection. It is not supplied by the current adapters.

This is an author-level structural theorem and an exact first gap,
not a theorem that the off-diagonal relation is empty. JC2 remains OPEN.
The only project inputs are the exact source-graph normalization and
the stated control formulas; all new geometric steps are proved above.
