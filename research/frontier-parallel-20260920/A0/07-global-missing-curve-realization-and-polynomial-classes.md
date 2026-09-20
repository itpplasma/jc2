# A0-07 — Global missing-curve realization and actual polynomial classes

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Authoring route: GPT-6 Astra Pro. Historical novelty: **NOVELTY-UNRESOLVED**.

Dependencies: A0-04 at `960c4d094956e18c360c61300573358e44c906f0`
(blob `402becf8c1033b6ed7dc973e8c8abe028646f79b`) and A0-05 at
`908065200c8538b6d6b0d982cc788abec1c13b43`
(blob `0954137b93ac97a10e0fbbeea3e150189cbe543b`). A0-04's scoped local
review is recorded by main's PLAN/ledger; A0-05 and the new global argument
are author proofs, not independently reviewed premises.

Main was refreshed through `64d33aaa40b2cec1c32ce92a9f84aa428a031df7`,
`7d94bfdceac039dd85b029c986a94c402009bbec`, and pre-write
`1301534c0c05c21ef4069a14b618a2baed319dfa`. The compared changes add other
lane packets and revise routing instructions; the revised AGENTS/workflow and
A0 PLAN slice were read. None changes A0-04/05. Only this A0 scope is written.

## 0. Exact advance, not a claim of annihilation

A0-04 produced a normal residue sector, not a global closed class. A0-05
removed point-supported ambiguity but required an actual algebraic
identification on a common open set before its extension theorem could be
used. This packet supplies that identification from the ORIGINAL missing
curves, proves the extension through EVERY finite exceptional point, and
computes the resulting global cohomology. No smooth-node, nonresonance,
ramified-only or one-boundary hypothesis is added.

The output is one genuinely nonzero cohomology class made from ORIGINAL
polynomials for each actual missing component. The classes live in the
trace-zero differential hull, not in the top cohomology of the whole affine
plane. We do not manufacture the missing annihilation by identifying these
two complexes. No top-level red parent is declared closed.

## 1. Fixed source and quantified theorem

For every P,Q in B=C[x,y] with J(P,Q)=1, use

    A=C[P,Q]=C[U,V], K=Frac(A), L=Frac(B),
    Cbar=integral closure of A in L,
    X=Spec(Cbar), Y=Spec(A), U_source=Spec(B) open in X,
    H=D_A Cbar,
    Hsat={b in B : b belongs to H_(h) at every target height-one h},
    M=B/Hsat, Hsat_0=ker(Tr|Hsat).

These are the actual objects of A0-04/05. In particular M is a D_A-module,
NOT a B-module. Hsat is an intersection INSIDE B, not an assumed coherent
O_Y-reflexive hull. It is holonomic as a D_A-module by the checked source
holonomicity input in A0-05; finite generation over A is not asserted.

Let E_1,...,E_s be ALL codimension-one irreducible components of X minus
U_source. Let Etilde_j be their normalizations and

    phi_j:Etilde_j -> E_j -> X -> Y.

Each Etilde_j is a smooth connected affine complex curve, and phi_j is a
finite map onto its actual target image D_j. Several E_j can have the same
D_j. They are never merged. Isolated omitted points, if one allows them in
an abstract factorization, are not counted as curves; Hsat removes only the
point-supported ambiguity in M. The source proof does not infer a curve
from an arbitrary omitted point.

Use left D-modules. The symbol (phi_j)_+ denotes algebraic differential-module
direct image, NOT ordinary pushforward of O-modules.

**Theorem MC (complete source-faithful realization).** There is an isomorphism
of holonomic D_Y-modules

    M ~= direct_sum_(j=1)^s (phi_j)_+ O_(Etilde_j).               (MC1)

The right side is concentrated in differential-module degree zero and is
regular holonomic. Thus regularity of M is a CONCLUSION of the isomorphism;
we do not assume it to apply a Riemann--Hilbert equivalence to M in advance.

Using UNshifted global de Rham complexes, with target degrees 0,1,2,

    H^q_dR(M) ~= direct_sum_j H^(q-1)_dR(Etilde_j).              (MC2)

Consequently every Etilde_j is A^1, and

    H^1_dR(M)=C^s, H^2_dR(M)=0,
    H^2_dR(Hsat_0)=C^s.                                       (MC3)

The A^1 conclusion is a rederivation of a classical missing-boundary
restriction, not a novelty claim and not a statement about the genus of a
P-fiber. Infinity of Etilde_j is INCLUDED in the proof.

**Theorem PC (original polynomial representatives).** For each j there exist
actual a_j,b_j,c_j in C[x,y] with

    c_j=D_U(b_j)-D_V(a_j) in Hsat_0,                            (PC1)

such that the classes [c_j] form a basis of

    Hsat_0/(D_U Hsat_0+D_V Hsat_0).                             (PC2)

Each [c_j] is nonzero. Their definition uses the constant section 1 on the
ONE actual Etilde_j, not an independently chosen formal branch. Representatives
are nonunique but their classes, after fixing the residue normalization of
(MC1), are well defined. No degree bound or computed coefficients for an
unspecified Keller pair are asserted.

An M1 pole identifies at least one actual missing component. The theorem
produces a global polynomial class on that component. It does NOT assert that
the particular normal representative h^(k-1)b from A0-04 is itself closed
for the full two-variable differential: its tangential residue can vary.
The constant component section is the precise global replacement.

## 2. The finite curve maps are supplied by the source

A0-05 proves X finite over Y and identifies the canonical original open
immersion. The closed curve E_j is finite over its image by restriction.
Its normalization is finite because it is an affine complex algebraic curve;
being a normal curve over C, it is smooth. Composition gives the finite
phi_j. This verifies properness of phi_j without asserting that U_source->Y
is proper. The two maps must not be confused.

Write h_i for a global irreducible polynomial equation of each DISTINCT
D_i. Remove a finite subset Z from Y containing: all intersections and
singularities of these D_i; all branch values of Etilde_j->D_i after restricting
to smooth curves; and the additional finite singular loci of the holonomic
modules used below. Put W=Y minus Z. Each D_i intersect W is smooth and
closed in W, and every relevant Etilde_j restricts to a finite etale cover
of it. It is legitimate to remove these points only temporarily: Section 5
proves the extension over all of Z, not a generic-only theorem.

For a generic point of D_i, set k=C(D_i) and k_j=C(E_j) for all j above it.
The residue degrees are [k_j:k]=f_j. A0-04's NORMAL residue module has rank
sum_j f_j, not sum_j e_j f_j. Its tangent connection is the uniquely extended
derivation on the ACTUAL finite separable fields k_j. The next section
constructs the needed algebraic identification rather than substituting
an anonymous vector space of that dimension.

## 3. Algebraic generic identification: no formal-gauge shortcut

### 3.1 Normal socle and the tangent differential module

On an etale target coordinate patch (h_i,v), choose normal xi and tangent eta
with xi(h_i)=1,xi(v)=0,eta(h_i)=0,eta(v)=1, as in A0-04. Since M is supported
on the curve on this patch, h_i acts locally nilpotently. Its normal socle is

    V_i=ker(h_i:M->M).

It carries O_(D_i) multiplication and the tangent derivative eta. The normal
coordinate h_i trivializes the normal-density factor in this left-D-module
convention. The SAME h_i is used in the curve direct image below; it is not
silently changed on one side of the comparison.

For completeness, the standard normal decomposition is elementary. If
h_i^(N+1)m=0, set w_N=(-1)^N h_i^N m/N!. Then h_i w_N=0 and subtracting
xi^N w_N decreases the nilpotence order. Induction gives

    m=sum_(r=0)^N xi^r w_r, h_i w_r=0.

Applying the highest possible power of h_i proves uniqueness, because

    h_i xi^r w=-r xi^(r-1)w for h_i w=0.

The eta action commutes with xi. Multiplication by any local target function
on xi^r w is determined by the finite commutator expansion and the restrictions
of its xi-derivatives to h_i=0. Thus an O_(D_i)-linear, eta-compatible map on
the socles extends uniquely to a D-module map. This is the codimension-one
local proof of the closed-embedding equivalence being used, and fixes the
left/right and normal-density conventions.

### 3.2 Why A0-04 determines an ALGEBRAIC connection on this socle

Complete the target DVR at h_i as in A0-04. The field k has its coefficient
embedding algebraic over C(v); xi kills that field and eta extends d/dv.
The actual completed source factors and their tame presentations show

    V_i tensor_(O_D) k ~= direct_sum_(j above D_i) k_j,          (3.1)

with eta the unique extended derivative. On a split factor h_i=t^e, a vector
in this socle is represented by c/h_i in the ordinary sector. The normalized
trace of the totally ramified extension projects onto that sector; the
unnormalized scalar field trace later carries the factor e.

This is not descent of an arbitrary formal trivialization. The kernel of
h_i is annihilated by h_i, and target completion is the identity on such
modules because R/(h_i)=Rhat/(h_i)=k. After a finite coefficient extension,
the ordinary-sector calculation is Galois compatible; its unsplit coefficients
are exactly the residue fields k_j. The k-linear identification and its eta
action therefore already concern the actual generic socle, not a space over
k((h_i)) containing unknown formal gauge functions.

For a finite separable field extension, a derivation has a unique extension:
for a primitive element rho with separable equation f(rho)=0 it is

    eta(rho)=-eta(f)(rho)/f'(rho).

Thus (3.1) gives the entire rational connection matrix in a k-basis, including
its algebraic dependence on v. It is stronger than a ramification-index list
or a complex formal dimension count.

### 3.3 Spreading out on the same curves

Holonomicity implies that, away from finitely many points of a smooth support
curve, its socle is an O-coherent finite-rank connection. One can see this by
choosing a basis at the function field and clearing the finitely many
coefficient and connection denominators; any remaining kernel/cokernel has
zero generic rank and is supported at finitely many points. Shrink W by these
points on BOTH sides. A rational connection isomorphism and its inverse have
only finitely many denominators, so (3.1) becomes an algebraic connection
isomorphism on D_i intersect W.

But the direct sum in (3.1) is precisely the connection of the finite etale
maps Etilde_j intersect phi_j^-1(W) -> D_i intersect W. Their usual finite
pushforward O-module has coefficients k_j at the generic point and the SAME
unique eta extension. The normal decomposition in 3.1 therefore gives

    M|W ~= direct_sum_j ((phi_j)_+ O_(Etilde_j))|W.              (3.2)

This constructs the algebraic common-open identification required by A0-05.
The possible removed points, poles of a chosen basis, and curve-map critical
values are not discarded from the final result.

## 4. The finite-curve direct image has no point submodule or quotient

Set N_j=(phi_j)_+ O_(Etilde_j). We use the standard regular-holonomic direct
image/de Rham correspondence only for this geometric object. O_(Etilde_j)
is the regular trivial connection, and phi_j is finite and hence proper.
With DIMENSION-SHIFTED de Rham conventions,

    DR_Y(N_j)=R(phi_j)_* C_(Etilde_j)[1].                        (4.1)

Let p be any finite target point, including a cusp, tangency, singular image
value, or a value with several normalization preimages. Proper base change
and the finite fiber give

    i_p^* R(phi_j)_* C_(Etilde_j)[1]
       = direct_sum_(q in phi_j^-1(p)) C[1].                    (4.2)

This has cohomology only in degree -1. The smooth complex curve is an
oriented real surface. Local cohomology with support in a point is C in
real degree two, so proper base change with supports gives

    i_p^! R(phi_j)_* C_(Etilde_j)[1]
       = direct_sum_(q in phi_j^-1(p)) C[-1].                   (4.3)

This has cohomology only in degree +1. Away from the finite exceptional
values the complex is a local system shifted by one on a smooth curve.
Equations (4.2)-(4.3) establish the perverse support and cosupport conditions
also at the exceptional points. Therefore (4.1) corresponds to a single
regular holonomic module, not a complex with unstated higher D-cohomology.

For a point object C_p, adjunction gives no morphism from C_p to (4.1),
because the degree-zero part of (4.3) vanishes, and no morphism from (4.1)
to C_p, because the degree-zero part of (4.2) vanishes. In the regular
holonomic category this says N_j has no nonzero point-supported submodule
and no nonzero point-supported quotient. Any such nonzero module would
contain or map onto a simple point module. The same assertion holds for
the finite direct sum N=direct_sum_j N_j.

The argument counts every point in the finite fiber; ramification indices
do not multiply a constant sheaf's stalk. It requires neither smoothness of
the image D_j nor injectivity of phi_j, and uses no theorem asserting that
all missing curves are already A^1.

## 5. Extend across ALL finite exceptional points

A0-05 proves that M has no point-supported submodules or quotients. Section 4
proves the same property for N. Section 3 supplies an actual algebraic
isomorphism M|W=N|W, not just abstract matching local ranks.

Both M and N inject into the sheaf direct image of that common restriction:
a restriction kernel would be a point-supported submodule. In that common
ambient module form their intersection. The quotient of M by the intersection
and the quotient of N by the intersection restrict to zero on W. They are
holonomic subquotients and hence are supported on the finite set Z. The
no-point-quotient property makes both zero. Thus M=N, proving (MC1).

This is an algebraic extension argument; no analytic section is declared
polynomial. Regularity of M now follows from its identification with N.
The proof did not apply a faithful Riemann--Hilbert equivalence to an
unproved regular M. This order matters: an irregular exponential connection
can be analytically trivial without being algebraically trivial.

## 6. Global cohomology, including infinity

For a left module on a variety of dimension d, the direct image to a point
is its de Rham complex shifted by d. Composition of algebraic D-module
direct images therefore gives, after returning to our UNshifted convention,

    H^q_dR,Y((phi_j)_+ O_(Etilde_j))
       = H^(q-1)_dR(Etilde_j).

Equivalently this follows from (4.1) with the target's shift by two and the
curve's shift by one. This proves (MC2). Since Y is affine, the left side is
the cohomology of the actual global Koszul complex on the A-module M; no
sheaf-to-global omission occurs.

A0-05 gives H^2_dR(M)=0. Equation (MC2) thus makes H^1_dR(Etilde_j)=0 for
every j. Let the smooth projective completion of Etilde_j have genus g_j and
let s_j be the number of omitted points. The curve is affine and has positive
dimension, so s_j>=1, and

    dim H^1_dR(Etilde_j)=2g_j+s_j-1.

This includes ALL of its points at infinity. Vanishing forces g_j=0,s_j=1,
so Etilde_j is A^1 over C. This is the promised classical boundary restriction
rederived from the complete module. It does not erase finite singularities
of E_j or D_j, and does not replace a P-fiber by Etilde_j.

Each Etilde_j is connected, hence H^0_dR(Etilde_j)=C. Thus H^1_dR(M)=C^s.
A0-05's SAME-SOURCE long exact sequence gives

    H^1_dR(M) ~= H^2_dR(Hsat),

and its normalized trace splitting Hsat=A direct_sum Hsat_0 identifies the
last space with H^2_dR(Hsat_0). This proves (MC3), not an annihilation.

## 7. Construct global classes from ORIGINAL polynomials

Fix the residue normalization in (3.1): the ordinary sector c/h_i is mapped
to c, with the same defining h_i on both sides. The constant 1 in
H^0_dR(Etilde_j) determines a nonzero class e_j in H^1_dR(M) by (MC1)-(MC2).
These s classes form a basis. This supplies global nonvanishing before any
polynomial primitive is chosen.

Because M=B/Hsat on affine Y, represent e_j by a pair (abar_j,bbar_j) in
M direct_sum M with

    D_U bbar_j-D_V abar_j=0.

Choose lifts a_j,b_j in the ONE original polynomial ring B. Then

    c_j=D_U b_j-D_V a_j in Hsat.

Its H^2(Hsat) class is the connecting image of e_j, so is nonzero. Different
lifts alter it by a derivative of an element of Hsat; changing a closed
representative of e_j by a coboundary also leaves this connecting class
unchanged. This proves independence of choices at the cohomology level.

To make a trace-zero representative, write t_j(U,V)=Tr(c_j) in A and take

    q_j(U,V)=(1/mu) int t_j(U,V) dU in A.

Replace b_j by b_j-q_j. This does not change its class in M since A subset
Hsat, and replaces c_j by c_j-D_U q_j with trace zero. All operations are
polynomial on the original source. The trace splitting shows that these
classes form a basis in (PC2), proving the theorem.

The conclusion is a quantified existence theorem for a hypothetical source,
not computed coefficients for a source that was never supplied. Every class
has a finite polynomial representative, but no uniform degree bound or
algorithmic reconstruction complexity has been proved here.

## 8. What the result excludes, and what it does not

The former gap 'a normal branch sector need not extend through finite singular
values to an actual global source module' is removed for this construction.
So is global nonvanishing: there is one nonzero source-polynomial class for
every actual missing component, even if several map to the same target curve.
This is not the scalar-trace-per-target-component construction of the C0 lane;
no C0 theorem is imported, and missing components have not been merged by trace.

A selected normal M1 residue need not be horizontally constant. It is wrong
to label h^(k-1)b itself a global H^1 class without checking the tangent
differential. Our construction instead uses the constant section of the
actual missing-curve connection selected by that pole. Its connecting class
is nonzero and global by Sections 6-7.

It is equally wrong to use H^2_dR(B)=0 to kill [c_j]. Polynomial exactness
supplies a primitive in B, and (PC1) already displays one. What is impossible,
conditional on the missing component, is a primitive inside Hsat_0:

    c_j != D_U u+D_V v for every u,v in Hsat_0.

The independent Keller argument that would force such a restricted primitive
has NOT been proved. Formula (MC3) exposes the remaining obstruction exactly;
it does not establish that its right side must vanish independently.
The same applies to the unsupported claim Hsat_0 has zero top cohomology.
A0-06 rules out weakening this demand to exactness of all target-multiplied
volumes. No A0/C0/E top-level parent is removed by a false identification
of the source and submodule de Rham complexes.

## 9. Controls and finite Luna reconstruction tasks

1. Automorphisms: there are no missing curves, Cbar=B, Hsat=B, M=0, and all
   formulas have s=0. No empty mu=1 trace range supplies a class.
2. Normal tame factor h=t^e: the M factor remains F/O for EVERY e>=1. The
   number of actual curve connections is f, not ef. Test e=1,2,5 and a
   residue extension of degree two. No unramified missing class disappears.
3. Finite curve z->z^r mapping onto a smooth target line: its generic
   connection has rank r, but its full global H^1 on the target D-module is
   one dimensional, because the source curve is connected. This distinguishes
   generic residue degree from number of global components.
4. A nodal normalization z->(z^2-1,z(z^2-1)) and a cusp z->(z^2,z^3): at a
   node the finite fiber can have two points, at the cusp only one. Equations
   (4.2)-(4.3), not an ordinary-node shortcut, still exclude a point
   submodule/quotient. These are finite-curve module controls, not Keller maps.
5. The abstract module (C[h,h^-1]/C[h]) tensor C[v] has a nonzero normal
   residue, H^1=C and H^2=0. It is compatible with (MC2); a vanishing H^2
   is not evidence that the module or its H^1 is zero.
6. F_m and A0-06 are polynomial NON-Keller controls. They have actual missing
   curves but lack the global polynomial inverse-Jacobian action. The proof
   of (MC3) and the polynomial codifferent adapter must not be applied to
   their B as though J were a unit. The localized exact-Keller example has
   additional inverse generators and a different whole-source de Rham complex.

Fresh Luna obligations:
MC-L1 reconstruct (3.1) as a k-linear TANGENTIAL connection on ker(h), using
R/h=Rhat/h and faithful residue-field descent, not a formal gauge assertion;
MC-L2 check the left-module normal-density trivialization and finite normal
commutator reconstruction in 3.1;
MC-L3 verify that the generic connection isomorphism and inverse spread after
removing only finitely many points of the actual curves;
MC-L4 check proper finite-curve pushforward, both stalk/costalk shifts, and
absence of point subobjects and quotients; retain all finite fiber points;
MC-L5 rebuild the algebraic intersection-extension argument, without assuming
regularity of M in advance;
MC-L6 verify both dimension shifts in (MC2), all infinity terms, and the
source-derived LES of A0-05;
PC-L1 construct the connecting classes from actual polynomial lifts and check
the trace-zero correction and choice independence;
PC-L2 reject any automatic annihilation claim or assertion that every given
normal M1 representative is globally closed.

No CAS, gate, Lean, independent model review or new execution receipt is
claimed. This packet is a full author proof at its quantified source scope.

## 10. Primary literature read and integration boundary

Christian Schnell, *Algebraic D-modules*, Stony Brook course notes (2019),
https://www.math.stonybrook.edu/~cschnell/pdf/notes/d-modules.pdf :
Theorem 13.12 and Lecture 14 (printed pp. 66-68); Proposition 17.8 and
Example 17.7 (p. 87); Theorem 24.8 and the following direct-image/duality
compatibilities (p. 122); Definition 24.10 and the perverse correspondence
(p. 123) were read. Printed pp. 67 and 122 were also rendered successfully;
two attempts to render p. 123 failed, but its parsed primary text was read.

Only smooth-variety closed-embedding equivalence, composition/de Rham direct
images, and the REGULAR-holonomic correspondence are imported. The printed
notation in Theorem 24.8 suppresses the regularity qualifier, but the paragraphs
immediately before and after explicitly require it; this packet does too.
These classical interfaces do not provide a Keller annihilator. The branch
connection, finite-point calculation and source-polynomial application are
proved above. Primary holonomicity of B was already pinned in A0-05; no
abstract-only finite-map paper is being used as a theorem.

Proposed child nodes, initially AUTHOR-PROOF:
A0_ACTUAL_MISSING_CURVE_DMODULE_REALIZATION and
A0_GLOBAL_POLYNOMIAL_BOUNDARY_CLASSES. They remove the named globalization
and nonvanishing dependencies for this mechanism, pending independent review.
R30_POSITIVE_BRANCH_TRACE_KELLER_GAP remains OPEN: the first missing step is
an INDEPENDENT restricted-primitive/annihilation theorem for (PC2).
Shared dashboards and literature files are not edited from this write scope.
