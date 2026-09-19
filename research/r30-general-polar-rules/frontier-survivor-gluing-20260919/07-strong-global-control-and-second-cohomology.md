# A stronger global survivor: explicit weighted two-form defects after filling

19 September 2026. AUTHOR deductions with explicitly attributed classical
inputs; independent review pending. Initial read for this continuation:
991863042c24378d9de9e970a09564f3ee22222e. This refines SG05, not a second
scheduler. No CAS, independent review or full gate was executed. The explicit
representatives below are derived on paper; Luna owns replay and review.

## 1. A stronger control than the cubic torus-open source

Kulikov constructed a smooth rational simply connected surface X_K with an
unramified degree-three map to A2. Adjamagbo proves for this construction that
X_K is affine and factorial and its invertible regular functions are constants.
Since source and target are smooth of the same dimension over C, the map is
etale. These are classical inputs, not a polynomial Keller counterexample:
the source is not A2.

Primary source inspected: K. Adjamagbo, arXiv:1210.5281v1, section 'Kulikov
surfaces and morphisms', Theorems1/2. The unramified construction and simple
connectivity there are explicitly attributed to V. Kulikov, Generalised and
local Jacobian problems, Russian Acad. Sci. Izv. Math.41(2) (1993),351--365.
That older proof was not independently reconstructed in this run.
https://arxiv.org/html/1210.5281

Thus the conjunction

    rational smooth affine source + factorial + only constant units
    + simply connected + etale generically finite map to A2

does NOT recover the polynomial plane. This source passes SG05's filled-
fundamental-group test; adding units and divisor classes does not make that
test sufficient. It is not asserted to pass every other repository condition,
including polynomial parametrization of the nonproper curve or trace moments.

The next discrepancy is on the very same global source:

    dim_C H^2_dR(X_K)=3, whereas H^2_dR(A2)=0.            (1)

We derive both this dimension and explicit independent regular two-forms.

## 2. Exact boundary calculation

The construction uses Z=Bl_p(P2), where p is the ordinary node of an
irreducible cubic R. A generic smooth conic C passes through p transversely
to both branches of R. The source is

    X_K=Z minus (R_tilde union C_tilde).

Write H for the line class and E for the exceptional class. Then

    [R_tilde]=3H-2E, [C_tilde]=2H-E,
    R_tilde^2=5, C_tilde^2=3, R_tilde.C_tilde=4.          (2)

Here H^2=1, H.E=0, E^2=-1. Bezout gives six intersections before blowing
up; the two transverse node branches consume multiplicity2 at p. Four
transverse distinct intersections remain for the generic conic. Both strict
transforms are P1. Their SNC union B_inf has two vertices and FOUR distinct
edges. The exceptional curve E is not an additional deleted component.

Consequently

    chi(Z)=4, chi(B_inf)=2+2-4=0, chi(X_K)=4,
    dim H^1(B_inf;C)=4-2+1=3.                         (3)

The class matrix of the two boundary components in H,E has determinant1
up to sign; their intersection matrix [[5,4],[4,3]] has determinant-1.
Thus H^2(Z;C)->H^2(B_inf;C) is an isomorphism. With H^1(Z;C)=0, the pair
exact sequence gives

    H^2(Z,B_inf;C) ~= H^1(B_inf;C) ~= C^3.             (4)

Excision identifies this with compactly supported H^2(X_K), whose dual is
ordinary H^2(X_K) by Poincare duality for the smooth real four-manifold.
Algebraic de Rham comparison proves (1). No target graph has been substituted
for this FULL source boundary.

## 3. Explicit three-dimensional basis, without solving the intersection points

Use homogeneous coordinates X1,X2,X3 and p=(1:1:1). Let r be the homogeneous
cubic equation of R, and let q be the chosen generic conic equation of C.
Define the standard homogeneous two-form

    Omega = X1 dX2 wedge dX3 - X2 dX1 wedge dX3
            + X3 dX1 wedge dX2.

Let ell_1=X1-X3, ell_2=X2-X3 and take

    h_1=ell_1^2, h_2=ell_1*ell_2, h_3=ell_2^2,
    beta_i=h_i*Omega/(r*q).                          (5)

The homogeneous degrees 2+3=3+2 make these rational two-forms on P2. Their
only possible divisorial poles are R and C. At the exceptional divisor of
the blowup, the numerator h_i has order2, Omega acquires order1, and r*q
has order3. Hence their pullbacks have order0 or higher on E. Since Z is
smooth, absence of poles at every retained prime implies they are regular
on X_K. No local fraction is being silently made a source section.

At each of the four transverse points z_j of R_tilde intersect C_tilde,
a small two-torus linking both local branches lies in X_K. In affine
coordinates its period is, up to the common nonzero normalization,

    Res_(R,C),z_j beta_h = h(z_j)/J(r,q)(z_j),       (6)

where h is a linear combination of the h_i and the affine volume-unit factor
is retained when charts change. Only nonvanishing and linear independence are
used, so no numerical choice of root or chart is needed.

If all four residues vanish, h vanishes at all four points. But h has a double
zero at p, so I_p(R,{h=0})>=2*2=4. Four further zeros contribute at least4.
Since R is irreducible of degree3 and a nonzero h has degree2, they have no
common component; Bezout allows total intersection only6. The inequality
8<=6 is impossible. Hence h=0.

Thus the period map is injective on the three-dimensional space spanned by
h_1,h_2,h_3. An exact regular two-form has zero integral over each closed
torus by Stokes. Therefore the classes of beta_1,beta_2,beta_3 are linearly
independent. By (1) they are a BASIS of H^2_dR(X_K).

This is a degree-uniform statement for every generic conic in the specified
construction, including all coefficients satisfying the stated transversality.
It does not require four explicit algebraic intersection coordinates. Those
can be supplied by Luna for a rational control instance if useful.

## 4. Explicit source coefficients of the etale volume form

The construction uses the quadratic net

    Q_i=3X_i^2-X1*X2-X1*X3-X2*X3, i=1,2,3.

The chosen q is a generic linear combination of this net. Choose q_1,q_2
completing it to a basis, and put U=q_1/q, V=q_2/q. These are regular target
coordinates on X_K. The homogeneous Jacobian formula gives

    omega=dU wedge dV=lambda*r*Omega/q^3,
    lambda in C*.                                    (7)

Indeed the homogeneous Jacobian is a nonzero cubic whose divisor is the
ramification cubic R; changes of basis in the quadratic net multiply it by
a nonzero scalar. The constant Euler factor in the projective formula is
absorbed in lambda. This is a separate algebraic identity for independent
replay; its nonvanishing follows from the generically finite construction.

Define homogeneous degree-zero rational functions

    b_i=h_i*q^2/r^2.                                  (8)

They are regular on X_K: away from E only the deleted R can cause a pole;
along E their orders are at least 2+2-4=0. Then

    b_i*omega=lambda*beta_i.                          (9)

Thus (8) are explicit regular source coefficients whose weighted etale
volume forms represent three independent nonzero classes. They are not
polynomials in the target coordinates for a direct cohomological reason: if
b_i=F(U,V) with F in C[U,V], choose G in C[U,V] with partial_U G=F. Then

    b_i*omega=d(G(U,V) dV),

so (9) would make beta_i exact, contradicting the certified nonzero period
class above. They ARE honest global regular functions of the affine coordinate
ring, with every denominator accounted for geometrically.

For B_K=Gamma(X_K,O), etaleness supplies lifted commuting derivations D_U,D_V.
The de Rham complex gives

    H^2_dR(X_K)=B_K/(D_U B_K+D_V B_K)*omega,            (10)

and the classes of b_i form a basis of this three-dimensional vector-space
quotient. The denominator is a sum of LINEAR IMAGES, not an asserted ideal.
For the polynomial plane source the same quotient is zero.

The unweighted volume form omega is exact: omega=d(U dV). Every polynomial
target multiple is exact by integration in a target coordinate. Therefore
checking only omega, or only coefficients in the target subring, misses the
actual obstruction (8)--(10).

A further boundary remains: field trace can kill a nonzero source class.
No claim is made that Tr(b_i) necessarily produces a nonzero class on the
target complement. The actual trace map on these supplied functions is now
a concrete next task, not an assumed injection. Full source exactness and
scalar trace exactness are different tests.

## 5. General full-boundary interface, not a new graph-only closer

For X=Z minus B_inf with Z smooth projective rational and B_inf a connected
SNC union of rational curves, if H^2(Z;C)->H^2(B_inf;C) is an isomorphism,
the same pair sequence and duality give

    dim H^2(X;C)=beta_1(dual MULTIGRAPH of B_inf).      (11)

Keep every intersection edge. Without the class-map hypothesis its kernel
also contributes; positive genera of components contribute H1 as well.
Use the actual exact sequence instead of (11) when these hypotheses fail.

An actual A2 source has vanishing H^2, so its full source boundary cannot
contribute such a cycle. This is classical boundary topology, related to
older tree controls, not a new universal theorem. The NEW missing implication
is a source-faithful map from SG04's required finite TARGET identification
cycle and the actual cover/retained labels to a nonzero class in this SOURCE
sequence or in H_fill. Those two graphs are not the same object.

## 6. If filling and H2 both vanish, infinity still matters

Acyclicity alone is not a source-coordinate certificate. Ramanujam's classical
contractible affine surface is a separate control against this inference;
its topology at infinity is nontrivial. No etale map from that surface to A2
is asserted here. Its role differs from the degree-three Kulikov example.

For a supplied algebraic SNC completion, the boundary of a regular
neighborhood of its FULL divisor is a three-manifold describing the end.
A certified nontrivial group quotient of that actual end excludes A2, whose
end is S3. A graph without its source-faithful completion, normal bundles,
all intersections and end identification is not such a certificate. The
finite nonproper divisor alone is not the source boundary at infinity.
This uses the multi-boundary replacement from SG03, not its impossible sole-E
adapter. It supplies no universal nontrivial end group for Keller maps.

## 7. Refined Luna tasks: no representative rediscovery

SC-1 IMPORT/REVIEW: verify the Kulikov source and generic conic with its four
post-blowup intersections. Retain attribution of simple connectivity and the
unramified map to the 1993 input; the older proof has not been re-audited here.
SC-2 REVIEW: reconstruct (2)--(11), the compact-support duality, regularity
along E, and the Bezout proof of independent periods. Confirm the affine-
chart units and the homogeneous Jacobian factor in (7).
SC-3 CAS: replay one exact generic q instance and the supplied b_i, using
ideal/saturation certificates for the required transversality. Do not search
anew for de Rham representatives: (5)/(8) supply them. Then compute the actual
field traces of b_i and determine which classes survive; retain all target
poles and original section provenance. Reuse existing trace machinery.
SC-4 DISCOVER: force an analogous source H2 class from the actual global
cycle/transport data after SG05 filling. Name the source correspondence;
a target graph cycle alone is insufficient.
SC-5 GEOMETRY: for a survivor passing units, H_fill and H2, retain full end
topology or a genuine polynomial-coordinate identification as a further test.
Finite tests passing do not assert source=A2.

This is a stronger negative control and explicit source-cohomology interface,
not an unrestricted proof. Degree3 is a special calibration; no general
source is excluded merely because this example fails.
Primary source: https://arxiv.org/html/1210.5281 , construction and Theorem1.
The explicit forms and independent-period proof are author deductions from
that supplied geometry, with no claim of historical novelty or CAS execution.
