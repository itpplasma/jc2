# The entire normalization boundary: separation and a sheet budget

8 September 2026. Based on jc2@61b1f9dc16f236cd3bc537c2efe7ad07143e4bcf.

**PROVED HERE, author argument; independent review pending.** Historical novelty has not been established. The statement is uniform in the generic field degree and uses the ORIGINAL plane Keller map. It adds global constraints to the existing finite carrier, but does not prove its vanishing or resolve JC2. No Stafford theorem is a premise of this argument.

## 1. Statement and exact carriers

Let F=(P,Q):U=A^2_C -> Y=A^2_C have det JF=c in C*. Write R=C[P,Q], S=C[x,y], K=Frac(R), L=Frac(S), mu=[L:K]. Let A be the full normalization of R in L, X=Spec A, and pi:X -> Y. The preceding proof.md establishes that A is finite locally free of rank mu and that F factors through an open immersion U -> X. Set Z=X minus U with its reduced structure. It is empty or a pure curve. The boundary is NOT identified with its image or with the branch locus.

For every irreducible component Z_j, let D_j=pi(Z_j), let e_j be its divisorial ramification index, and let f_j=[C(Z_j):C(D_j)]. Different j are allowed to have the same D_j. Let n_D be the number of original source points over a geometric generic point of an irreducible component D of pi(Z).

**Theorem BUDGET.**

1. The curves Z_j are pairwise disjoint. Their normalizations are affine lines. Each normalization map nu_j:A^1 -> Z_j is finite and bijective, hence a homeomorphism on complex points. The curves Z_j are not asserted smooth or scheme-theoretically normal, and X is not asserted smooth.
2. The normalization of each D_j is A^1. The induced map between normalizations is a finite polynomial map psi_j:A^1 -> A^1 of degree f_j. The target images D_j may be singular, may have several local branches, may intersect each other, and may coincide. None of those target identifications is removed from the problem.
3. For t in the normalization of Z_j, put z=nu_j(t), v=pi(z), and define

       ell_j(t)=dim_C (O_(X,z)/m_v O_(X,z)),
       k_j(t)=ord_t(psi_j-psi_j(t)),
       b_j(t)=ell_j(t)-e_j k_j(t).

   Then b_j(t) is a nonnegative integer and is nonzero at only finitely many t. It counts the retained source sheets approaching z when v is approached along the target branch selected by psi_j(t), after the e_j k_j(t) boundary contribution has been removed.
4. There is an exact global identity

       mu = 1 + sum_j e_j f_j + sum_j sum_t b_j(t).       (B1)

   Consequently the fixed entire-boundary carrier C_F in finite-boundary-carrier.md satisfies

       sum_D length_(R_(D)) (C_F)_(D)
         = sum_D (mu-n_D)
         = sum_j e_j f_j
         <= mu-1.                                       (B2)

   The sum is over DISTINCT target boundary-image curves, without weighting them by polynomial degree. In particular it is not the length of a generic affine-line section, which also includes intersection degrees.
5. If F is not an automorphism, some e_j is at least two. Thus the number of source boundary components is at most mu-2. This is a necessary condition, not a new assumption that the degree is small.

All indices in (B1)-(B2) are field, local fiber, residue, or ramification degrees; none is the polynomial degree of P or Q. The b_j are finite exceptional-point data on fixed normalization curves, not the trace-zero part of A and not an assumed coherent quotient S/R.

## 2. The actual resolved model and its intersection form

Use the actual resolution from plane-boundary-and-fibers.md. Resolve the rational map between the two projective planes by point blowups supported over the source line at infinity. This gives

    p:W -> P^2_source,  q:W -> P^2_target.

The complement D=W minus U is the full simple-normal-crossings boundary, including every exceptional curve. Its components are P^1 and its dual graph is a tree: initially there is one line; a blowup at a smooth boundary point attaches a leaf, and a blowup at an intersection subdivides an edge. Further such blowups preserve this property.

Write H for the target line at infinity, M=q^*H, and D_infty=Supp M. This support is a union of components of D because F maps U into the affine target. The divisor M is nef, and the projection formula gives M^2=mu>0.

We need connectedness of D_infty, not a favorable compactification hypothesis. Here is a proof specific to the resolved source. In the basis consisting of the total pullback of a source line and the total transforms of the successive exceptional divisors, the intersection form of W is diag(1,-1,...,-1). This follows by induction: a point blowup adds an orthogonal class of square -1 to the pullback of the preceding intersection space.

If D_infty were disconnected, partition its components into two nonempty disjoint sets and write M=M_1+M_2 accordingly, with their actual positive multiplicities. Then M_1.M_2=0 and

    M_i^2=M.M_i>=0,   M_1^2+M_2^2=mu>0.

One M_i has positive square. The orthogonal complement of a positive vector for diag(1,-1,...,-1) is negative definite. The other M_i would therefore have to be numerically zero. This is impossible for a nonzero effective divisor, whose intersection with an ample divisor is positive. Thus D_infty is connected. As a subgraph of the full tree, it is a connected subtree.

This proof uses the surface intersection pairing and the actual point-blowup model. It does not invoke an abstract numerical graph as a realizable map.

## 3. Every affine boundary tree has exactly one dicritical root

Every connected component of the forest D minus D_infty attaches to D_infty by exactly one edge. A component contracted by q to an affine point cannot meet D_infty: the image of the intersection point would have to be both that affine point and a point of H.

Conversely, any component whose image is a curve not contained in H must meet D_infty. Its image is a projective curve, which meets H, and q restricted to the component is surjective onto that image. Thus it has a point over H.

It follows that each component of the forest contains exactly one dicritical curve E_j, namely its root at the unique attachment to D_infty. Every other curve of that forest component is contracted to an affine target point. The root meets D_infty in exactly one point. Hence

    E_j intersect q^(-1)(Y) = P^1 minus one point = A^1.   (B3)

No forest component consisting solely of affine-contracted curves is possible, because its root would meet D_infty. This accounts for every component of the full boundary.

On W^o=q^(-1)(Y), q factors through a proper birational map

    rho:W^o -> X.

Indeed, the rational elements of A are integral over the target coordinates, hence regular on the normal W wherever q maps to Y. Properness follows from the closed graph over the finite separated Y-scheme X. Birationality follows from the common field L.

Moreover rho^(-1)(U)=U and rho is the identity there. To check that no extra boundary point maps to U, on rho^(-1)(U) compare p with the morphism to P^2_source defined by the source coordinates on U. They agree on the dense original U, hence everywhere by separatedness. A point of D has p-image on the source line at infinity and so cannot map to U under rho.

The fibers of rho are connected: it is proper birational, its source is integral and reduced, and its target is integral normal. These are exactly the hypotheses of Stacks, Lemma 37.53.6, with generic fiber Spec L. All curves contracted by rho are in the forest just described. Every source boundary divisor Z_j is dominated by exactly one E_j, because a proper birational map to a normal surface is an isomorphism at generic points of divisors.

Two different Z_j cannot meet. A common point would have a connected rho-fiber meeting two different forest components, whereas every fiber over the affine target is contained in W^o and cannot pass through the removed D_infty.

Similarly, a rho-fiber cannot meet one E_j^o in two distinct points. Any connected union of contracted boundary curves joining those points would create a second path between them in the full boundary graph, hence a cycle. Equivalently, each contracted subtree attached to E_j meets it at only one point. The full tree excludes both multiple attachments and connections between distinct roots.

The map E_j^o -> Z_j is proper, birational and quasi-finite, hence finite. The previous paragraph makes it bijective. Since E_j^o is normal, it is the normalization of Z_j. A finite bijective morphism of complex curves is a proper continuous bijection on analytic points and therefore a homeomorphism. This proves assertion 1, without discarding contracted exceptional curves or assuming that the reduced boundary is already normal crossings on X.

## 4. Target normalizations and residue degrees

The finite morphism Z_j -> D_j gives a finite dominant map from A^1 to the normalization D_j^nu. Extend it to the smooth projective completions. A finite nonconstant map P^1 -> D_j^bar makes the latter curve genus zero by Riemann-Hurwitz. The affine curve D_j^nu is therefore P^1 minus a nonempty finite set.

That set has only one point. If it had two or more, D_j^nu would have a nonconstant invertible regular function. Its pullback would be a nonconstant unit of C[t], which is impossible. Dominance ensures that the pullback is nonconstant. Hence D_j^nu=A^1 and the induced finite map is a polynomial psi_j of degree f_j.

In characteristic zero its finite ramification indices obey

    sum_(t in A^1) (k_j(t)-1)=f_j-1.                    (B4)

This also follows directly by counting the zeros of the nonzero derivative psi_j', with multiplicities. It includes every finite critical point of psi_j and makes no assertion that the image plane curve D_j is embedded or smooth.

## 5. Local conservation: the nonnegative correction really exists

The function ell(z)=dim_C O_(X,z)/m_(pi(z))O_(X,z) is the local length in the finite fiber of pi. Since pi is finite flat of rank mu, the sum of these lengths over every closed target fiber is exactly mu. At a generic point of Z_j, the local transverse model in characteristic zero is zeta=u^(e_j), with a separable residue coordinate. Consequently ell_j=e_j away from a finite set on Z_j.

We prove ell_j(t)>=e_j k_j(t), including at singular points of X and of the target image. Use analytification only for a finite proper map; no covering property of the original nonproper F is assumed.

Fix z=nu_j(t) and v=pi(z). A sufficiently small target neighborhood can be chosen so that its finite inverse image separates into disjoint neighborhoods of the finitely many points over v. The component near z is finite flat of degree ell_j(t). One way to see the last statement is to split the finite analytic algebra by its local idempotents; its fiber at v has the indicated local length, and a locally free summand has that constant rank. This is also the usual local-degree conservation law for a finite flat holomorphic map, valid with a singular source.

Choose the branch of D_j at v corresponding to the point psi_j(t) in its normalization. Approach v by generic points w of that branch. On the normalization of Z_j, the equation psi_j(t')=u(w) has exactly k_j(t) solutions close to t, counted here as distinct solutions for generic w. This is the local multiplicity theorem for a one-variable polynomial, or its factorization near t. The normalization map nu_j is a homeomorphism, so these are exactly the nearby boundary points on Z_j. No other Z-component enters this neighborhood because the Z_j are disjoint.

Each such nearby point is generic on the boundary and has local fiber length e_j. All other points over w in the local component lie in U and have length one, since F is etale. Constant local degree therefore gives

    ell_j(t)=e_j k_j(t)+number of those retained points.  (B5)

This proves nonnegativity and the stated interpretation of b_j(t). It retains the sheets which approach the removed point along the chosen target branch but are not themselves on the boundary for w!=v. At a multi-branch target point the chosen branch matters in this count; it is fixed by psi_j(t), not silently replaced by all branches at once.

The exceptional set is finite. The singular locus of a normal surface is finite; the image curves have only finitely many singular and mutual intersection points; finite curve maps have finitely many critical points; and local degree equals its generic divisorial value off a closed proper subset of each boundary curve. These facts also follow by stratifying the fixed finite algebra. Thus ell_j=e_j and k_j=1 away from finitely many t. All quantities in (B1) are consequently finite.

The argument can equivalently be made with the finite free algebra over the completed local target ring, splitting its local factors and restricting to the formal target branch selected by psi_j(t). The branch of Z_j has residue degree k_j(t) and divisorial index e_j; the remaining generic factors have total degree b_j(t). The analytic argument above proves the required equality without assuming a smooth closed point or a globally monogenic algebra.

## 6. Global conservation and the fixed finite module

We use compactly supported Euler characteristic, denoted chi_c. For a constructible integer-valued function on a complex algebraic variety, its integral means the finite sum of its values times chi_c of a finite constructible stratification. For a finite morphism, integration over the source equals integration over the target of the sums on the finite fibers. This can be seen by refining to strata over which the reduced maps are finite topological coverings; their Euler characteristics multiply by their numbers of sheets. Multiplicities here are the separately specified weights ell, not an assumption that a ramified map is a covering.

Apply this to ell on X. Fiberwise flatness gives pi_*ell=mu. The weight is one on U because F is etale. The disjoint boundary normalizations are homeomorphisms. Therefore

    mu = mu chi_c(Y)
       = integral_X ell dchi_c
       = chi_c(U)+sum_j integral_(A^1) ell_j dchi_c
       = 1+sum_j [ e_j + sum_t (ell_j(t)-e_j) ].        (B6)

Use ell_j=e_j k_j+b_j and (B4). Equation (B6) becomes precisely (B1).

For a fixed target curve D, the complete divisor-degree formula is

    mu=sum_(q over D) e_q f_q.

Every retained q has e_q=1, and its f_q gives exactly that many points after passing to the geometric generic fiber. Thus

    mu-n_D=sum_(j with D_j=D) e_j f_j.                  (B7)

Theorem B of finite-boundary-carrier.md already identifies this with the generic local length of its actual finite module

    C_F=(A^vee/A) direct-sum A/I_Z.

Summing (B7) over distinct D and using (B1) proves (B2). There is one common finite normalization and one carrier throughout; no auxiliary cover or source replacement is used.

Finally, if every e_j were one, pi would be unramified at every divisorial point: it is already etale on U, and all divisorial ramification must lie in Z. The trace quotient Q_F=A^vee/A has pure curve support by its locally free length-one resolution over the regular target surface. Its generic lengths would all be zero, hence Q_F=0. The finite locally free discriminant criterion makes pi finite etale over ALL of Y. Connectedness and simple connectedness of C^2 then give mu=1, and proof.md supplies all four polynomial inverse identities. Thus a nonautomorphism has at least one e_j>=2. Since every f_j>=1, (B2) implies #Z_j<=mu-2.

Simple connectedness is used only in this terminal finite-etale consumer. It is not used for the original nonproper map.

## 7. Exact higher-dimensional failure: a surface correction of Euler characteristic zero

The original three-variable negative control of control-normalization.md has a smooth rank-three finite free normalization

    A3=C[a,b,c,W,V]/(W^2-2W-cV,
                      WV+bW-2ac,
                      V^2+bV-2aW+4a).

The map and this full normalization were already in the repository; the additional calculation here identifies its entire missing boundary and its local-length jump.

The ramification locus is the smooth affine plane E with parameter coordinates (c,t):

    a=t^2-ct^3, b=4t-3ct^2, W=ct, V=ct^2-2t.           (B8)

Indeed, the relative differentials have presentation given by the derivatives of the three defining equations with respect to W,V. The 2-by-2 minors, together with those equations, define E. After adjoining t=-(b+3V)/2, their ideal is exactly

    (a+ct^3-t^2, b+3ct^2-4t, W-ct, V-ct^2+2t).        (B9)

This is an exact ideal identity, amenable to the finite Groebner check in research/check_boundary_budget.py. Thus no unspecified component of the ramification locus has been omitted.

On c!=0 the normalization has polynomial coordinates (b,c,c^-1,t), with

    a=(ct^3-2t^2+bt)/2,  g'(t)=3ct^2-4t+b,
    x=2/g'(t).

The original source is precisely the complement of E on this chart, by the field reconstruction formulas in control-normalization.md. There cannot be an additional boundary divisor over c=0: over a generic point of c=0 the original source has all three sheets. One is x=0, with y=b and z=a-4b^2. The other two are the distinct roots of -2t^2+bt-2a=0, with x=2/(b-4t), when b^2-16a!=0. The inverse formulas recover the other source coordinates. An additional boundary divisor would dominate c=0 under the finite map and would remove a generic sheet there, contrary to this calculation. The complement of an affine open in a normal affine variety has no isolated higher-codimension components: the same affine Hartogs argument in proof.md applies. Since the ramification locus is excluded from the etale source, the entire boundary is exactly E.

The local fiber length at a point of E is two except on

    C={3ct=2} subset E,

where it is three. On c!=0 this is the ordinary double/triple-root distinction for the displayed cubic, since g''(t)=6ct-4 and g'''(t)=6c. At c=0 the two W-components split by W(W-2)=0. The E-point lies in W=0, where the fiber equation is the double root (V+2t)^2=0; its length is two. The remaining W=2 point has length one. Hence the assertion holds everywhere, not just on the c!=0 chart.

Now E=A^2 but C is the hyperbola 3ct=2, isomorphic to G_m. Consequently

    integral_E ell dchi_c = 2 chi_c(A^2)+chi_c(G_m)=2,
    chi_c(original A^3_source)=3-2=1.                   (B10)

This is consistent with all three colliding original source points and with field degree three. A nonnegative extra-sheet correction is supported on a positive-dimensional stratum of Euler characteristic ZERO. It cannot be replaced by a nonnegative finite POINT count as in the plane.

WHY THIS IS PLANE-SPECIFIC: the surface intersection form and rational boundary TREE produce disjoint one-punctured curves, and the exceptional corrections on them form finite sets of points. The first failed conclusion in dimension three is that the fixed normalization boundary is a union of such curves with finite exceptional-point strata. The negative control has a boundary SURFACE and the above hyperbola stratum. Its normalization is nevertheless smooth, Cohen-Macaulay and free, so the failure is not explained away by lack of those properties.

## 8. What remains open; no claimed protected descent

Theorem BUDGET rules out arbitrary gluing BETWEEN source normalization boundary components, multiple punctures on them, and an unbounded total generic missing-sheet weight at fixed mu. It retains all target image identifications and every contracted exceptional valuation in its proof. These are universal restrictions on the same original map.

It does not force sum_j e_j f_j or any b_j to vanish. For example the arithmetic pattern mu=3, one component with (e,f)=(2,1), and all b=0 satisfies (B1); it is NOT asserted to be realizable by a plane Keller map. A realizability theorem or a monodromy/intersection constraint excluding every such nontrivial pattern is still required. No low-degree exclusion from the literature is being asserted on the basis of this example.

There is no proved parameter operation lowering (B1) for a fixed F. Coordinate changes preserve mu and merely transport these data. The available logarithmic derivations preserve the branch ideal; transverse scalar pencils generally have only one good value at a ramified divisor. Hence this theorem is not mislabeled a Stafford protected induction. A valid next producer must control the retained-sheet corrections and target gluing for the SAME finite map, or force the trace quotient Q_F to vanish by another actual plane argument.

Imported inputs: the already proved finite normalization/flatness and trace consumer in proof.md; resolution of an actual plane rational map by point blowups; connected fibers of proper birational maps to a normal target (Stacks 03GX, Lemma 37.53.6); one-variable Riemann-Hurwitz; elementary finite-flat local degree conservation and Euler characteristic of constructible finite maps. The tree, separation, correction inequality and assembly are proved above. No independent review, formal proof, universal computational verification, or historical priority is claimed.
