# Mixed-type trigonal unions with distinct second degrees

24 September 2026. AUTHOR-PROOF; fresh independent review required.
Reader: the research coordinator and independent proof reviewer.

## Exact theorem

Let D_i be finite birational polynomial A1-normalized plane curves in one
common coordinate frame, with normalization degrees (3,s_i), s_i>3,
gcd(3,s_i)=1, and pairwise distinct s_i. There are finitely many components.

1. If every mutual point is a transverse intersection of two smooth
   component branches, away from intrinsic singularities, with no triple
   points, then the deletion map is an isomorphism

       pi_1(C^2 minus union D_i) -> product_i pi_1(C^2 minus D_i).

   It preserves labelled component meridians. In particular the component
   meridian normal closures commute in ONE full marked affine complement.
   This applies to generic translates of every fixed tuple of such curves.
2. At arbitrary finite mutual contacts, the full reviewed C126 actual-source
   interface and a complete original Keller divisor yield exactly one
   active original component, with the action factoring through its
   original complement on the same sheets. The retained/peripheral data
   stay in the same original finite normalizer.
3. Under the reviewed sole-active trigonal source contract, such a complete
   divisor cannot occur for a noninvertible plane Keller map. The last
   step consumes the reviewed actual-source admission and exclusion theorem,
   not a new classification of every degree-three parametrized curve.

There is no bound on the distinct s_i, component number, finite mutual
contacts, covering degree, prime indices or residue degrees. Equal second
degrees, unequal first degrees and noncoprime degree pairs are not included.
The only standard topological import beyond the frozen reviewed proofs is
their same labelled equisingular triviality theorem for plane curves.

## First global falsifier test

The exact test uses the generic translated cones

    f=y^3-x^4, g=(y-2)^3-(x-1)^5.

Their y-resultant is squarefree of x-degree fifteen and avoids the two
cusps; all fifteen mutual points are smooth transverse points. Certified
Sirocco monodromy gives seventeen braids on six strands. The component
strand orbits are {1,2,6} and {3,4,5}. An exact presentation simplification
fixes every original fibre generator, so these remain the actual component
labels in the simplified presentation.

Eight of nine cross-generator commutators are literal relators. In
one-based generator notation the additional relator is

    x4 x5^-1 x1 x5 x2 x4^-1 x3^-1 x2^-1 x1^-1 x3.

Using only those eight cross commutators, eight explicitly checked
commuting cancellations identify it with

    x4 (x5^-1 x1 x5 x1^-1) x4^-1.

Thus the ninth cross commutator also vanishes. Every generator of one
component commutes with every generator of the other in the FULL affine
group. Their generated subgroups are normal (the other subgroup commutes
with them), so their meridian normal closures commute. There can be no
noncommuting global action of this generic example, of any degree.

cones.sage, check_global.sage, their logs and global-certificate.txt give
the exact polynomials, certified braids, relators, labels and cancellation
certificate. The certificate check rejects the mutant that asks the eight
commutators alone to imply the ninth. The initial translation (1,1) was
rejected as nongeneric: each cusp lies on the other component. Its log is
retained only as cusp-collision-control.log and is not evidence for the
generic claim. No finite action search is used as a universal proof.

## Infinity and constant affine intersection counts

In projective coordinates u=x/y, z=1/y at the common infinity point,
the branch of D_i has primitive leading orders

    ord(u)=s_i-3, ord(z)=s_i,

because the two normalization degrees are coprime. Its intrinsic infinity
type is the single primitive pair (s_i-3,s_i), allowing a smooth branch
when s_i-3=1. For i!=j the slopes differ, so leading-order substitution
gives

    I_infinity(D_i,D_j)
      = min(s_j(s_i-3),s_i(s_j-3))
      = s_i s_j - 3 max(s_i,s_j).

Translations preserve the leading coefficients and these unequal orders.
The same is true of the individual weighted dilations used below, including
their cone limit. Each intersection with the line at infinity has order
s_i. Thus every individual infinity branch type, every pairwise contact,
and every contact with the infinity line is fixed. Plane-curve embedded
classification and the labelled equisingular triviality already imported
by Theorem SE give a simultaneous local pair identification at infinity.
Equivalently, the ordered distinct slopes and primitive pairs give a
constant simultaneous embedded resolution with labelled infinity strata.

Bezout therefore gives affine pair intersection length 3 max(s_i,s_j),
constant throughout these families. This is positive. There is no passage
from finite-goodness alone to infinity constancy; the C186/C187 control
fails the distinct-slope hypothesis precisely at this calculation.

## Mixed cone product

The complete argument is in cone-lemma.md. Its decisive distinction from
the earlier unequal-first-degree obstruction is the COMMON cubic cover
Y=y^3, which turns every cone y^3=c_i(x-a_i)^(s_i) into a graph.

Order the second degrees so S=s_1 is largest. At a generic representative
make every other coefficient small. On a strip about a_1, all S graph
intersections with each lower-degree graph cluster near a_1 and stay
simple. Flatten those lower graphs to distinct constant heights without
altering the marked strip. The strip contains a whole regular x-fibre,
so its group surjects onto the full downstairs complement group.

The flattened model has group F_S semidirect F_k over the punctured Y-line.
The global zero section splits its fibration. Its lifts about nonzero
heights centralize F_S. Replace its lift about zero by a genuine
D-meridian g (differing by a fibre element); freeness of the base retains
the splitting. The zero-section lift itself links A and cannot be used
for branch filling. Impose g^3=1 and pass to the D-linking kernel.
The Schreier kernel of C_3 * F_(k-1) -> C_3 gives the lower meridians. The largest cone's normal closure commutes with the combined
normal closure of all other cones. Filling the largest cone and induction
give the other factors. The possible remaining kernel is central; the
five-term homology sequence kills it because all pairwise node tori map
onto the pairwise meridian generators of H_2(product_i T(3,s_i)).

This proves the deletion-induced cone product for every generic cone
configuration, including its exact meridian markings. It is not an
inference from a local tube group or a finite census.

## Fixed shapes to cones in one family

Write the original normalization of D_i as (p_i(t),q_i(t)), with leading
coefficients alpha_i,beta_i nonzero. Introduce one nonzero parameter epsilon
and independent translations (a_i,b_i), using the polynomial family

    eta_i,epsilon(t)=(epsilon^3 p_i(t/epsilon)+a_i,
                     epsilon^(s_i) q_i(t/epsilon)+b_i).

For epsilon!=0, each component individually is the image of its original
curve under the affine dilation/translation
(x,y)->(epsilon^3 x+a_i,epsilon^(s_i)y+b_i). This is not asserted to be
one component-independent target automorphism. It is an explicit family
of unions in ONE fixed target, whose mutual geometry is checked below.

Every intrinsic singularity of each component preserves its analytic type
for epsilon!=0. The leading coefficients, infinity types, and pairwise
infinity contacts are fixed by the preceding calculation. The locus V
in C* x C^(2k) where mutual intersections are all transverse smooth
points, with no triples or intrinsic collisions, is Zariski open. It is
nonempty (as also follows from generic translations). It is connected
because the parameter space is irreducible. All finite singularity data
and the complete labelled infinity germ are constant on V. The same
reviewed equisingular triviality therefore identifies the full complements
and their labelled meridians on V. In particular every good original
translated tuple at epsilon=1 has the same marked group as a small-epsilon
tuple chosen next.

At epsilon=0 the components are cones

    x=alpha_i t^3+a_i, y=beta_i t^(s_i)+b_i.

Choose b_i=0 and generic distinct a_i, so these cones have only transverse
mutual nodes, no triple points, and no cone passes through another apex.
The cone lemma allows their fixed nonzero coefficients
c_i=beta_i^3/alpha_i^(s_i). Take small disjoint weighted balls about the
apices, using weights (3,s_i) separately in each ball. Only its own cone
occurs in each ball. Off those balls the small-epsilon union is isotopic
to the cone union: all smooth pieces and mutual nodes persist, and the
constant infinity resolution controls the noncompact end. The surviving
nodes account for all 3 max(s_i,s_j) intersections per pair; none can
appear elsewhere. Thus sufficiently small nonzero epsilon lies in V.

The inner complement in ball i has the original group G_i. Indeed the
inverse individual dilation takes that fixed weighted ball to a weighted
ball of radius tending to infinity in the original component coordinates.
The leading coprime parametrization gives the same tame torus-knot end
used in reviewed R_k/Claim R's single-component boundary-surjection step.
All intrinsic singularities are inside for sufficiently small epsilon,
and increasing that radius changes no complement group. The boundary
group is L_i=T(3,s_i), with the reviewed meridian-preserving surjection
L_i -> G_i. No second global source or simultaneous componentwise
coordinate change is inferred from these individual identifications.

Van Kampen now glues the inner pieces into the cone exterior. If N_i is
the kernel of L_i -> G_i, the result is

    G=(product_i L_i)/<<N_i in labelled factor i>>
      = product_i G_i.

The boundary inclusions are the coordinate inclusions: deleting all other
cones identifies boundary i with the individual cone group, and kills it
in every other factor. Thus this is exactly the full marked deletion map
in claim 1, not only an abstract group isomorphism.

## Arbitrary contacts and the original source

For arbitrary original mutual contacts, use small independent component
translations into the good locus. The finite construction of the reviewed
coprime-union-singular-contacts theorem supplies one labelled boundary
collar at every contact and separate pair maps for all analytic branches,
including singular branches. Literal translation near each singular germ
preserves its full knot group; the maps agree on each whole common collar.
This part requires no equality of second degrees. Replace that theorem's
distinct weighted-point infinity paragraph by the simultaneous constant
infinity germ proved above. It supplies the compatible exterior map.

C168--C170 then transport the actual nonabelian action and retained systems
with identical image H. Original component meridians have unchanged images,
so their normal closures A_i in H are unchanged. Claim 1 on the perturbed
union gives pairwise [A_i,A_j]=1 in the original image. Every pair of
components has a positive finite intersection count. At an original
meeting, C126 supplies disjoint supports for the two local analytic-branch
normal images, even at cusps or multiple points. The reviewed one-active
group argument therefore shows that at most one A_i is nontrivial;
transitivity on mu>1 sheets gives exactly one. Filling the others factors
the ORIGINAL action through the surviving original component complement.

The surviving B has normalization projection degree three. The reviewed
r7-nodal-quotient-gate topology/source theorem explicitly admits every
actual sole-active degree-three-projection curve: CB supplies two isolated
A_even cusps and otherwise smooth two-branch contacts in that source
setting, excluding the other projection-critical alternatives. Inactive
complete-divisor components, including ones through those cusps, are
allowed. Its algebraic and topology reviews together give the exclusion.
The source remains the same Y with U=Et(pi), chi_c(U)=1+u, counting every
index-one omission. Its positive defect 1+u contradicts the preserved
trigonal all-action nonpositive defect. No Euler identity is evaluated on
the translated union or on a new hypothetical source.

## Scope and evidence

This supplies the mixed-type generic-commutation hypothesis (B) beyond
bb5 Theorem SE; the unequal-slope calculation supplies (A). For more than
two components the proof uses the full marked product above rather than
silently applying a two-component theorem. The final source consequence
requires all the frozen C126/saturation/sole-active admission contracts.
Without those, claim 1 remains a pure topological product theorem.

The initial genuine global test supports the proof but is not used to
universalize it. Equal slopes can lose infinity intersections under
translation (C186/C187); unequal first degrees do not admit Y=y^3 as a
common graph cover. Neither case is settled. The three-dimensional control
has a surface branch locus and none of these plane-fibre/source interfaces.

freeze.json pins cone-lemma.md, all programs/data, exact base and patch,
and the reviewed cone, R_k, SE, contact transport and trigonal source inputs.
No authoritative files or global goal status are changed by this packet.
