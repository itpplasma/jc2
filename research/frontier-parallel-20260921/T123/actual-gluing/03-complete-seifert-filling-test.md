# Complete actual S3 test for an orientable-base Seifert filling

21 September 2026. T123 AUTHOR-PROOF; independent review pending.
Consumer: the genuine solid-torus attachments in packet 02, or other
independently supplied actual cap identifications. This is a finite-data
classification theorem, not a proof that all source data fail the test.

## Input and theorem

Let M be a compact connected orientable Seifert manifold, with orientable
base of genus g, b>=1 boundary components and exceptional pairs
(alpha_i,beta_i), alpha_i>=2, gcd(alpha_i,beta_i)=1. Use the fixed
presentation

    h central, q_i^alpha_i h^beta_i=1,
    product_(l=1)^g [x_l,y_l] product_i q_i product_(j=1)^b d_j=1.

Every boundary is filled by an ACTUAL solid torus with primitive meridian

    d_j^a_j h^t_j, gcd(a_j,t_j)=1.

Let f be the number of fibre slopes a_j=0. The filled closed manifold Z
is S3 exactly in one of the following two, mutually exclusive cases.

FIBRE CASE:

    g=0, f=1, no existing exceptional fibres,
    and |a_j|=1 for every non-fibre filling.

NON-FIBRE CASE:

    f=0, g=0,
    s + #{j:|a_j|>1} <= 2,
    |D|=1,

where s is the number of existing exceptional fibres and

    D = (product_i alpha_i)(product_j |a_j|)
                     * [sum_i beta_i/alpha_i + sum_j t_j/a_j].       (1)

The expression is an integer. Negative a_j are normalized by inverting
the whole slope before multiplying denominators; the fraction t_j/a_j
is unchanged. Unknown cap topology or an unknown boundary basis is not
an admissible input to this theorem.

## Proof in the fibre case

A primitive fibre slope is h or h^-1. It kills h. Eliminate one such
boundary generator from the global product relation. The remaining
presentation is exactly

    F_(2g+f-1) * (*_i C_(alpha_i))
                    * (*_(j:a_j!=0,|a_j|>1) C_(|a_j|)).              (2)

The other fibre-boundary generators are free; non-fibre boundary
generators have the displayed finite orders. No gluing coefficient t_j
remains after h is killed. A nonempty factor in (2), or positive free
rank, prevents S3. Thus the stated conditions are necessary.

For sufficiency, first perform all the non-fibre fillings, which are
regular by hypothesis. The remaining manifold has base a disc and no
exceptional fibres, hence is a solid torus with its regular fibre a
primitive core direction. Filling its last boundary by that fibre gives
a two-solid-torus genus-one splitting with meridian intersection one,
namely S3. Poincare's theorem is not needed for this step.

## Proof in the non-fibre case

The Seifert fibration extends across every cap. Its closed base has the
same genus. A slope with |a_j|>1 adds a cone of that order; a slope with
|a_j|=1 is regular and changes only the integer Euler coefficient.

If g>0, the fundamental group surjects onto the genus-g closed surface
group. If there are at least three genuine exceptional fibres, its
orbifold quotient surjects onto a nontrivial triangle group. Both cases
exclude S3, including homology spheres with perfect fundamental group.

In the remaining g=0, at-most-two-cone case, the closed Seifert manifold
is a lens space, including S2 x S1. Abelianizing the displayed
presentation and eliminating the filled boundary generators gives (1)
as the absolute-order determinant. For a lens space this determinant
has absolute value one precisely for S3. This proves both directions.

Equivalently, form the integral matrix with one row alpha_i q_i+beta_i h
for each cone, one row a_j d_j+t_j h for each boundary, and a final row
sum q_i+sum d_j=0. Its determinant agrees with (1) up to the sign of
normalized rows and the final row. This gives an independent exact way
to check the arithmetic, not a replacement for the Seifert topology.

## Choice invariance and an essential negative control

Replace cone sections by q_i'=q_i h^k_i and boundary sections by
 d_j'=d_j h^v_j, with sum k_i+sum v_j=0. Then

    beta_i'=beta_i-alpha_i k_i,
    t_j'=t_j-a_j v_j.

Both exceptional orders and the rational bracket in (1) are unchanged.
Changing the sign of a complete slope word changes no filling, and
reversing the fibre sign negates all beta_i and t_j without changing
any verdict. A checker must transform BOTH the sections and slopes.

For example the Seifert piece with pairs (2,-1),(3,1) filled by the
single slope d^5 h has determinant of absolute value one, but gains a
third exceptional fibre of order five. Its (2,3,5) triangle quotient is
nontrivial, so it is NOT S3. This specifically tests that a determinant
of one is not accepted as a general sphere certificate.

The same two-cone piece with actual slope d gives S3, while slope d h
gives a lens space with first homology of order five. These fillings
have identical intrinsic Seifert data and different actual attachments.
A missing longitude cannot be assigned merely to obtain the first one.

## Consumer and boundary

For a connected finite cover of a whole Seifert link exterior, the lifted
piece is again Seifert with orientable base. If the minimal-source
relative cap theorem in packet 02 applies, all actual cap slopes are
computed by its continued-fraction and collar matrices and can be
substituted here. This covers zero, one and two existing cones as well
as immediately excluding higher genus or excessive cones.

For a multiple-piece graph-manifold exterior, applying this theorem to
one piece is not a test of the full assembly unless all its complementary
pieces are the certified solid tori in its input. Packet 01's noncyclic
partial-boundary quotient sometimes forces exactly that situation;
otherwise the full graph gluing must still be retained.

Neither finite enumeration nor the fact that a suitable set of abstract
slopes exists supplies a Keller realization. The remaining universal
claim is that actual degree-mu>1 source records never satisfy the source
Euler, generation and all actual filling requirements simultaneously.
No such assertion is proved by this classification theorem.

Classical inputs: Hatcher's Section 2.1 Seifert filling and lens-space
facts, at the pages recorded in packet 01. The presentation arguments,
all fibre-slope edge cases and choice transformations are given above.
Status: AUTHOR-PROOF, not independent PASS or a Lean theorem.
