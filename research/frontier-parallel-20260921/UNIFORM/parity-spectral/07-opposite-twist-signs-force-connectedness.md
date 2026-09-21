# Opposite twist signs force ONE connected A-even/E6/E8 template

2026-09-21. AUTHOR-PROOF; independent review required. Unrestricted JC2 OPEN.
Frozen input pin: d34c3fb752f4012d04d3021e40a09db4b17e85e7.

## 1. Abstract theorem

Let Sigma be an oriented compact genus-g surface with one boundary component,
g>=1. Regard its interior also as a surface with one puncture. Let

    A=(a_1,...,a_g),       B=(b_1,...,b_g)

be two multicurves, disjoint within each list and in simultaneous minimal
position, whose 2g oriented homology classes form an integral basis. Write
phi=T_A T_B for the product of their POSITIVE multitwists. Assume that in
the mapping class group of the once-punctured surface some positive power
of phi is a product of NEGATIVE twists about disjoint curves, allowing the
empty product and discarding topologically trivial factors.

Then the actual geometric intersection graph is CONNECTED and is precisely
one of

    A_(2g);       E6 with g=3;       E8 with g=4.          (1)

The two systems fill the once-punctured surface. No prior connectedness,
filling, or bound on genus is assumed.

This strengthens the component theorem of 06 using the SIGN of infinity
monodromy, not just its zero entropy. It supplies geometric coverage for the
marked-spider producer, but does not supply that producer's based words.

## 2. First obtain the component list

Put C_ij=i(a_i,b_j), M_ij=[a_i] dot [b_j]. The nonsingular integral surface
intersection form gives det(M)=+1 or -1, hence det(C) odd by C=M mod 2.
By 06 section 2, the multitwist-power hypothesis gives geometric spectral
radius at most two, without requiring global filling. Apply 01/C222.
Every component is an even path, E6 or E8, and all intersections are zero
or one. Let the number of components be k. Component j contains 2n_j curves,
n_j of each colour, with sum_j n_j=g and n_j>=1.

## 3. Each component occupies a one-boundary genus-n_j subsurface

Choose pairwise disjoint small regular neighborhoods R_j of the connected
curve unions. A component graph is a tree with 2n_j vertices, hence there
are exactly 2n_j-1 transverse crossings in its curve union. That union has
2n_j-1 ribbon vertices and 2(2n_j-1) ribbon edges; its neighborhood has

    chi(R_j)=1-2n_j.                                    (2)

Its signed intersection matrix is [0 M_j;-M_j^t 0]. Tree parity makes M_j
nonsingular: the unique perfect matching gives det(M_j)=+1 or -1, regardless
of the crossing signs. The 2n_j core classes thus have a nondegenerate
intersection form. Consequently genus(R_j)>=n_j. Since R_j has nonempty
boundary, (2) forces

    genus(R_j)=n_j,          |boundary R_j|=1.            (3)

Denote that boundary circle by delta_j. The complement of the interiors
of the R_j in Sigma is connected and planar, with k+1 boundary components.
Indeed each R_j is a connected one-boundary subsurface of positive genus;
removing it leaves a connected exterior, and the genus additivity from
sum_j n_j=g leaves genus zero. Equivalently one can compute this directly
from Euler characteristic and the k disjoint separating delta_j.

If k>=2, each delta_j is essential and not puncture-parallel on the
once-punctured Sigma: one side has genus n_j>=1 and the other side contains
the puncture and at least one other positive-genus R_l. The delta_j are
pairwise nonisotopic. If k=1, the exterior is just the annulus between
delta_1 and boundary Sigma, so A union B fills the punctured surface.

## 4. A positive boundary-twist power on every component

Let psi_j=(T_A T_B)|R_j, with all twists supported away from its boundary.
After capping delta_j by a disk with one marked point, the multicurves fill.
Their geometric radius is strictly less than two. Thurston's two-multitwist
construction therefore makes the capped psi_j periodic. The exact primary
implication appears in Leininger's proof of Theorem 6.1, p.1326; it is not
inferred from finite-order homology.

Capping a fixed boundary circle by a once-marked disk has kernel generated
by the boundary twist, as recorded in Leininger section 10, p.1351. Therefore
for some integer h_j>0 and integer a_j,

    psi_j^(h_j)=T_(delta_j)^(a_j) in Mod(R_j, boundary).  (4)

We now prove the necessary STRICT sign a_j>0; periodicity alone is not enough.
Every positive twist, and every product of them, is right-veering. This is
Honda--Kazez--Matic, Right-veering diffeomorphisms I, Lemma 2.5. A negative
power of the twist about the unique boundary is not right-veering: an
essential arc starting at that boundary is moved left, as seen in its
boundary-annulus lift. Thus (4) implies a_j>=0.

If a_j=0, psi_j has finite order relative to the boundary. There is an
elementary argument using only right-veering which rules this out unless
psi_j is the identity. For each essential properly embedded arc alpha,
right-veering and preservation of the oriented arc order give

    alpha >= psi_j(alpha) >= ... >= psi_j^(h_j)(alpha)=alpha.

The arc order is antisymmetric, so every arc is fixed up to isotopy relative
to its endpoints. Choose a finite disjoint arc system cutting R_j into a
disk; isotope psi_j to fix those arcs, then use the disk Alexander isotopy.
Thus psi_j would be the identity relative to boundary. But its H_1 action
is not the identity: in the basis of the a and b core classes, the product
of the two twist actions has off-diagonal block M_j (up to simultaneous
sign convention), and M_j is nonzero. This contradiction proves a_j>0.

No claim about general torsion-freeness of a mapping class group or an
unverified numerical Coxeter boundary exponent is required here.

## 5. Opposite nonzero multitwist signs cannot agree

Suppose k>=2. Choose h a positive common multiple of the h_j. Since the
R_j are disjoint and phi is represented by the identity off their union,
(4) gives on the once-punctured Sigma

    phi^h = product_j T_(delta_j)^(b_j),   b_j>0.         (5)

All curves in (5) are essential, nonperipheral and pairwise nonisotopic by
section 3. The hypothesis supplies an exponent e>0 and an expression

    phi^e = product_l T_(gamma_l)^(-m_l),  m_l>0.         (6)

Raise (5) and (6) to powers e and h. They would identify a nonempty strictly
POSITIVE multitwist with a NEGATIVE multitwist on the same oriented surface.
This is impossible.

Here is the elementary uniqueness point needed for that last assertion.
A curve meeting the support of a nonzero multitwist cannot be fixed by all
its powers: in a twist-annulus cover, its crossing arcs acquire unbounded
relative winding; the usual bigon reduction does not remove that winding.
Consequently equality of two multitwists makes each support curve of either
side disjoint from the support of the other side, since it is fixed by all
powers of its own side. Their union is therefore a multicurve. Twists about
pairwise disjoint, pairwise nonisotopic essential nonperipheral curves are
independent: a transverse test arc or curve in the adjacent cut surfaces
detects the twist coefficient about each circle. Combining equal isotopy
classes in the putative equality above yields only strictly positive
coefficients on the nonempty union, so their product cannot be the identity.
This proves the contradiction, including the case that (6) is empty.

Thus k=1. Equations (1) and the filling assertion follow from sections 2--3.
QED.

## 6. Actual polynomial consequence

For the noncoordinate common pencil of any two disjoint irreducible affine
plane curves normalized by A^1, packet 05 supplies genus g=N, one puncture,
and the FULL identity phi=T_A T_B with N ordinary nodes at each selected
value. Packet 03 supplies the integral basis. Packet 06 section 1 supplies
precisely the NEGATIVE multitwist-power hypothesis of section 1 above.

Therefore, subject to independent review of those written proofs/imports,
EVERY such nodal pair admits actual transported vanishing systems with ONE
connected A_(2N), E6 or E8 geometric configuration. The finite-template
geometric problem for this disjoint-pair sector is reduced to (1), in all
degrees. There is no growing exceptional list hidden in N.

The missing source-facing step is still exact: obtain the common-based
positive node pairs, leaf conjugations, degree-two arm memberships and
joint generation required by C/211 section 6. C/212 reviews that abstract
consumer, not a producer from this geometry. A2 needs the explicit two-
vertex base case. This packet does NOT declare an unbased diagram to be a
marked presentation, does not claim the full reducible nongraph sector is
covered, and does not settle the irreducible or special-infinity residuals.

## 7. Controls and review handoff

The disconnected I_2 example passes parity and spectrum but fails the new
sign condition: on a genus-two one-boundary surface its two positive torus
factors have a nonzero POSITIVE separating multitwist power. It cannot also
have a negative multitwist power. Closing the surface and forgetting its
puncture would destroy this particular argument; the actual marked point
from 06 is load-bearing.

The surface in 04 has finite-order homological monodromy but fails even the
geometric multitwist-power condition. These controls are not Keller maps.
No finite script can certify the sign/marking implications proved here; the
matrix tests in 02 and 04 are controls, not their replacements.

Primary imports read: Leininger, arXiv:math/0304163v3, pp.1326 and 1350--1351;
Honda, Kazez, Matic, arXiv:math/0510639v1, definitions in section 2 and Lemma
2.5 on printed p.4 (the latter also inspected as a screenshot). No exact
E6/E8 boundary-twist exponent is imported. Classical theorems remain
CLASSICAL-IMPORTED; novelty of this signed-gluing application is unresolved.

Immediate independent review scopes: (i) the marked semistable sign and
full-monodromy premises in 05--06, (ii) the nonfilling reduction, and
(iii) sections 3--5 here, especially the puncture and strict boundary sign.
Codex owns canonical status integration. The active exact E6/spider marking
producer is not duplicated. All new actual-source-facing conclusions remain
AUTHOR-PROOF until that review; unrestricted JC2 is OPEN.
