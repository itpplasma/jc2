# A stronger global survivor: after filling, test the weighted two-forms

19 September 2026. AUTHOR deductions with explicitly attributed classical
inputs; independent review pending. Inspected main at this continuation:
991863042c24378d9de9e970a09564f3ee22222e. This refines SG05, not a second
scheduler. No CAS, explicit de Rham representative computation, independent
review or full gate was executed. Luna owns those tasks.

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

Therefore the conjunction

    rational smooth affine source + factorial + only constant units
    + simply connected + etale generically finite map to A2

is NOT enough to recover the polynomial plane. In particular this source
passes SG05's filled-fundamental-group test. Do not turn that test into a
sufficiency claim, even after adding unit and divisor-class checks.

The useful next discrepancy can be computed from the very same global source:

    dim_C H^2_dR(X_K)=3, whereas H^2_dR(A2)=0.            (1)

We supply a short derivation, rather than treating the literature's
nonisomorphism assertion as the desired obstruction.

## 2. Exact boundary calculation for the Kulikov source

The construction uses Z=Bl_p(P2), where p is the ordinary node of an
irreducible cubic R. A generic smooth conic C passes through p transversely
to both branches of R. The source is

    X_K=Z minus (R_tilde union C_tilde).

Write H for the line class and E for the exceptional class. The two boundary
classes and their intersections are

    [R_tilde]=3H-2E,  [C_tilde]=2H-E,
    R_tilde^2=5, C_tilde^2=3, R_tilde.C_tilde=4.          (2)

Indeed H^2=1, H.E=0, E^2=-1; Bezout gives 6 intersections before the blowup,
and the two transverse node branches consume multiplicity2 at p. After
blowing up, four transverse distinct intersections remain for the generic
conic. Both strict transforms are P1, and their union B_inf is a simple-
normal-crossing divisor with two vertices and FOUR distinct edges.
The exceptional curve E itself is not an additional deleted component.

Thus

    chi(Z)=4,
    chi(B_inf)=2+2-4=0,
    chi(X_K)=4,
    dim H^1(B_inf;C)=4-2+1=3.                         (3)

The class matrix of R_tilde,C_tilde in the basis H,E has determinant1 up to
sign. Equivalently their intersection matrix is [[5,4],[4,3]], determinant
-1. Hence the restriction map

    H^2(Z;C) -> H^2(B_inf;C)

is an isomorphism. Since H^1(Z;C)=0, the cohomology sequence of the pair gives

    H^2(Z,B_inf;C) ~= H^1(B_inf;C) ~= C^3.             (4)

Excision identifies the relative group with compactly supported H^2(X_K).
Poincare duality for the smooth real four-manifold X_K identifies its dual
with ordinary H^2(X_K). This proves b2=3. Algebraic de Rham comparison gives
(1). The argument uses the FULL source boundary, not just the ramification
curve or the target nonproper curve.

This derivation is numerical-free exact intersection/topology reasoning;
no checker output is claimed. A regression could verify (2)--(4), but cannot
replace the imported source construction and its open-set identification.

## 3. Precisely what the etale algebra forgets

Let B_K=Gamma(X_K,O), and let U,V denote the two target coordinates pulled
back along the Kulikov map. Etaleness gives

    Omega^1_(B_K/C)=B_K dU direct_sum B_K dV,
    Omega^2_(B_K/C)=B_K omega, omega=dU wedge dV.

Let D_U,D_V be the lifted commuting derivations. The two-term end of the
algebraic de Rham complex gives the vector-space quotient

    H^2_dR(X_K)
      ~= B_K/(D_U B_K + D_V B_K) * omega,
    dim_C B_K/(D_U B_K+D_V B_K)=3.                    (5)

The denominator is a SUM OF LINEAR IMAGES, not claimed to be an ideal.
For the actual polynomial source B=C[x,y], the same quotient is zero by
polynomial two-form exactness. This is a same-object obstruction after unit,
factoriality and pi1 checks have already passed.

Notice that omega ITSELF is exact: omega=d(U dV). Every polynomial target
multiple of omega is exact as well, by integration in a target coordinate.
Thus it is essential to use source coefficients b in B_K outside the target
subring; checking just the constant volume form cannot detect (5).

No particular b representing a nonzero class in (5) is supplied here. Its
existence follows from the computed dimension. Constructing explicit regular
source representatives and period/dual certificates is a small, meaningful
Luna task. The source ring and every pole divisor of those representatives
must be retained; a local rational expression is not automatically in B_K.

A further warning: field trace can kill a nonzero source cohomology class.
This packet does NOT say the three classes necessarily remain nonzero after
trace to the target complement. If one wants to use the existing scalar
trace-module obstruction, the trace map on these particular classes must be
computed or proved. The full source de Rham condition is stronger information
than a scalar trace test by itself.

## 4. General completion interface, not a new graph-only closer

Let X=Z minus B_inf where Z is a smooth projective rational surface and B_inf
is a connected SNC union of rational curves. If its component classes give
an isomorphism H^2(Z;C)->H^2(B_inf;C), the same relative sequence and duality
show

    dim H^2(X;C)=beta_1(dual multigraph of B_inf).     (6)

Every transverse intersection supplies an edge. Retain multiple edges; a
pair of curves meeting four times is not a two-vertex tree. Without the
class-map hypothesis, its kernel contributes additional relative H2, and
(6) must be replaced by the actual exact sequence. Positive genus of boundary
components adds H1 terms and must not be suppressed.

For a genuine A2 source, any source-faithful SNC completion must yield the
known vanishing source groups. In particular the complete boundary cannot
have a cycle contributing through (6). This is classical boundary topology,
already related to earlier repository tree controls. Its value is the exact
source-cohomology consumer, not a claim that an arbitrary target cycle forces
a source-boundary cycle.

The missing NEW theorem would connect SG04's REQUIRED finite TARGET
identification cycle, with all covering and retained-divisor labels, to a
nonzero class in the FULL source's relative sequence or in H_fill. Those
are different graphs in different spaces. Equating them would assume the
very gluing statement the programme still needs.

## 5. If both pi1 and H2 vanish, infinity still matters

Acyclicity alone is not a source-coordinate certificate. Ramanujam's classical
contractible affine surface is a separate control against this inference;
its nontrivial topology at infinity distinguishes it from A2. No etale map
from the Ramanujam surface to A2 is asserted here. Its role differs from the
actual degree-three Kulikov etale example.

For a supplied algebraic SNC completion, the boundary of a regular
neighborhood of the FULL divisor is a three-manifold describing the end.
A nontrivial fundamental-group quotient of that actual end excludes A2,
whose end is S3. A graph-only candidate without the source-faithful completion,
normal bundles, all intersections and the relevant end identification is not
such a certificate. One must not count the finite nonproper divisor alone
as the entire source boundary.

This replaces the impossible one-boundary finite-target adapter of SG03 with
checks on the genuine multi-boundary model. It does not claim a universal
nontrivial end group for every hypothetical Keller map.

## 6. Refined Luna tasks: use the strongest control that passes

SC-1 IMPORT/REVIEW: verify the Kulikov source, the precise generic conic and
all four post-blowup intersections. Keep the unramified/simple-connectivity
input attributed to Kulikov via the inspected paper; do not silently
upgrade this to an independent review of the 1993 proof.
SC-2 REVIEW: reconstruct (2)--(6), compact-support versus ordinary cohomology,
all boundary components and the class-map hypothesis.
SC-3 CAS: for this ONE supplied surface, construct regular representatives
of the three de Rham classes with exact non-exactness certificates. Check
whether the scalar trace kills them; do not assume either answer. Reuse
existing differential/trace tools rather than create another generic solver.
SC-4 DISCOVER: try to force an analogous source H2 class from the actual
cycle/transport data left after SG05 filling. A target graph cycle alone is
insufficient; name the source correspondence and its rank.
SC-5 GEOMETRY: if an actual candidate passes units, H_fill and H2, retain its
full end topology or polynomial-coordinate identification as a further test.
A finite test passing does not assert source=A2.

This is a strong negative control and a concrete source-cohomology interface,
not an unrestricted proof. Generic degree3 is already a very special class;
exclude no general source merely because this classical example fails.
Primary source: https://arxiv.org/html/1210.5281 , construction and Theorem1.
Classical topological tools are the pair exact sequence and four-dimensional
Poincare duality; the application and all scope boundaries are given above.
