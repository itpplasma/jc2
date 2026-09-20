# A source-faithful part of the Seifert obstruction survives arbitrary gluing

21 September 2026. **AUTHOR REPAIR; independent review pending.**
Astra invention, not the separate Luna audit of torsion/17. No shared
repository edit, commit, status promotion, or subagent was used.

Frozen research revision: `51f49ac49749a38d2970f967e2e3f881af68dee1`.
At a later check main was `6800ffe228797510956503e802c8c0810414fa58`.
C/03, C/04, and C/31 were unchanged. The added sections 5--8 of torsion/17
at that later revision were also inspected; the repair below does not
assume their longitude fillings or incompressibility assertions.

## Result and exact scope

There is a valid T3 obstruction which does not require a missing component
to be a disc, any prescribed missing-filling slope, or the completed
boundary to remain Seifert fibred.

For every connected component `M_i` of the actual finite cover of the
target knot exterior at infinity, let `B_i` be its Seifert base. Cap the
ordinary boundary circles of `B_i` by nonsingular discs, preserving its
existing cone points, and call the resulting orbifold `Bhat_i`. Then

    pi_1(Z_can) surjects onto pi_1^orb(Bhat_i).           (1)

Consequently an actual plane-source boundary `Z_can=S3` forces, for each
`i`, genus zero and at most two EXISTING cone points in `B_i`; if there
are two, their orders must be coprime. In particular positive genus of
the covered exterior cannot be removed by any missing-divisor gluing.

This preserves the genus test and the original-cone part of torsion/17.
It does not preserve that note's extra cone orders `q_O` assigned to
missing fillings. Those require the actual gluing manifold and slopes.

An additional incidence-graph argument proves a one-place condition for
missing primes when the lifted exterior is connected. It does not prove
that a singular missing prime is a smooth embedded affine line.

## 1. Why the actual covered exterior is a boundary piece

Use the precise C/03 construction. On a compatible smooth projective
resolution `X`, let

    E_miss=(a^-1(B))_red,
    E_infty=(fbar^-1(L_infty))_red subset E_miss,
    E_fin=union of the other components of E_miss.

Here `B` is the closed missing set, including target infinity. In particular
all exceptional curves over a missing point, including a mixed retained/
missing intersection, are included in `E_miss`. The canonical boundary
is `Z_can=-boundary N(E_miss)`.

Choose a sufficiently large target sphere `S_R`, transverse to the smooth
ends of `D`, and a small tubular neighborhood `N(K)` of its link
`K=D intersect S_R`. Put `E_K=S_R\int N(K)`. The sphere and tube avoid
the finite singularities. Its full inverse image

    Mtilde = fbar^-1(E_K)

is a genuine unbranched finite cover, lying wholly over `V=A2\D`.
The resolution is an isomorphism over that cover, so none of its
exceptional curves meets the interior of `Mtilde`.

Here is the required relative neighborhood construction. The squared
Fubini--Study norm of the infinity section pulls back on `X` to a function
`nu` vanishing on `E_infty`. Over the affine target it is
`(1+|u|^2+|v|^2)^-1`. In SNC coordinates it is a positive smooth unit times
a product of positive powers of `|z_j|^2`. The collar argument in C/03
therefore allows the regular neighborhood

    N_infty={nu <= (1+R^2)^-1}

for large `R`, whose boundary contains exactly `Mtilde` over `E_K`.
Take compatible small plumbing tubes around `E_fin`. Their intersections
with this outer level can be confined to the inverse image of `N(K)`:
every such component maps into `D`, whereas the compact lifted exterior
is disjoint from it. Choose the tubes relative to a collar of the lifted
exterior, then round corners outside that collar.

The union of these tubes with `N_infty` is a regular neighborhood of
the FULL `E_miss`. In a crossing chart it includes precisely the missing
axes and their plumbing; away crossings it is the usual normal disc
bundle. This is the same local neighborhood construction as C/03, with
the outer level held fixed over `E_K`. It follows that, up to the boundary
identification of C/03,

    Z_can = Mtilde union_(disjoint boundary tori) C.      (2)

The complementary compact three-manifold `C` is left completely general.
It includes retained normal-disc attachments, normal-circle bundles over
missing curves, finite singularity and exceptional plumbing pieces, and
the remaining infinity collars. It can join several boundary tori and
need not be a union of solid tori. Its slopes and framings have not been
replaced by slopes on the target sphere.

This is a NEW relative consequence of the reviewed C/03 adapter, supplied
with an author proof here. C/04 did not itself certify this decomposition.
Its decisive review point is the relative neighborhood choice above.

## 2. A gluing lemma that needs no incompressibility

Let a compact connected three-manifold `M`, with boundary a nonempty union
of tori, be a codimension-zero submanifold of a connected closed `Z`.
Set

    Q(M)=pi_1(M)/normal_closure(images of all pi_1(T), T in boundary M).

Then there is an epimorphism `pi_1(Z) -> Q(M)`.

Proof: use the van Kampen presentation for the decomposition into `M`
and the connected complementary components. Send the vertex group of
`M` to `Q(M)`, every other vertex group to 1, and every connecting stable
letter to 1. Every gluing relation is satisfied, since both generators
of every boundary torus are killed in `Q(M)`. The map is onto because
`pi_1(M)` maps onto `Q(M)`. This presentation argument does not assume
that an edge group injects into either adjacent vertex group. It also
handles disconnected complements; collapsing a disconnected complement
without tracking connecting paths would not be an adequate proof.

Apply this separately to each component of `Mtilde` in (2).

## 3. Compute the quotient for a Seifert piece

Let `M` have oriented Seifert base of genus `g`, `b>=1` boundary circles,
and cone orders `alpha_1,...,alpha_s>=2`. Delete small discs around the
cone points. The remaining oriented circle bundle over a surface with
boundary has a section. With regular fibre `h`, base boundary curves
`d_j`, cone curves `q_i`, and handle curves `a_l,b_l`, van Kampen gives
the usual presentation: `h` is central,

    q_i^alpha_i h^beta_i=1,
    product_l [a_l,b_l] product_i q_i product_j d_j=h^e.

Each boundary torus has subgroup generated by `h` and its `d_j`.
Killing all such subgroups gives exactly

    Q(M)=<a_l,b_l,q_i |
           q_i^alpha_i=1, product_l[a_l,b_l] product_i q_i=1>
        =pi_1^orb(Bhat).                                (3)

The twisting parameters `beta_i` and `e` disappear, as do ALL choices
of gluing the complementary manifold. This proves (1).

The group in (3) is trivial exactly when `g=0`, `s<=2`, and, if `s=2`,
`gcd(alpha_1,alpha_2)=1`. Here is a direct proof of the obstruction part.
For `g>=1`, kill the cone generators to obtain the nontrivial closed
surface group, whose abelianization is `Z^(2g)`. For `g=0,s=2`, the
presentation is cyclic of order `gcd(alpha_1,alpha_2)`. For `s>=3`, kill
all but three cone generators to obtain a nontrivial triangle group.

For completeness, nontriviality of every triangle group `(p,q,r)`, with
`p,q,r>=2`, has an elementary matrix witness. Put `zeta=exp(pi*i/p)`,
`t_q=2*cos(pi/q)`, `t_r=2*cos(pi/r)`, and

    X=diag(zeta,zeta^-1),
    u=(t_r-zeta^-1*t_q)/(zeta-zeta^-1),
    v=(zeta*t_q-t_r)/(zeta-zeta^-1),
    Y=[[u,1],[u*v-1,v]].

Then `det X=det Y=1`, `tr Y=t_q`, and `tr(XY)=t_r`. Their eigenvalues
show that `[X],[Y],[XY]` have respective exact orders `p,q,r` in
`PSL2(C)`. In particular this representation is nontrivial. The denominator
is nonzero since `p>=2`. This proof needs no classification of closed
Seifert three-manifolds or inference from a homology sphere to a sphere.

In particular (1) gives `b1(Z_can)>=2g` for each piece, so positive base
genus survives even attachments along fibre slopes or along multiple tori.

## 4. One place follows from the gluing graph, with the source incidence kept

Suppose `Mtilde=M` is connected, and let `C_1,...,C_c` be the connected
components of `C` in (2). Let `b` be the number of boundary tori of `M`.
The incidence graph has one vertex for `M`, one for each `C_j`, and one
edge per gluing torus. Killing every vertex group in van Kampen gives

    pi_1(Z_can) ->> free_group_(b-c).                    (4)

Every `C_j` meets `M`. Hence a simply connected `Z_can` requires each
`C_j` to meet `M` along exactly one torus. If one complementary component
meets `M` along `p>=2` tori, the obstruction already has free rank at least
`p-1`. No irreducibility, incompressibility, or solid-torus exception is
needed. In particular an annular connecting piece gives the same obstruction.

For a missing prime `E_j` in the finite normalization, take its smooth
strict transform in `X`, punctured at infinity and at the finitely many
intersection/resolution points. This curve is connected, as is its normal
circle bundle. That boundary piece lies in `C` and connects the collars
of ALL infinity ends of `E_j`. Each such end gives a distinct boundary
torus of `M`. The extra finite singularity and exceptional pieces do not
disconnect this circle bundle; all exceptional curves over missing points
remain missing by C/03's full-inverse-image rule.

Thus, under the connectedness hypothesis, (4) forces every missing prime
to have exactly one place at infinity. At least one exists because it is
an affine curve finite over a target curve.

To justify genus zero independently of the finite attachments, let `P_j`
be the unit normal circle bundle over the smooth strict transform after
removing small discs at every finite crossing/resolution point and every
infinity point. The SNC plumbing realizes `P_j` as a connected compact
codimension-zero Seifert submanifold of `Z_can`, with torus boundary.
Apply section 2 to `P_j` itself, with all its complementary pieces left
arbitrary. Killing its boundary torus groups kills the fibre and each
puncture loop, giving

    pi_1(Z_can) ->> Q(P_j)
                = pi_1(compact normalization of E_j).

Thus `Z_can=S3` forces genus zero. This argument does not discard finite
plumbing pieces: they belong to the complement killed by the quotient.
Together with the one-place conclusion, the AFFINE NORMALIZATION is `A1`.
This explicit submanifold step is the repair supplied in C/69; fresh
review of the repaired packet is pending.

This does not identify a singular prime with its normalization or give a
disc neighborhood in the unresolved surface. A cusp can invalidate that
last identification; the exceptional plumbing must still be retained.
Theorem 6.1's smoothness assumption is unnecessary for the one-place
conclusion via (4), but the subsequent claim `E_j=A1` still needs normality
or smoothness of the prime itself.

For the actual canonical quartic, connectedness can be obtained without
the improper radial Stein argument in torsion/17. Choose a generic affine
projection finite on `D` and a generic fibre line so far from the origin
that it lies outside `B_R`. Zariski--van Kampen makes its punctured-fibre
group surject onto `pi_1(A2\D)`; C/14 supplies this marked calculation in
the quartic case. For large `R`, the pair consisting of the ambient space
and `D` is a product outside the sphere: radial distance on the smooth
curve has no further critical values, and a tangent vector field extends
to the ambient annulus and trivializes each compact radial interval.
The far fibre therefore maps through `pi_1(E_K)`. This proves
`pi_1(E_K) -> pi_1(A2\D)` is onto, hence its restriction to a transitive
cover is connected. This paragraph is an author topological/source
adapter, not a claim that C/14 reviewed an explicit infinity word map.

## 5. The corrected orbit test and its remaining adapter

On each transitive component of the ACTUAL restricted exterior monodromy,
let `h` be the regular fibre. Its cycles have common length `N`. On their
orbit set of size `D`, let `xbar,ybar` be the two actual cone monodromies
for a base `D2(p,q)`, and let `mbar` be the actual boundary monodromy.
Write `n_p,n_q` for their numbers of cone cycles and `t` for the number
of boundary cycles. Counting ramification of the base cover gives

    2-2g-t = n_p+n_q-D.

An `xbar`-cycle of length `l` contributes a cone of order `p/l` when
that exceeds one; similarly use `q/l` for `ybar`. Equations (1)--(3)
require `g=0` and at most two of THESE cones, with coprime orders if two.
This test is independent of retained labels and missing filling slopes.

Using `rho(Delta^2)`, named braid words for `x,y`, and `rho(sigma)` in a
script still requires the actual marked inclusion of the infinity knot
group to be proved. The abstract relations `x^p=y^q=h` or coarse cycle
types do not identify that inclusion. This packet proves the boundary
piece/gluing mechanism, not those particular exported word identities.

Thus a verified exterior genus of eight would already exclude the
degree-342 example, with no one-place or zero-framing assumption. Its
reported genus and word marking were not independently recomputed here.
The old finite table's added `q_O` exclusions cannot be retained merely
because the weaker test is now justified; its standard degree-four row,
with genus zero and only an original cone of order three, passes this test.

## 6. Exact controls of the failed bridges and surviving quotient

One place does not imply genus zero: the smooth affine curve
`w^2=t^3-t` has one point at infinity. Its double cover of `P1_t` has
four simple branch points `-1,0,1,infinity`, so Riemann--Hurwitz gives
genus one. Its compact core is a punctured torus, not a disc. This is a
control of the intermediate implication, not a proposed Keller source.

The actual canonical quartic is itself not an embedded target disc:
its `A1` normalization identifies two parameters at the node, giving
`chi(D)=0`, as recorded in C/31. Its large compact curve core likewise
has Euler characteristic zero. Its singular image cannot supply the
smooth disc normal framing asserted in torsion/17.

Slopes remain consequential when the quotient test passes. The trefoil
exterior has base `D2(2,3)`, so (3) is trivial. Its meridional filling
is `S3`, while zero-longitude filling has `H1=Z`. The same exterior and
orbit data admit both topological outcomes. This does not assert both
are realizable from one fixed algebraic normalization/label record; it
shows why that full record's framing cannot be replaced by orbit counts.

Bounded GAP controls independently evaluate the Seifert group presentations
after killing the WHOLE boundary torus. They obtain `Z^2` for genus one;
orders 1 and 2 for cone pairs `(2,3)` and `(2,4)`; and a nontrivial order-60
group with trivial abelianization for `(2,3,5)` under three framing choices.
The last case also has the concrete A5 certificate
`u=(12)(34), v=(135)`, of orders `2,3`, with `uv` of order five and
`<u,v>=A5`. Thus homology alone would miss a real obstruction. The script
also checks the two trefoil filling groups at the stated scope.

Files: `/tmp/astra-seifert-source-repair-check.g` and its matching `.log`.
GAP 4.16dev; command `gap -q /tmp/astra-seifert-source-repair-check.g`;
exit status 0. GAP printed an unrelated unavailable-package notice for
`packagemanager`; the script uses no such package. These are algebraic
controls, not verification of the relative source-neighborhood theorem.

## 7. Primary input, provenance, and handoff

Finite covers of a Seifert manifold inherit its circle fibration, and the
base is an orbifold cover. The fibre-to-base group sequence is standard.
Both were read in the primary source: Peter Scott, *The geometries of
3-manifolds*, Bull. London Math. Soc. 15 (1983), 401--487, p. 431 before
Lemma 3.1 and Lemma 3.2 on p. 432.
[Primary text](https://www.maths.gla.ac.uk/~mpowell/Scott%20-%20Geometries_of_three-manifolds.pdf).
Finiteness of our covers ensures lifted fibres are circles, not lines.
The gluing quotient and the triangle-group witness were proved above;
no classification of closed Seifert fillings is imported. Novelty unresolved.

Frozen Git blobs at the initial revision:

    torsion/17 7dc43bb85f37fd1c6e671e31ba02e71a8e7f4863
    C/03       1a38a070ea9156028eef4f9ea0b066ce19d98c86
    C/04       554d8e26522437440ce5eb68518c7594ca23086a
    C/31       37ce02085f094335ab722588d6bbdecd57178d13

Checker SHA-256:
`faa84eaa883ddaa50931ca508f5391b8e5841f75d948a50ef3c2fadbf647aa6e`.
Log SHA-256:
`d5574aeb3d0ba88bfb897b37bff73f74d4c937933a40c5e53685c7dea869822d`.

MODE / RESULT: REPAIR; source-boundary quotient independent of gluing slopes.
FIRST REMAINING GAP: actual exported infinity-word applicability, followed
by excluding all actions passing the corrected T3 test together with T2.
SURVIVING SUFFIX: C/03--04 give `Z_can=S3` for actual plane sources; the
relative embedding and quotient then impose the stated necessary conditions.
NON-CLAIMS: universal T2+T3 contradiction, missing-filling longitude formula,
computed `q_O`, singular missing prime automatically `A1`, any new review,
universal quartic exclusion, or unrestricted JC2.
NEXT ACTION: fresh review of the relative neighborhood construction and
missing-prime incidence adapter; use actual infinity markings to evaluate
only the repaired test before seeking an all-degree T2+T3 contradiction.
