# Three-polar global-model checkpoint

22 September 2026. Astra Low author investigation; not independently reviewed.
Base observed before writing: `3a2a7c85f70562854d192c2f21321d0ce0d8c052`.
No authoritative status changed.

## First failed bridge

The reviewed source interface gives reduced connected arithmetic-genus-zero
fibres with at most three components and a smooth marked point on each
component. This does **not** imply Gorenstein fibres. A three-component fibre
can be three projective lines meeting at one ordinary nonplanar triple point.
Its local ring is

    C[[a,b,c]]/(ab,ac,bc).

Its normalization quotient has length two, exactly the allowed genus budget.
For a direct non-Gorenstein certificate, quotient by the nonzerodivisor
`a+b+c`: the resulting Artin ring has square-zero maximal ideal of dimension
two, hence socle dimension two. Thus the elliptic dualizing-line argument
cannot simply be applied, and a degree-three embedding is not a conic
hypersurface with a residue volume generator.

## A global finite-map control realizing the obstruction

Let μ3 act diagonally on A² with coordinates s,t, and put

    Y=Spec C[s³,s²t,st²,t³],
    u=st(s-t),             v=s³+t³.

This is a normal integral surface. The homogeneous cubics u,v have no common
projective zero: the roots of u are s=0, t=0, s=t, and v is nonzero on each.
Consequently C[s,t] is finite over C[u,v], and so is its invariant subring.
Away from the origin the quotient is étale; the origin is its only singular
point. On the chart with r=s/t,

    t³=u/[r(r-1)],       v=u(r³+1)/[r(r-1)].

The invariant function field is C(u,r), and v has degree three as a rational
function of r over C(u). Thus Y is exactly the finite normalization of
A²_(u,v) in this degree-three field. The complete generic u-fibre is P¹,
and the three mate poles are r=0,1,infinity, each simple.

The special fibre u=0 is reduced and consists of the three lines in the
Veronese cone corresponding to s=0,t=0,s=t. They meet at the vertex. Their
three directions are linearly independent in the hyperplane u=0, so its
completed local ring is precisely the triple-point ring above. Each maps
nonconstantly onto the v-line.

Set

    J = det d(u,v)/d(s,t)
      = 3[-s^4+2s³t+2st³-t^4].

On the quotient, take the open X' where J³ is nonzero. This invariant
condition removes the origin and precisely the ramification locus of the
finite map. Thus X' maps étale to A²_(u,v), and every component of every
u-fibre meets X': J is nonzero generically on the three u=0 rays; on a
nonzero fibre its zeros are a finite set. The removed curves map to finitely
many lines v=λu, with no vertical line, because J does not vanish on any
of the three roots of u. In particular their v-values are uniformly bounded
on a bounded u-disk.

Normalize A¹_u×P¹_v in C(u,r). The same finite-cover filling argument as in
the reviewed polar-section proof therefore gives three disjoint exhaustive
smooth polar sections. Every special component meets a section, because
its image under the finite map is the whole projective v-line. The family
is flat, with generic genus zero; its special compact fibre at u=0 is the
three lines above completed by their distinct infinity points. This is an
actual global normal finite-map model realizing the non-Gorenstein fibre,
not just an abstract curve or an unverified smoothing.

The control is not an original plane source. Its étale open X' has the
nonconstant unit J³. It refutes only an inference from the displayed family
geometry to a Gorenstein/canonical-line presentation.

## Why this control is not itself the surviving source

Even this quotient model cannot contain a whole original Keller plane as
the retained étale open. Pulling the finite étale μ3 cover
A²\{0} -> Y_smooth back to that plane splits, since complex A² has no
nontrivial finite étale covers. A component gives regular functions s,t on
the plane lifting its open inclusion. Their map is dominant. The chain rule
for the displayed u,v would give

    nonzero constant = J(s,t) det d(s,t)/d(x,y).

Both factors are polynomials, so J(s,t) is a nonzero constant. Dominance
makes substitution injective, contrary to J being nonconstant. This
argument excludes this particular control; it does not classify arbitrary
three-polar models or supply their finite smooth covers.

## Surviving route and missing producer

The degree-three marked line bundle still supplies a relative embedding
in P³ and determinantal rather than hypersurface equations. The next
meaningful checkpoint is a GLOBAL presentation strong enough to construct
a canonical tensor or finite smooth cover on the unchanged actual Y,
with explicit control at non-Gorenstein triple fibres. Merely deleting or
contracting a retained component is not lawful. Neither a global cyclic
quotient presentation nor torsion of the canonical class has been proved
for all such families here.

This is a precise Low roadblock, not a refutation of the rational-three-polar
source case. A Max continuation can try to classify the marked determinantal
family or use its actual-plane pullback; the separate rational-polynomial
boundary-classification assignment is not duplicated.

Evidence is the elementary displayed invariant-ring and Jacobian calculation;
no computation run, independent review, historical novelty, unrestricted JC2
claim, or formal verification is asserted.

## Decisive smooth control: the canonical class need not be torsion

Concrete checkpoint proposed by the controller and verified here. Start with
`S=P¹_t × A¹_u` and the rational function

    v = u t + (u-1)/t + (u-2)/(t-1).

Blow up the three distinct points `(u,t)=(0,infinity),(1,0),(2,1)`.
Write `Z` for this smooth surface, `E_inf,E_0,E_1` for its exceptional
curves, and `D_inf,D_0,D_1` for the strict transforms of the three constant
sections. Let `D` be their union and `Y=Z-D`.

**Resolution and exhaustive sections.** At any of the three points choose
`s=t`, `t-1`, or `1/t` as appropriate and `τ=u-c`. Locally

    v = τ/s + h(τ,s),

where h is regular. Thus the indeterminacy ideal for `[v:1]` is `(τ,s)`.
On the blowup chart `τ=s q`, one has `v=q+h(sq,s)`. On the other chart
`s=τ z`, one has `v=1/z+h(τ,τz)`; the reciprocal is regular near `z=0`
and has a simple zero there. These charts prove that one blowup resolves
the map, with no residual base point. They also prove that the entire
inverse image of v=infinity consists of the three disjoint strict sections
D_i, each with multiplicity one. Near them u is a smooth base parameter,
and 1/v is a transverse parameter. In particular the map is étale there.

**Finiteness and fibres.** The resolved morphism

    rho:Z -> A¹_u × P¹_v

is proper because Z is projective over A¹_u. For u outside {0,1,2}, its
fibre map has the three distinct simple poles t=0,1,infinity, so has degree
three. At each exceptional value c, the fibre is the reduced union of the
strict original P¹ and its exceptional P¹, meeting in an ordinary node.
The former has precisely the other two simple poles and maps with degree
two. The latter maps with degree one, as `v=q+constant` on its affine
chart. Thus every fibre component maps nonconstantly. Every fibre of rho
is consequently finite; a positive-dimensional fibre would contain a curve
inside one of the listed u-fibres. Proper and quasi-finite imply finite.
Its generic degree is three. The finite chart Y is rho^{-1}(A²_(u,v)),
hence is affine. Since Y is normal and finite with this function field,
it is the full normalization of that affine target in its field.

Every special fibre has arithmetic genus zero and at most two components.
Each component meets at least one of the exhaustive smooth polar sections:
the exceptional component meets its corresponding D_i, and the strict
component meets the other two. There is no contraction or deletion of a
fibre component in this construction.

**Picard and canonical classes.** Let H be the pullback of the class of
any constant section of S. Then

    Pic(Z) = Z H ⊕ Z E_inf ⊕ Z E_0 ⊕ Z E_1,
    [D_i] = H-E_i,
    K_Z = -2H + E_inf+E_0+E_1.

Here Pic(S)=Z H follows from the projective-line bundle over A¹, and a
blowup at a smooth point adds its exceptional generator. Since Z and Y
are regular, the divisor localization sequence gives

    Pic(Y)=Pic(Z)/<[D_inf],[D_0],[D_1]> = Z H.

The three displayed relations identify each E_i with H and impose no
relation on H. Therefore

    [K_Y] = H != 0,

and this class has infinite order. In particular it is not a rational
combination of whole u-fibres, whose divisor classes are zero because
u-c is a global function.

**Retained étale open and exact scope.** Let X' be the étale locus of rho
inside Y. It is dense in every u-fibre component: on its smooth part,
u is a local base coordinate and the characteristic-zero degree-one,
two, or three map to the v-line has nonzero derivative generically.
The branch locus in Z is closed and disjoint from D, by the local section
calculation. It is therefore proper over A¹; its intersection with each
fibre is finite. Hence it is finite over A¹, as is its image. Thus this
control also has complete removed-image support finite over u and no
vertical missing component. It supplies the same geometric section and
retention interface with X' in place of the original plane, but does not
assert that X' is A² or that rho is a polynomial Keller source.

This refutes the blanket implication

    smooth three-polar finite family with the stated retained-open geometry
        => canonical class torsion.

It does not refute the consumer in `docs/finite-boundary-carrier.md`, nor
any conclusion using the additional original-plane embedding. That exact
extra hypothesis remains necessary for a torsion producer. No further
model search or classification is proposed here.
