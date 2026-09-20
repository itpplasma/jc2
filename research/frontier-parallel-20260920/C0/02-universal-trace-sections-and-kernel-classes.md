# C0: universal trace sections and canonical polynomial kernel classes

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Authoring route: GPT-6 Astra Pro. This is a written mathematical proof, not an independent review or a CAS/gate/Lean receipt.

Initial main: `f18ef30dd71a1b213d1c99669025e546682a2992`. Earlier C0 checkpoint: `dd8c97e6526291f5e6261933c8b870b37de99201`. Subsequent main reads: `87802390459787e3087105f937149e2b8cb41c16`, then pre-write `cc46c7fbacfe8883fdf34857dca2f3637542cc21`. The compared changes add other frontier packets and route-ledger entries; none changes the finite-normalization/source inputs below. The concurrent dicritical-terminality countercontrol 190 was read and is respected: no valence or preferred compactification is used here.

## 1. The actual source and the theorem

Let

    F=(P,Q):U=Spec(S)=A^2_C -> Y=Spec(R)=A^2_C,
    S=C[x,y], R=C[P,Q], J(P,Q)=kappa in C*,
    K=Frac(R), L=Frac(S), mu=[L:K].

Use the integral closure A of R in L, its finite map pi:X=Spec(A)->Y, the ORIGINAL open immersion U->X, the complete missing set E=X minus U, and its exact reduced image D. Let d in R be a reduced equation of D; set d=1 when D is empty. In target coordinates write R=C[U_target,V_target], abbreviated C[U,V] below, and

    D_R = R<partial_U,partial_V>,
    T = Tr_(L/K)(S) subset R[1/d].

T is the additive field-trace image. It is an R-submodule and a D_R-submodule, NOT an asserted subring. In particular, multiplication of two members of T is not automatically permitted inside T.

**Theorem U (universal same-source trace-section identity).**
For every such polynomial Keller map,

    T = R + D_R*(d_U/d) + D_R*(d_V/d).                    (U1)

Equivalently, T/R is the minimal intersection-homology D-module L(D,Y) inside R[1/d]/R. Thus every element of the displayed right side is the trace of a polynomial in the ONE ORIGINAL ring S. This is a global section existence statement, not merely a list of local necessary conditions. It includes every finite singularity of the complete D, with no ordinary-node or smooth-companion hypothesis.

**Theorem Q (all finite singular-point defects).**
For a finite point p of D, let r_p be the number of analytic branches of the COMPLETE reduced D at p. There is an isomorphism of regular holonomic D_R-modules

    R[1/d]/T ~= direct_sum_p delta_p^(r_p-1),             (U2)

where delta_p is the point module H^2_(m_p)(R). Only the finite singular points with r_p>1 contribute. The multiplicity space may be described using the dual of the branch-value space C^(r_p)/C; a choice of basis is not canonical. A singular unibranch cusp has no point summand, but is not being declared smooth. Tangencies and higher multibranch singularities are included; their intersection multiplicities are not determined by (U2).

**Theorem K (canonical actual polynomial kernel classes).**
Let d=d_1...d_r be the irreducible factorization, and let

    K0 = ker(Tr:S->T).

Use the lifted target derivations

    D_U=(Q_y partial_x-Q_x partial_y)/kappa,
    D_V=(-P_y partial_x+P_x partial_y)/kappa.

For each i there exist a_i,b_i in the ORIGINAL polynomial ring S with

    Tr(a_i)=d_(i,U)/d_i,   Tr(b_i)=d_(i,V)/d_i.

Put c_i=D_U(b_i)-D_V(a_i). Then c_i belongs to K0, its class does not depend on the choices of a_i,b_i, and

    K0/(D_U K0+D_V K0) ~= C^r,                           (U3)

with basis [c_1],...,[c_r]. This quotient is a vector-space quotient by derivative images, NOT a quotient by an ideal. No polynomial-degree bound or explicit reconstruction of the a_i,b_i is asserted for an unspecified F.

These theorems narrow C0 by supplying a universal original-source scalar-trace/section adapter. They do not prove C0 impossible. The exact next missing implication is stated in Section 9.

## 2. Classical input and its exact scope

The one substantial imported module-theoretic input is the Brylinski--Kashiwara minimal intersection-homology submodule of local cohomology and its fundamental-class generators.

Primary text checked: Tristan Torrelli, *Intersection Homology D-Module and Bernstein Polynomials Associated with a Complete Intersection*, Publ. RIMS 45 (2009), 645--660, DOI `10.2977/PRIMS/1241553132`; official PDF `https://ems.press/content/serial-article-files/41079?nt=1`; author preprint `arXiv:0709.1578v2`. Introduction, printed pp. 645--646, Theorem 1.1 and the immediately following displayed formula were read. Theorem 1.1 is explicitly attributed there to Barlet--Kashiwara. PDF rendering was attempted but returned a cache-miss error; the primary PDF's parsed text and displayed formula were available. No claim of a successful visual screenshot is made.

Specialized to a reduced curve d=0 in a smooth complex surface, the input says:

* L(D,Y) is the smallest D-module in H^1_D(O_Y) which agrees with that module generically along every component of D.
* Its local generators modulo regular functions are d_U/d and d_V/d.
* It is the intersection-complex module of D, componentwise the finite-normalization direct image of the constant rank-one module on the smooth normalization.

The source-independent statement is classical. The present application identifying it with Tr(S)/R is an author deduction, with novelty unresolved.

Torrelli formulates the local statement analytically. The algebraic adapter used here is the usual analytification of regular holonomic modules on a smooth complex algebraic surface. It preserves these explicit differential generators and exact sequences. Faithful flatness of the analytic local ring over the algebraic local ring detects the equality/inclusion of the algebraic submodules under discussion. Thus the algebraic module generated by the two displayed rational functions has precisely the stated analytic localizations. This adapter, as well as the classical minimality statement, is a named Luna obligation, not an implicit claim that arbitrary analytic primitives are algebraic.

For the curve calculation in Section 6 only normalization and the constant-sheaf exact sequence are needed after the intersection-complex correspondence. We keep the duality convention explicit: the covariant, dimension-shifted de Rham functor sends H^1_D(O_Y) to the Verdier dual of C_D[1], and sends L(D,Y) to IC_D. One must not interchange the covariant de Rham convention with the contravariant solution convention.

No Bernstein-root criterion, special monodromy theorem, or Path-E statement is imported.

## 3. Source-derived top-degree exactness

The lifted D_U,D_V preserve S, commute, and restrict to partial_U,partial_V on R. Separability of L/K makes field trace commute with these lifts. Hence T is a D_R-submodule. Also R is contained in T because Tr(r/mu)=r.

Every polynomial top form on A^2 is exact with a polynomial primitive: for b in S integrate kappa*b in x. Since

    dP wedge dQ = kappa dx wedge dy

and the inverse Jacobian has polynomial entries, a polynomial primitive can be written A dP+B dQ with A,B in S. Taking its exterior derivative gives

    b = D_U(B)-D_V(A).

Consequently

    S=D_U S+D_V S,
    T=partial_U T+partial_V T.                           (3.1)

The second equality follows by taking trace. In particular every D_R-module quotient M of T satisfies

    M/(partial_U M+partial_V M)=0.                       (3.2)

This is the source-derived global relation. It uses the WHOLE polynomial plane; an etale restriction obtained by deleting a divisor need not satisfy it.

## 4. Point-supported quotients cannot satisfy that relation

**Punctual lemma.** A nonzero D_R-module supported on a finite set of closed points has nonzero quotient by partial_U M+partial_V M.

Here is an elementary proof, avoiding any need to infer exactness from a formal slogan. Decompose M into its point-supported summands. For a summand at p translate coordinates to u=U-U(p), v=V-V(p). The endomorphisms u and v are locally nilpotent. This follows by applying the support condition to the cyclic R-module generated by any element; its support is the one point and a power of its maximal ideal annihilates it.

First decompose with respect to u. If w is killed by u, then

    u partial_u^n w = -n partial_u^(n-1) w.

For an arbitrary element m with u^(N+1)m=0, subtract

    partial_u^N * ((-1)^N u^N m/N!).

The remainder has smaller u-nilpotence order. Induction expresses m as a finite sum of partial_u^j w_j with u w_j=0. Applying the highest power of u proves uniqueness. The kernel of u is stable under v and partial_v, so the same argument for v yields

    M_p ~= C[partial_u,partial_v] tensor_C W_p,
    W_p = ker(u) intersect ker(v).

Under this isomorphism quotienting by the two derivative images gives W_p. A nonzero M_p has nonzero W_p by the same nilpotence argument. Summing over the finite point set proves the lemma.

Holonomicity ensures finite-dimensional multiplicity spaces in this application, but the nonvanishing argument itself does not require a bound on them.

Combining the lemma with (3.2), T has NO nonzero D_R-module quotient supported at finitely many points. This conclusion is not a statement about a monodromy group being abelian.

## 5. Complete same-map generic trace saturation and proof of U1

Fix the generic point of an irreducible component D_i of the ACTUAL missing image. Localize R at that height-one prime and complete the resulting DVR. Base change the ONE finite algebra A. It splits into all its complete DVR factors, with ramification and residue degrees e_j,f_j; their total generic degrees are e_j f_j.

Now base change the ORIGINAL open immersion Spec(S)->Spec(A). A retained factor stays its integral DVR; a missing factor becomes its whole fraction field. There is at least one missing factor over D_i, because D_i is in the exact image of E. For such a factor L_j over the completed target fraction field Khat,

    Tr_(L_j/Khat)(h/(e_j f_j))=h    for every h in Khat.

Therefore the trace image after completion is all of Khat. The product trace includes every factor; no branchwise maximum or absence of trace cancellation was assumed. Faithfully flat base change of the image shows that T/R agrees generically along D_i with R[1/d]/R. This also covers e_j=1 missing branches and f_j>1; removed and ramified are not synonyms.

Over Y minus D the map is finite etale and normalized trace is onto R. The trace is defined there by the finite algebra and extends as a rational function with poles only on D, which justifies T subset R[1/d].

By the minimality input in Section 2,

    L(D,Y) subset T/R.

Let T_min be its inverse image in R[1/d], namely

    T_min=R+D_R*(d_U/d)+D_R*(d_V/d).

The quotient T/T_min is supported at the finite singular set of D: at a smooth point of D the minimal module already equals the full local cohomology module. As a subquotient of the holonomic localization module it is holonomic. But it is also a quotient of T, so Section 4 forces it to be zero. Hence T=T_min, proving (U1).

The proof does not require smoothness of the finite normalizer at an endpoint. It does not require a compactification, a meromorphic lift, a chosen graph blowup, a Cartier missing divisor, or an extension of the codifferent. The only use of normalization is the actual generic trace saturation on the same source.

## 6. All singularities and the exact point cokernel

Let nu:tilde D->D be normalization, including every irreducible component. For a reduced complex curve there is an exact sequence of constructible sheaves

    0 -> C_D -> nu_* C_(tilde D)
      -> direct_sum_p C_p^(r_p-1) -> 0.                 (6.1)

At p the first map includes constants diagonally into the values on all r_p normalization branches. A unibranch singularity therefore contributes zero here, regardless of its analytic singularity. This is not a deletion of that point from the curve.

Shift (6.1) by one and take perverse cohomology. Equivalently, compute the cone supported on the finite point set. This gives

    0 -> direct_sum_p C_p^(r_p-1)
      -> C_D[1] -> IC_D -> 0

in the category of perverse sheaves. Finite normalization is small for curves, so its shifted constant sheaf is IC_D. Verdier duality reverses the arrows and gives

    0 -> IC_D -> D(C_D[1])
      -> direct_sum_p C_p^(r_p-1) -> 0.

Under the covariant de Rham convention stated in Section 2 this is precisely

    0 -> L(D,Y) -> R[1/d]/R
      -> direct_sum_p delta_p^(r_p-1) -> 0.

Together with (U1), it proves (U2). The module formula at an ordinary node is the earlier independently derived author checkpoint:

    T_completed = C[[u,v]][1/u]+C[[u,v]][1/v],
    quotient = H^2_(u,v)(C[[u,v]]).

Thus the new theorem extends packet 01 rather than replacing its mixed-principal-part control with a contrary claim.

## 7. Infinity-aware cohomology and proof of U3

Use UNshifted algebraic de Rham complexes in degrees 0,1,2 for D_R-modules. A point module delta_p then has only H^2=C. For the intersection-complex module of a normalized affine curve, H^k is H^(k-1) of that normalization.

The exact sequence 0->R->T->L(D,Y)->0 and the vanishing H^1_dR(Y)=H^2_dR(Y)=0 give

    H^1_dR(T)=C^r,
    H^2_dR(T)=direct_sum_i H^1_dR(tilde D_i).           (7.1)

For a smooth affine normalization whose projective completion has genus g_i and s_i omitted points, the dimension on the right is

    sum_i (2g_i+s_i-1).                                (7.2)

The omitted points are the COMPLETE infinity terms of that normalization. They have not been discarded or confused with a finite identification cycle. By (3.1) the left side H^2_dR(T) is zero. Therefore each g_i=0 and s_i=1. This recovers the classical A1-normalization restriction on the nonproper curve; it is not a novelty claim or a statement about the genus of a P-fiber.

The logarithmic forms lambda_i=d log(d_i) represent the componentwise generators of H^1_dR(T). One can verify this on a transverse disk at a smooth point of D_i: its residue is one there and zero on the other components. The minimal-module/fundamental-class formula puts both coefficients of each lambda_i in T, giving actual polynomial trace preimages a_i,b_i.

Since lambda_i is closed, c_i=D_U b_i-D_V a_i has zero trace. Different choices change c_i by D_U of an element of K0 minus D_V of another, so its class is well defined.

Apply the de Rham long exact sequence to

    0 -> K0 -> S -> T -> 0.

The D_U,D_V complex on S is the ordinary polynomial de Rham complex in the frame dP,dQ. Its H^1 and H^2 vanish. Thus the connecting map

    H^1_dR(T) -> H^2_dR(K0)

is an isomorphism, and sends lambda_i to [c_i]. This proves (U3), including linear independence and completeness of the displayed basis. These are genuine classes formed from polynomials on the ORIGINAL source, not classes inferred from an anonymous cover.

For clarity, (U2) and H^2_dR(T)=0 also yield

    H^2_dR(Y minus D) ~= direct_sum_p C^(r_p-1).        (7.3)

This dimension is NOT the first Betti number of the finite normalization-identification graph. The latter is sum_p(r_p-1)-r+c, with c the number of connected components of D. In particular two transverse lines give one complement H^2 class even though their incidence graph has no cycle. Source topology, target complement topology and P-fibration topology remain different objects.

## 8. Mandatory controls

### Actual automorphism

D is empty, T=R, and K0=0. All point and kernel defects above are zero. No artificial target curve is substituted for the exact nonproper locus.

### Opposite cyclic node factors

The actual-source normal form u=s^e,v=t and its transpose give exactly the two one-branch pole modules of packet 01. Their sum contains 1/u and 1/v but not 1/(uv). This is the point cokernel, not a nonzero trace-image period. A local factor deleting both axes would have a different image and fails the actual retained-sheet hypothesis.

### Localized cusp: an exact closed-lift control

Let pi(u,v)=(U=u,V=v^3+uv), set E=u+3v^2, and take the etale open source S'=C[u,v,E^(-1)]. Its complete source is A1 times G_m, not A2. The cubic norm identity is

    Norm(E)=4U^3+27V^2=d.

Therefore the regular closed source form d log E satisfies

    Tr(d log E)=d log d.

Here a logarithmic target class DOES have a closed source lift. It is carried by the nonzero H^1_dR(S'), so the connecting-map argument for (U3) does not apply. The control identifies the precise missing source hypothesis, not an inexplicable exceptional case. No CAS execution of the norm identity is claimed; it follows from the product of the cubic derivative over its roots, or direct resultant evaluation.

### Localized quartic two-section control

The reviewed `frontier-m2-rees-falsifier-20260920/01-localized-two-section-falsifier.md` has source C[x,x^(-1),y]. Its retained Rees algebra, two generators and volume identity do not eliminate its nonconstant unit or H^1. It may pass node-local scalar-trace tests without satisfying the polynomial-plane kernel conclusion. No principal-open or branch-selector theorem is inferred from those two-section identities.

### Kulikov / SC-3

The Kulikov source used in SC-3 has H^2_dR of dimension three. Thus (3.1), the key polynomial-plane annihilation, is unavailable. Its supplied nonzero scalar-trace periods arise on a normalized affine pole curve with four omitted points; the contribution s_i-1=3 is precisely the kind of infinity term retained by (7.2). This is a consistency check on the dimension mechanism, not an assertion that the Kulikov map satisfies all our source hypotheses or that every one of its classes is forced by this theorem.

### Abstract monodromy and higher endpoints

The S_(2e) control and the nodal cyclic-kernel transitivity/nonabelianity requirement remain intact. No selected meridian was killed, no base path changed, and no braid relation computed here. (U2) includes all finite branches, including cusps, tangencies and singular finite-normalizer endpoints, through the target normalization sequence; it does not replace their own/cross Hurwitz contributions, residue degrees or complete infinity relations.

## 9. Exact failure, changed mechanism and first remaining implication

The hoped-for scalar route was

    source trace section -> unavoidable nonzero finite target two-period
                        -> nonzero full-source H^2.

The theorem proves why this cannot work in that form. Every scalar polynomial trace belongs to the minimal module T; its H^2 is zero. The finite target two-periods occur in the COKERNEL (U2), not in T. Producing a mixed pole by multiplying separate traces is invalid because T is not an algebra. This conclusion is global and all-singularity, not another bounded local countercheck.

The changed mechanism is the exact sequence 0->K0->S->T->0. It produces the r nonzero classes (U3) in a polynomial SOURCE module which remembers trace-zero compatibility. They obstruct making a logarithmic target section lift closed while keeping the trace fixed. They are NOT asserted nonzero in H^2_dR(S); that group is zero by construction.

A genuine next C0 closer would prove, from the complete retained/missing section algebra and actual polynomial multiplication, that some nonzero combination of these classes has a trace-zero polynomial primitive, equivalently that the corresponding nonzero logarithmic target class has a closed polynomial lift. That would contradict (U3). Such a primitive/closed-lift theorem is NOT supplied here and is not implied by ordinary polynomial de Rham exactness, which forgets the trace-zero restriction.

Alternatively, a multiplicative trace-compatibility theorem strong enough to force T to be a ring would have to confront the exact node/higher-branch cokernel rather than assume it away. No such theorem is assumed.

Thus the removed missing interface is:

    arbitrary actual polynomial Keller source
      -> exact global scalar trace-image/section module,
         including its finite singularities and trace-zero lifting defect.

C0 itself, the complete same-map infinity braid relation, and both Path-E bridges remain open. No field-degree-one conclusion or Keller counterexample is asserted.

## 10. Finite Luna obligations and dependency boundary

U-L1: check generic saturation after completing the actual target DVR, including all residue degrees and e=1 missing factors; check trace/image base change without assuming S finite over R.

U-L2: check the algebraic/analytic minimal-module adapter, Torrelli's exact fundamental-class formula and the direction of minimality. This is the single substantive imported theorem in the proof of (U1).

U-L3: verify the polynomial primitive in the dP,dQ frame, and the elementary punctual-module decomposition with its signs and factorials. Confirm that it applies to the quotient T/T_min and does not assert that K0 is an ideal.

U-L4: independently check the shifts and Verdier-dual direction in (6.1), the r_p-1 multiplicity, and the ordinary-node recovery. Test a unibranch cusp and a tangential two-branch germ without declaring them smooth.

U-L5: check (7.1)--(7.3), including every puncture at infinity and the distinction from beta_1 of the finite identification graph. Compare the classical A1-normalization conclusion with the existing boundary theorem; do not promote a rederivation as a new JC2 case.

U-L6: check the connecting-map construction of c_i, independence of polynomial lifts, its full r-dimensional basis, and the localized cusp's Norm(E)=d / closed logarithmic lift control.

U-L7: inspect the first remaining implication in Section 9. Ordinary H^2(S)=0 must not be used again to annihilate H^2(K0). A review of this packet does not certify a missing closed-lift theorem.

Recommended integration: add this as an AUTHOR-PROOF child of C0, linked to the actual finite-normalization source adapter, scalar trace/de Rham interface, and packet 01. The node/companion/monodromy records remain independent controls. No shared dashboard or literature registry is changed in this lane. The integration note should propose the Torrelli reference for the canonical literature files and preserve novelty as UNRESOLVED.
