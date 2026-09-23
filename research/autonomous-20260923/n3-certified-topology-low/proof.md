# An analytic replacement for the two N3 braid computations

Status: AUTHOR-PROOF, pending fresh independent review. Author: controller's
`n3_certified_topology_low` worker. Base revision at writing:
`585d44de8793d13df3881cf9e296446de42c5ec3`.

## Claim and scope

Put

\[
 C=\{y^2=x(x+1)^2\},\qquad
 D_{b,e}=\{(y-e)^2=(x-b)(x+1+b/2)^2\}.
\]

**Theorem.** The complement groups at `(b,e)=(2,0)` and `(1/3,2/5)`
are both `Z^2`. More generally, the same holds on the `U5` and `U7`
of the original N3 packet. No numerically tracked braid word, Sage/Sirocco
output, or finite quotient test enters this proof.

The new implication is: an exact real wiring calculation at the deck point,
followed by compact nodal isotopy and a surjection, supplies the sample
premises of N3. The original carrier is the actual affine plane complement.
The consumer is N3's unchanged Lemma N and its parameter-constancy argument.
This packet does not assert a new proof of the source-local Theorem A or of
JC2. Its decisive two-dimensional input is plane-curve van Kampen; the
three-dimensional normalization control has no such plane presentation.

The closest hostile control is the cuspidal III* `(L)` pair in
`research/coord-20260922/bl1-r7-L-deck-budget-lemma/proof.md`: the first
graph there has a triple zero and no separate transverse zero. The final
commutation imposed below at `x=0` is absent. Thus that nonabelian control
does not pass the decisive hypothesis.

## 1. Exact deck calculation

Take `b=2`, `e=0`, and write

\[
 f(x)=x(x+1)^2,\qquad g(x)=(x-2)(x+2)^2,
 \qquad f-g=5x+8.
\]

In the quotient plane `(x,Y)`, let `E`, `F`, `G` be the three graphs
`Y=0`, `Y=f(x)`, `Y=g(x)`. Their only collisions are the following,
in increasing real order:

| x | Colliding graphs | Contact order | Adjacent positions |
|---|---|---|---|
| -2 | G,E | 2 | 2,3 |
| -8/5 | F,G | 1 | 1,2 |
| -1 | F,E | 2 | 2,3 |
| 0 | F,E | 1 | 2,3 |
| 2 | G,E | 1 | 1,2 |

Positions are increasing real `Y` at regular real `x`. For `x<-2`,
the order is `F,G,E`: both polynomials are negative and `f-g<0`.
An even contact preserves the order, and an odd contact swaps it. This
proves every position in the table exactly. At each collision the third
value is distinct. Along each intervening real interval the three values
remain real and distinct, so their ordered transport adds no braid.

Here is the required elementary real-wiring rule, including its conventions.
Transport a geometric fibre basis from left to right, bypassing each real
critical value by a small semicircle all on the same side. When two real
analytic graphs have difference `(x-c)^m u(x)`, `u(c) != 0`, the local
full loop is the `2m`-th power of the adjacent half twist and the
semicircle transport is its `m`-th power, with a possible simultaneous
orientation/convention reversal. To see this, shrink the disc until the
unit `u` is homotopic to its nonzero constant without a collision. The
difference then rotates by `2m*pi` on a loop and `m*pi` on a semicircle;
the third point stays outside this small two-point disc. This is an exact
local braid computation, not a numerical path calculation.

Use the Artin change on an adjacent pair

\[
 T(p,q)=(pqp^{-1},p),\qquad
 T^{-1}(p,q)=(q,q^{-1}pq).
\]

A transverse collision imposes `[p,q]=1`. A contact of order two imposes
`(pq)^2=(qp)^2`. The full twist satisfies

\[
 T^2(p,q)=((pq)p(pq)^{-1},(pq)q(pq)^{-1}).
\]

In particular, applying `T^{2}` or `T^{-2}` to a pair conjugates its
commutator, and after imposing commutation either `T` or `T^{-1}` merely
swaps the two entries. These statements make all sign choices below
irrelevant.

After transporting past the first contact at `-2`, denote the transported
free basis by `(a,b,c)`. This is a free basis because the transport is a
braid automorphism. We keep but do not need the relation at `-2`.

At `-8/5`, the relation is `[a,b]=1`. Modulo that relation, the subsequent
semicircle transport makes the tuple `(b,a,c)`.
At `-1`, transport changes the last pair `(a,c)` by `T^{+2}` or `T^{-2}`;
call the resulting pair `(u,v)`. The relation at the next point `0` is
`[u,v]=1`. Since `(u,v)` is a simultaneous conjugate of `(a,c)`, this
relation is precisely `[a,c]=1`. With it imposed, the transport at `-1`
is the identity and that at `0` is the swap: the current tuple is
`(b,c,a)`. Finally the relation at `2` gives `[b,c]=1`.

Thus the three relations from the transverse graph intersections already
force the whole group to be abelian. The two even-contact relations then
hold automatically. Conversely every local monodromy here is pure on
graph labels, and all its relations vanish in the free abelian group on
the three graph meridians. Plane van Kampen therefore gives exactly

\[
 \Gamma=\pi_1(\mathbb C^2_{x,Y}\setminus(E\cup F\cup G))
       =\mathbb Z^3.
\]

This is also the group over any `x`-disc containing the five critical
values: the polynomial is monic in `Y`, and no further affine critical
value exists.

The map `(x,y)->(x,y^2)` is an unramified double cover after deleting
`E` downstairs and `y=0` upstairs. If `e_E` is a meridian of `E`, its
parity is one, while the meridians of `F,G` have parity zero. Filling
back `y=0` upstairs kills the squares of the `E` meridians. Hence the
upstairs group is

\[
 \ker\bigl(\Gamma/\langle\!\langle e_E^2\rangle\!\rangle
                   \longrightarrow\mathbb Z/2\bigr)=\mathbb Z^2.
\]

One can also see this directly inside the index-two subgroup of
`Z^3`: it has basis `e_E^2,e_F,e_G`, and filling kills the first basis
element. This proves the deck sample without any group simplifier.

## 2. A bounded deformation does not need constant topology at infinity

Continue to fix `b=2` and vary the complex parameter `e` near zero. Let
`W_e=C union D_{2,e}`. Take the closed disc `B={|x|<=3}` and a large
closed `y`-disc `K={|y|<=20}`. On `B`,

\[
 |f(x)|\le48,\qquad |g(x)|\le125.
\]

For `|e|<1`, every point of `W_e` over `B` has `|y|<13`, so no curve
meets the horizontal boundary `|y|=20`. Radial retraction outside `K`
identifies the homotopy type of the complement over `B` with its
complement in `B times K`.

At `e=0`, the four singular points of `W_0` over `B` are:

* the node of `C` at `(-1,0)`;
* the node of `D` at `(-2,0)`;
* two transverse mutual intersections at `x=-8/5`,
  `y^2=-72/125`.

The first node stays fixed and the second translates to `(-2,e)`.
The mutual intersections persist as two distinct transverse intersections
by the complex implicit-function theorem: `y != 0` there and `f'-g'=5`.
For all sufficiently small `e`, these are the only singularities in the
compact cylinder. Indeed, away from small disjoint neighborhoods of the
four points the original curve is smooth; compactness excludes the
appearance of another singularity. In each of the four neighborhoods,
two smooth transverse branches persist and their unique intersection
is given by the implicit-function theorem. At the vertical boundary
`|x|=3`, the projection on each branch is a submersion (its only branch
values are `0,2`), and neither node lies there. Thus the curves meet
that boundary transversely, uniformly for small `e`.

For completeness, the compact isotopy assertion here can be constructed
locally, without assuming anything at infinity. On a short real
parameter segment `e=t*epsilon`, flatten the two transverse branches
near each node to the two coordinate axes using local coordinates
depending smoothly on `t`; this gives a local lift of `d/dt` tangent to
the moving branches. On the smooth part, the implicit-function theorem
gives such a lift. Near the vertical boundary choose it tangent to the
boundary as well, possible by the transversality just checked. Away from
the curves use any boundary-tangent lift. A partition of unity combines
these lifts: having parameter component one and tangency to each moving
branch and boundary are affine linear conditions on the vector field.
The resulting field on the compact cylinder integrates for the whole
short parameter segment. Its flow is an ambient isotopy of pairs.
The four node neighborhoods can be chosen disjoint; at a node the local
lift is tangent to both branches. There are no horizontal-boundary
intersections and the corners cause no difficulty (the field can be
chosen tangent to both faces).

It follows that, for every sufficiently small `epsilon`,

\[
 \pi_1((B\times\mathbb C)\setminus W_\epsilon)
 \cong\pi_1((B\times\mathbb C)\setminus W_0)=\mathbb Z^2.
\]

The equality on the right follows from Section 1, since `B` contains
all the deck sample's critical values. Although the two mutual
intersections have the same `x` value at zero and separate for nonzero
`epsilon`, they are different points in the plane. Splitting their
projection values does not change this compact ambient isotopy.

## 3. The full nearby complement is also Z^2

For small nonzero `epsilon`, choose a regular vertical fibre with `x`
in the interior of `B`. The defining equation is monic of degree four
in `y`, so affine van Kampen says that the fundamental group of this
fibre generates the full complement group. The fibre lies in the
bounded-base complement just computed. Consequently inclusion induces
a surjection

\[
 \mathbb Z^2\cong
 \pi_1((B\times\mathbb C)\setminus W_\epsilon)
 \twoheadrightarrow
 \pi_1(\mathbb C^2\setminus W_\epsilon).
\]

There is also a surjection from the group on the right to `Z^2`:
take winding numbers of the two polynomial factors
`y^2-f(x)` and `(y-epsilon)^2-g(x)`. Small meridians at smooth points
belonging to just one of the two irreducible components have winding
vectors `(1,0)` and `(0,1)`. The composite is a surjective endomorphism
of `Z^2`, hence an isomorphism; therefore both displayed surjections
are isomorphisms. The full nearby group is `Z^2`.

This step explicitly permits a new mutual intersection to enter from
infinity. Such an intersection supplies extra van Kampen relations;
it does not defeat the existing fibre-generation surjection. No
equisingularity at infinity between `e=0` and `e!=0` is asserted.

## 4. Passage to the requested sample and strata

The original N3 discriminant is

\[
\begin{split}
\Delta(b,e)={}&b(b+1)(b+2)(3b+2)\\
&\cdot(b^3+4b^2+4b+4e^2)(b^3+b^2+4e^2)\\
&\cdot(b^3+2b^2+b-e^2)(b^3+2b^2+8e^2)\\
&\cdot(27b^3+108b^2+144b+64+108e^2).
\end{split}
\]

At `(2,0)`, all factors are nonzero. Hence every sufficiently small
nonzero `epsilon` lies in `U7={e!=0,Delta!=0}`. The original exact
constancy argument now transports the nearby `Z^2` answer throughout
the connected complex hypersurface complement `U7`: on this locus
the monic vertical projection has seven distinct bad values, with
nonvanishing leading coefficient, so its transported van Kampen
relations stay constant. At `(1/3,2/5)` each factor is positive in
rational arithmetic; the only potentially negative summand occurs
in `b^3+2b^2+b-e^2=292/675>0`. Thus that sample belongs to `U7`.

Likewise the deck result propagates on the connected `U5` by the
unchanged five-bad-value constancy argument. This proves both requested
samples and removes their floating-point premise. The original N3
source exclusion follows conditionally on its already-reviewed
Theorem A/S6 inputs, with exactly its original support scope.

## Evidence, review inputs, and limitations

This is a hand proof with exact rational wiring data and a compact
isotopy argument, not a computation requiring a second numerical
oracle. Its behavioral checks are the explicit graph ordering/contact
factorizations, the Artin full-twist identity, the bounded-root
estimates, and the winding-number lower bound. In the cuspidal `(L)`
control the isolated simple `F,E` crossing does not exist; replacing
our double-plus-simple zeros by a triple zero invalidates the
commutation proof at its stated step.

The frozen upstream proof has SHA256
`99ae35a492496f124d29b73de9dcd816dea4db9aa344f7dac775a4ecc69f3597`
at `research/coord-20260922/bl2-r7-nodal-iii-star-deck-lemma/proof.md`.
The fresh Luna review there is the reason for this replacement. Review
should independently reconstruct Sections 1–3, especially the
real-wiring transport and bounded nodal isotopy. No authoritative
PLAN, graph, registry, or ledger was changed. This packet makes no
claim on Delta or on other source profiles.
