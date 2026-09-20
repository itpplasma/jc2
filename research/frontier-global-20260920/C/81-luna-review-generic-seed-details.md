# Independent Luna proof audit: concrete generic-seed details

VERDICT: PASS (for the stated Zariski-generic `U`, with the already-reviewed
C/68 topological normal-generation lemma imported)

REVIEWED SCOPE:

- Frozen packet: `/tmp/sol-generic-seed-details.md`.
- Packet SHA-256: `2e1083a08863374715fd8985ff3926dd79d14cf0a50c80ebfc7d0c538b9ee6fd`.
- Scope audited: `n>=4`, `m=n-2`, generic higher-coefficient vectors; the
  caustic/Maxwell divisors in `(c,a)`, their projection to `c`, the
  compactified punctured `a`-line, and the affine discriminant fibration.
- I did not use an all-degree saturation/peripheral assertion, an all-simple
  family assertion, or a claimed JC2 consequence.

FIRST BAD BRIDGE: none in this packet's generic-`U` scope.  The extension from
`U` to every simple-flex/simple-bitangent coefficient vector remains outside
scope, exactly as recorded in C/68.

EVIDENCE:

1. Caustic.  The map `(c,a)` to the coefficients of
`n^{-1}(f'_c+a)` is an affine coordinate isomorphism onto all monic
degree-`n-1` polynomials.  Thus `Cau` is the ordinary monic discriminant;
the repeated-root parametrization `(t,h) -> (z-t)^2 h` proves irreducibility
without a hidden restriction from the missing `z` and constant terms of
`f_c`.  For fixed `c`, the repeated-root equations are
`f''_c(t)=0`, `a=-f'_c(t)`.  The full-degree/simple-root and distinct-value
conditions on `f''_c` are nonempty open conditions in its freely varying
coefficients.  They give `m` finite simple intersections with a generic
`a`-line, so `Cau -> A^m_c` is dominant and generically finite.

2. Maxwell incidence.  Eliminating `a` gives (4)--(6) in the packet.  The
displayed `(c_2,c_3)` determinant is indeed `-(t-u)^4`, so on `t!=u` the
ordered incidence is irreducible of dimension `m`.  The triangular map
`(t,c)<->(t,q)` is a genuine affine isomorphism: from
`H=(z-t)^2q` one subtracts the unique linear and constant terms of `H` to
recover an `f_c` with no `z` or constant term, and this operation leaves the
tangent remainder unchanged.

Under that isomorphism `B={disc_z(q)=0}` is the product of the `t`-line and
the irreducible discriminant of monic degree-`m` polynomials.  The direct
C/70 degree calculation is consistent: `deg_t J=m(m-1)`.  Its nonzero
leading coefficient can also be checked without saturation.  The leading
scaled polynomial is
`Q_n(y)=(y^n-ny+n-1)/(y-1)^2`; if it had a repeated root `r`, then
`r!=1`, `P_n(r)=P'_n(r)=0` for `P_n=y^n-ny+n-1`, hence
`r^(n-1)=1` and `(n-1)(1-r)=0`, a contradiction.  Therefore
`disc(Q_n)!=0`, and `B -> A^m_c` is finite dominant.  Direct symbolic checks
for `n=4,5,6,7` give degrees `2,6,12,20`, respectively.

3. Generic simple bitangent and noncircular distinctness.  At the generic
point of the irreducible discriminant `B`, `q` has exactly one ordinary
double root `u`; the proper open condition `q(t)!=0` gives `u!=t`.  Writing
`H=f_c-f_c(t)-f'_c(t)(z-t)=(z-t)^2q`, the roots `t,u` are then exactly two
ordinary double roots of `H`.  Consequently `H' = f'_c-f'_c(t)` has simple
critical roots at `t,u`; an additional repeated root of `H'`, or a further
equal critical value, is an extra proper resultant condition.  Thus a
generic Maxwell point has only simple critical points and exactly the two
ordered parameters `(t,u),(u,t)`.  This proves generic finiteness of
`B -> S` (indeed generic degree two) without assuming Maxwell irreducibility
or the desired conclusion.  Conversely, a distinct equal critical pair is
exactly a repeated root of `q`, so no incidence branch is omitted.

The generic caustic point has one ordinary repeated root of `f'_c+a`; the
condition that another critical point has the same value is an additional
proper incidence equation.  It is not forced by the restricted coordinates:
for example the primitive of `4z^2(z-1)` has one double critical point and a
different value at its other critical point.  Conversely, a generic monic
`H=(z-t)^2(z-u)^2r(z)` has two ordinary double roots and squarefree `H'`,
so Maxwell is not contained in the caustic.  Hence the two irreducible
divisors are genuinely distinct; this is not a circular appeal to their
names or to “simple” labels.

4. Proper projection image and generic lines.  Both `Cau -> A^m_c` and
`Max -> A^m_c` are dominant generically finite maps.  The singular loci,
their mutual intersection, critical loci of these maps, and generic-degree
loss loci are proper subsets of the corresponding irreducible divisors.
Their images therefore have dimension at most `m-1`; their closures are
proper in `A^m_c`.  Removing these images and the discriminants of the
fixed-degree `a`-intersection polynomials produces a nonempty open `U`.
For `c in U`, each component meets the `a`-line in smooth transverse points,
with no component collision.  This is the exact geometric input needed by
C/68, not an unsupported inference from singularity terminology.

The fixed nonzero leading coefficient for the caustic intersection, and the
finite fixed-degree `t`-cover for Maxwell, prevent points from appearing at
`a=infinity` after a further shrink of `U`.  Homogenized intersection
polynomials consequently have no `[1:0]` point.  The pair consisting of
`P^1_a x U`, the reduced divisor closure, and the constant infinity section
has locally moving disjoint punctures; local root labeling and disjoint
discs give the required pair-complement trivializations.  This supplies the
nonproper-projection hypothesis needed in C/68; bare Ehresmann is not being
used.

5. Affine discriminant fibration and infinity convention.  Over
`T=S\Disc'`, forgetting `b` has fibre `A^1_b` minus the `n-1` distinct
critical values, hence the universal punctured-line bundle with fibre group
`F_(n-1)`.  Filling the base divisors gives the affine
Zariski--van Kampen quotient by `x=gamma.x` for the monodromy of
`pi_1(T)`.  The total space is the unordered configuration space of `n`
points, so its group is `B_n`.

There is no relation killing the product of finite meridians: the fibre is
`A^1`, not `P^1`; that product is the loop at affine infinity.  The
discriminant as a polynomial in `b` has degree `n-1` and constant nonzero
leading coefficient because the derivative is monic up to the fixed scalar
`n`, so no finite critical value escapes through `b=infinity`.

The final equality of the restricted and full relation sets uses the C/68
lemma that `p^{-1}(U)->T` is pi-one surjective by general position and that
the fibre image is consequently normal in `pi_1(T)`.  With that imported
lemma, the transverse line meridians normally generate `pi_1(T)` and the
image is all of it; the two van Kampen normal closures are literally equal.
The present packet supplies the previously missing nonverticality,
transversality, and boundary-at-infinity facts.  It need not reprove the
general-position part, but the dependency should remain explicit in any
integration.

REPLACEMENT ARGUMENT: none required for the stated scope.  For standalone
clarity, retain the sentence that the C/68 inclusion-surjectivity/normality
lemma is an imported hypothesis; “contains meridians, hence all of
`pi_1(T)`” would be invalid without that normality.

CONDITIONAL SUFFIX THAT SURVIVES:

- For every `c in U`, the affine fixed-direction graph-dual complement has
  group `B_n`, with a smooth discriminant meridian mapping to a half twist.
- The generic Maxwell point is a simple bitangent with exactly two ordered
  tangency parameters, and the generic caustic/Maxwell line intersections are
  honest meridians.
- The all-simple-family propagation, peripheral saturation, and any JC2
  closure remain separate claims.

UNNECESSARY DEPENDENCIES: no literature general-plane theorem and no
all-degree saturation theorem are needed here.  Only the direct degree and
leading-coefficient computation for `J`, the elementary monic-discriminant
facts, affine ZVK, and the imported C/68 general-position lemma are used.

NON-CLAIMS: no assertion for every simple-flex/simple-bitangent coefficient
vector, no projective-complement relation, no peripheral centralizer
statement, and no conclusion for the unreviewed all-`W` family.

REOPENING CONDITION: reopen if the triangular `(t,c)<->(t,q)` map is not
available for the stated coefficient convention, if `disc(Q_n)` vanishes for
some `n`, if a vertical/infinity Maxwell component appears, or if the C/68
general-position/normality lemma is withdrawn.  None occurs under the frozen
packet's stated hypotheses.
