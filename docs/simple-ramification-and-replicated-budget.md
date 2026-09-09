# Simple ramification: smooth normalization, no tangential cover, and a replicated budget

9 September 2026. Based on the verified ZC commit 34205cb74e1de8528ca1d161adb506243a17740c. PROVED HERE means a complete author paper argument, with independent review pending. No historical priority is asserted. The local index-two singularity obstruction has a precursor in alok/jacobian-two, docs/one-dicritical-source-smoothness.md, blob f07c3cd49fb4ab9c330e0a470c82aa3b5dfec159. The unrestricted component theorem and its exact budget assembly below retain every component of the ORIGINAL plane normalization. They do not prove unrestricted JC2.

## 1. Universal theorem on each index-two component

Let F=(P,Q):U=A^2_C -> Y=A^2_C be an original polynomial Keller map. Use the full finite normalization pi:X -> Y in C(x,y)/C(P,Q), with degree mu. For every boundary component E_j of X minus U, retain its divisorial index e_j, finite bijective normalization nu_j:A^1 -> E_j, target image D_j with normalization eta_j:A^1 -> D_j, and polynomial map psi_j between the normalizations, of degree f_j. At t, write ell_j(t), k_j(t), and b_j(t)=ell_j(t)-e_j k_j(t) for the actual local finite fiber length, tangential local degree and nonnegative correction from normalization-boundary-budget.md.

**Theorem SR.** If e_j=2, then:

1. X is smooth at EVERY point of E_j, and E_j itself is smooth. Thus nu_j is an isomorphism and E_j=A^1.
2. The map psi_j has degree f_j=1; in particular k_j(t)=1 everywhere.
3. Let m(t) be the multiplicity of the INDIVIDUAL analytic branch of D_j selected by eta_j(psi_j(t)), not the total multiplicity of a multibranch germ. Then

       ell_j(t)=m(t)+1,          b_j(t)=m(t)-1.       (SR1)

   For m=1 the local map is a smooth double fold. For m>=2 that branch has exactly one Puiseux pair (m,m+1), and the local covering monodromy on its ell=m+1 sheets is S_(m+1).

No other ramification component is required to have index two. There is no bound on mu or on the polynomial degrees. The Puiseux assertion is an equisingularity/topological assertion; it does NOT claim analytic equivalence to a monomial cusp in arbitrary multiplicity.

For e_j=1 the prior UR theorem, together with the endpoint argument below, likewise gives smooth E_j=A^1, f_j=1, and an immersion E_j -> D_j. If EVERY boundary index is one or two, X is consequently smooth everywhere. This last statement is conditional on the displayed restriction on the actual indices, not on degree or a conjectural resolution.

## 2. The local endpoint gives a cyclic uniformizing cover when needed

The actual plane input is the endpoint-chain theorem checked in zero-correction-cyclic-germs.md, Section 2. Each boundary germ (X,E,z) has a resolution consisting of a rational exceptional linear chain with the strict transform of E a curvette at its endpoint. Its local complement group is Z. This is Orevkov's Lemma 2.1 and the plumbing computation in the proof of Lemma 5.2, applied before any sheet-degree restriction.

We spell out the extra singularity adapter, rather than assuming that an arbitrary normal surface is a cyclic quotient. At a hypothetical singular z, the same plumbing presentation WITH its closing relation makes the link group finite cyclic. Eliminating the consecutive meridians leaves one generator with the relation a^n=1, where n is the nonzero absolute determinant of the negative-definite chain intersection matrix. If n=1 the normal surface germ is smooth by Mumford's theorem. Thus at a singular z, n>1.

The universal cover of the punctured germ is therefore a finite cyclic unramified analytic cover. It extends uniquely across z to a finite normal analytic cover q:(X',z') -> (X,z). This is the codimension-two form of the Grauert-Remmert extension theorem; the precise normal-base statement is Proposition 5.1 in S. Ivashkovich's MPIM 2013-15 text, printed page 25. The inverse punctured germ has one end and is connected, so after shrinking the normal extension has only one point z' above z. Its punctured local fundamental group is trivial. Mumford's theorem, in its analytic form, makes X' smooth. In particular q is a cyclic quotient by a group of order n, free off z'. The deck transformations extend by uniqueness of normal extension.

The reduced inverse image E' of E also has local complement group Z: the restriction of q to the complements is a connected finite covering of the endpoint complement. A reduced plane curve germ with complement group Z has one branch, by the rank of its first homology, and that branch is smooth by the Milnor-fiber knot argument in ZC. Thus E' is a smooth disk in the smooth X'. Choose a local equation u for it.

A finite analytic action at a smooth fixed point can be linearized: average any coordinate map using the inverse derivative representation; the average has derivative the identity and is equivariant, hence is a local coordinate map. Since the deck group is free off the origin, its generator has no eigenvalue one. An invariant holomorphic function vanishing at the origin therefore has no nonzero linear term. These conclusions use the ACTUAL uniformizing cover, not a guessed group action on the original affine source.

The imported inputs here are finite analytic-cover extension, Mumford's smoothness criterion, and the checked endpoint plumbing. This supplies a proof of the needed quotient-cover interface without invoking an unaudited classification of every rational surface singularity.

## 3. Simple ramification rules out every singular point on the component

Assume e=2 and z is singular. Write h=pi composed with q on the smooth local cover, and subtract its target value. Both coordinate functions of h are invariant under the nontrivial deck action, so both have order at least two. Consequently

    ord_0 det Dh >= 2.                                  (SR2)

On the other hand q is etale off the origin, hence at the generic point of E'. The only ramification prime of pi through z is E: the source is etale on U, the normalization boundary components are disjoint, and the trace cokernel has no isolated support. The generic ramification index along E is two. It follows on the smooth covering germ that

    det Dh = u times a holomorphic unit.                 (SR3)

Indeed its only possible divisor is E', of order e-1=1; a holomorphic function on a smooth surface cannot have an additional isolated zero divisor. Equations (SR2)-(SR3) contradict each other. Thus z is smooth.

The endpoint complement now makes E smooth as well, again by the plane-branch knot argument. This proves assertion 1 at every point, not merely at generic points. For e=1, UR already makes X smooth at z, and the same last argument proves E smooth there. A smooth reduced curve equals its normalization, so the global A^1 statements follow.

Notice the scope distinction: a simple branch index on an ARBITRARY normal double cover need not imply a smooth source. The cusp double cover in ZC, w^2=r^3-s^2, has e=2 and a singular source. It fails the endpoint-complement premise at the very first step.

## 4. Exact local calculation on the now smooth pair

Translate a point of an index-two component to the origin. The determinant has a simple zero along the smooth E. The differential of pi cannot have rank zero: two coordinate functions without linear terms would make its determinant vanish to order at least two. Its rank is therefore one. Choose source and target analytic coordinates to write

    pi(z,w)=(z,F(z,w)),    F(0,0)=0.

Subtract F(z,0) in the second target coordinate so that F(z,0)=0. The critical curve E is exactly F_w=0, and this function has a nonzero differential at the origin.

If F_ww(0,0)!=0, the holomorphic Morse lemma with the parameter z, or completion of the square followed by taking the analytic square root of a unit, gives the fold (z,w)->(z,w^2). Its critical image is smooth, ell=2, k=1 and b=0.

In the other case F_wz(0,0)!=0. Write

    F_w(z,w)=(z-h(w)) a(z,w),   a(0,0)!=0,
    h(0)=h'(0)=0.                                        (SR4)

The function h is not identically zero: otherwise F(0,w)=0 and the finite map would contract the curve z=0. Set m=ord h>=2. Since the first target coordinate is z,

    ell=ord_w F(0,w)=m+1,                               (SR5)

as follows by integrating F_w(0,w)=-h(w)a(0,w).

Parametrize the critical image using E: (r(w),s(w))=(h(w),F(h(w),w)). The chain rule gives

    s'(w)=F_z(h(w),w) h'(w).

The identity F(z,0)=0 and (SR4) give

    F_z(h(w),w)=a(0,0) w+O(w^2).

For example differentiate the integral of (SR4) from 0 to w; the remaining term has order at least m+1. Hence

    ord r=m,      ord s=m+1.                            (SR6)

The map from E to the normalization of its image has local degree k dividing both orders in (SR6); these consecutive integers force k=1. Their first nontrivial Puiseux pair is (m,m+1), and its gcd is one, so there are no further characteristic pairs. Equations (SR5) and k=1 give b=m-1. This proves assertion 3.

Every point of the affine line E has now been shown to have k=1. The nonconstant polynomial psi:A^1 -> A^1 consequently has derivative without a zero. In characteristic zero its derivative is a nonzero constant. Therefore f=deg psi=1, proving assertion 2. No genericity assumption about this map is involved.

Finally take a sufficiently small local target representative and its finite local summand. Away from the selected branch its covering is connected. Generic meridians have transposition monodromy, since e=2 and the local tangent degree is one. These meridians and their conjugates generate the local monodromy: a disk spanning a loop can be made transverse to the branch and avoid its isolated singularity. A transitive permutation group generated by transpositions is the full symmetric group; the graph of the transpositions on the sheets must be connected, and its edge transpositions generate the symmetric group. Thus the group is S_(ell)=S_(m+1).

## 5. Repeated components must pay for the SAME singularities repeatedly

For each DISTINCT image curve D of at least one index-two component, let N_D be the number of those components. Normalize D by eta_D:A^1 -> D and define

    tau(D)=sum_(t in A^1) (m_D(t)-1),                    (SR7)

where m_D(t) is the multiplicity of the individual analytic branch selected by t. Only finitely many terms are nonzero. Smooth branches meeting other branches contribute zero individually, regardless of their tangency. Every singular branch covered by SR has the Puiseux pair just computed.

Since every index-two component maps ISOMORPHICALLY to D^nu, it encounters all the same branch multiplicities once. Formula (SR1) implies that its total correction is exactly tau(D). This is not a freely redistributable point budget.

Let u be the number of unramified removed components. UR gives each of them f=1 and zero correction. Substituting SR and UR into the proved entire-boundary budget gives the identity

    mu-1 = u + sum_D N_D (2+tau(D))
             + sum_(j:e_j>=3) [e_j f_j+sum_t b_j(t)].    (SR8)

Every term is nonnegative; all original components, including those with coincident images, are retained. Equation (SR8) is uniform in mu. It removes unknown tangent covers and singular-source contributions on EVERY index-two component and forces replication of its image-singularity cost.

If an unramified removed component also maps to such a D, its immersion established above makes every individual branch of D smooth; hence tau(D)=0. No assertion that D is globally embedded is made.

## 6. Binary-affine monodromy: only one ordinary cusp can remain

Assume the actual monodromy action is contained in the natural AGL_d(F_2) action, and mu>1. This hypothesis selects a family; it is NOT imposed on the terminal JC2 statement. The previously proved HS theorem supplies d>=2, a sole branch curve D, and generic inertia which is an affine transvection. Put

    mu=2^d=4N,       N=2^(d-2).

Its cycle decomposition is N disjoint transpositions plus 2N fixed sheets. Thus every ramified boundary component has e=2, and their residue degrees add to N. SR makes each such degree one: there are exactly N ramified components, all mapping to D^nu by isomorphisms. All other removed components are unramified. The previous pointwise theorem excludes any such unramified component from having image D.

Equation (SR8) is now

    4N-1=u+N(2+tau(D)),
    u=N(2-tau(D))-1.                                    (SR9)

Because u>=0 and tau(D) is a nonnegative integer, only two cases remain:

    tau(D)=0,  u=2N-1: every individual branch is smooth;
    tau(D)=1,  u=N-1: exactly one intrinsic ordinary cusp. (SR10)

In the second case m=2, the unique singular individual branch has Puiseux pair (2,3), each of its N ramified source points has local degree three, and each contributes one correction. There are no higher cusps and no second intrinsic cusp. These statements are independent of the polynomial degree and of d.

In either case X is smooth everywhere and every removed component is an affine line. The prior IB theorem forces at least one self-identification of D^nu. At any such value the prior pointwise formula gives exactly two normalization preimages, b=0 at every boundary point above them, and no other boundary-image curve there. ZC or SR therefore makes both image branches smooth, and the entire finite fiber consists of 2N double-fold points. All 4N sheets are missing from the original source. Their tangent directions are NOT proved distinct.

The cusp value, when present, cannot simultaneously identify another point of D^nu: its positive correction would exceed the saturated collision count. It may meet a DIFFERENT unramified boundary-image curve. Such a curve may itself have several normalization points over that value. Therefore the number of remaining original sheets at the cusp is not obtained by subtracting merely the NUMBER u of those components; the full pointwise formula with r_(D')(v) remains mandatory.

For d>=3 this forces at least N-1 unramified removed components. They are not eliminated. Neither case in (SR10) is proved globally realizable or impossible. The theorem narrows the binary residual, not all of JC2.

## 7. First failed global upgrades and exact dimension gate

Local smoothness is not polynomial inversion. In particular:

- Two smooth selected branches need not meet transversely. Disjoint local folds (u,t)->(u^2,t) and (v,s)->(v^2+s^a,s), a>=2, have tangent branch images. This is a local finite-cover fixture, not an integral global Keller map.
- Complementary half-support affine transvections need not have the same linear part. On F_2^3, (a,b,c)->(a,b+a,c) and (a,b,c)->(a,b,c+1+a) have disjoint supports and commute, but have different linear parts. Their product is fixed-point-free and is not a translation. A purported binary exclusion using that identification is false.
- An affine nodal/immersed branch is not known here to have cyclic global complement. Orevkov's fg.pdf Theorem A has explicit hypotheses at infinity; its 2003 correction withdraws the asserted Jacobian reduction. Neither a local cusp census nor a generic deformation proves those hypotheses for the ORIGINAL branch curve.

There is also an exact failure of extending SR to all ramification indices. On a SMOOTH plane consider the finite polynomial map

    H(x,y)=(x^2-(4/3)y^6, x*y+y^4).

Its Jacobian is 2(x+2y^3)^2. The sole critical curve is smooth and at the origin it has e=3. Restriction to x=-2y^3 gives ((8/3)y^6,-y^4), whose map to the cusp normalization has degree k=2. The local fiber length is eight: the divisor of the second component is y(x+y^3); the first intersects those two branches with multiplicities two and six. Thus b=8-3*2=2. Finiteness can also be seen globally: if (r,s)=H, then y satisfies the monic equation y^8+6s y^4+3r y^2-3s^2=0, and x is integral from its quadratic equation. This map is NOT Keller, since its Jacobian is nonconstant. It is an actual finite local endpoint-pair model with k>1; therefore the index-two conclusion cannot be extended to every e just from local endpoint topology. It passes ZC because its correction is positive.

The FIRST remaining geometric producer is an actual same-map restriction at infinity, in the finite algebra multiplication, or on the global gluing that excludes the smooth-fold/one-cusp configurations and the higher-index components. No support-decreasing parameter operation has been established. The operator delta defect and the p-center index have not been turned into new closing premises.

WHY THIS IS PLANE-SPECIFIC: SR uses the actual endpoint-chain resolution, surface link group and Mumford smoothness criterion. Its GLOBAL degree budget uses positive corrections on a finite set of points and replication along A^1 normalizations. On the ORIGINAL three-variable control, the ramified boundary is A^2, not A^1; its index-two generic folds degenerate along the C* triple-root curve. This is compatible with the local fold/cusp calculations, but the positive contribution has Euler characteristic zero rather than a positive point count. The three-sheet counterexample is not excluded by (SR8), whose hypotheses fail at this surface/curve step.

## 8. Source, evidence, and review boundary

Primary sources checked at the stated interfaces:

- S. Yu. Orevkov, *On three-sheeted polynomial mappings of C^2*, Lemma 2.1 and the endpoint-complement computation in Lemma 5.2; https://www.math.univ-toulouse.fr/~orevkov/jc86.pdf . Their input is unrestricted before the later low-degree application. Actual graph/formula pages were read and screenshotted.
- D. Mumford, *The topology of normal singularities of an algebraic surface and a criterion for simplicity*, Publ. Math. IHES 9 (1961), 5-22; https://www.numdam.org/item/PMIHES_1961__9__5_0.pdf . The analytic setting and the same resolution criterion are also explicit in F. Hirzebruch, *The topology of normal singularities of an algebraic surface*, Seminaire Bourbaki, Sections 4-6, https://hirzebruch.mpim-bonn.mpg.de/id/eprint/108/1/34_Topology%20of%20normal%20singularities%20-%20Bourbaki.pdf .
- S. Ivashkovich, MPIM preprint 2013-15, Section 5.2, Proposition 5.1, printed page 25: finite analytic covers extend across analytic subsets of codimension at least two in a NORMAL complex base; https://archive.mpim-bonn.mpg.de/3324/1/preprint_2013_15.pdf . The normal-base and codimension signs were checked in the rendered page. This is different from quoting a theorem restricted to a smooth base.
- Orevkov, *The fundamental group of the complement of a plane algebraic curve*, Theorem A and added 2003 correction; https://www.math.univ-toulouse.fr/~orevkov/fg.pdf . It is an audit of a forbidden global shortcut, not a premise of SR.

The finite local calculation and the replicated budget assembly are proved in Sections 4-6. A finite checker can test their explicit local models and the original three-variable control, but cannot certify the universal singularity, topology, or global theorem. No independent mathematical reviewer, parallel agent, formal kernel, or historical-novelty certification is claimed.
