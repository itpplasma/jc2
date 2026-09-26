# Zero correction forces a smooth cyclic germ on the actual plane boundary

9 September 2026. Based on jc2@8d7ee2556d224eb3357cce7a5a01cfe34fa4e8a0.
PROVED HERE as an author paper argument; independent review pending. This closes the equality-case implication explicitly left open at that checkpoint. It does not prove unrestricted JC2. Historical priority is not claimed: the proof extends the endpoint-knot argument in Orevkov's Lemma 5.2 from the hypothesis ell=e to the weaker numerical hypothesis ell=e*k, by first proving the required whole-preimage assertion.

## 1. Original data and the conclusion

Let F=(P,Q):U=A^2_C -> Y=A^2_C be any original polynomial map with det JF in C*. Let pi:X -> Y be the full finite normalization in C(x,y)/C(P,Q), and embed U in X by the proved open immersion. The algebra of X is finite locally free over C[P,Q]. The ENTIRE boundary Z=X minus U is retained.

Use the boundary notation already proved in normalization-boundary-budget.md. For a boundary component E=Z_j, its finite bijective normalization is nu:A^1 -> E. The map to its target image factors as

    A^1 --psi--> D^nu=A^1 --eta--> D,    deg(psi)=f.

For t with z=nu(t), v=pi(z), let C be the analytic branch of D at v selected by psi(t). Put

    ell=dim_C O_(X,z)/m_v O_(X,z),
    e=the divisorial ramification index along E,
    k=ord_t(psi-psi(t)),
    b=ell-e*k >= 0.

No smoothness of X, E or C is assumed.

**Theorem ZC.** For every such z, if b=0, then

    X is smooth at z; E and C are smooth there;
    k=1; ell=e;
    (pi,E)_z is analytically equivalent to
    ((u,w) |-> (u^e,w), {u=0}).                         (ZC1)

Conversely (ZC1) gives b=0. Thus zero correction is precisely the local smooth cyclic model on this ACTUAL plane boundary. For e=1 this agrees with UR. The equivalence is analytic and local; it is not an algebraic or polynomial inverse for F.

Consequently every point with k>1, every singular point of X on its boundary, and every singular selected image branch has b>=1. At a collision of distinct normalization points, the conclusion concerns each individual branch separately; it does NOT say that two smooth branches intersect transversely.

## 2. The additional original-plane input: an endpoint, not an arbitrary tree

We require more than the boundary separation used for the previous budget.

Orevkov, *On three-sheeted polynomial mappings of C^2*, Mathematics of the USSR-Izvestiya 29 (1987), Lemma 2.1, is stated and proved for the unrestricted Keller input before any restriction to degree two or three. It supplies a resolution of the actual map to P^1 x P^1, by point blowups over the source line at infinity, such that each finite-boundary component is a LINEAR chain. The unique dicritical is at one end; all remaining curves of that chain are contracted to one affine value. Distinct such chains do not meet over the affine target.

Over Y this resolution factors properly and birationally through the SAME normal X, by integrality and the common function field. Its fibers are connected; its contracted curves are exactly the constant curves. It therefore gives a resolution of every boundary germ (X,E,z) in which the strict transform of E is a smooth curvette at an END of a rational exceptional chain. A curvette here means a smooth curve meeting that exceptional component transversely at a point on no other component. The chain can be empty. This changes the resolution, not the finite normalization or original inverse problem.

The endpoint assertion is essential. An arbitrary rational exceptional tree, or an arbitrary curve through a cyclic quotient singularity, does not supply it.

**Local topological input.** The fundamental group of the complement of E in a sufficiently small representative of this germ is infinite cyclic.

Here is the chain calculation behind that input. In the plumbing presentation, denote meridians of the exceptional chain by a_1,...,a_r, ordered so the removed endpoint curvette meets its last component; write -b_i for the self-intersections. The relations have adjacent commutations and

    a_(i-1) a_(i+1) = a_i^(b_i),   a_0=1.

Removing the endpoint knot leaves out the closing relation at the last end. The first relation expresses a_2 as a power of a_1, and successive relations do the same for every a_i. There is no remaining closing relation on a_1. The group is Z. This is exactly the link-complement calculation on pages 8-9 of Orevkov's proof of Lemma 5.2; its chain computation does not use the equality ell=e. For an empty chain the pair is a smooth transverse disk and its meridian likewise generates Z. Blowing down redundant (-1)-components of a chain preserves this endpoint description.

We use the standard local conical representatives of normal complex surface/curve germs, so the plumbing-link complement computes the same local group as a sufficiently small analytic complement. The surface and curve, not an arbitrary abstract graph, come from the preceding resolution.

## 3. The missing step: b=0 removes every OTHER preimage of the selected branch

Split the finite analytic algebra near v into its local summands at the finitely many points over v. Let pi_z:X_z -> B be the summand containing z, on a sufficiently small target representative. It is finite flat of degree ell. This uses the established finite flatness and local idempotents; it does not treat the original nonproper F as a covering.

The boundary germ in X_z is the single unibranch E. The branch C chosen in Section 1 is its analytic image. Over a nearby generic point of C there are exactly k points on E near z; each has local transverse multiplicity e. Every other nearby preimage in this summand lies in the original U and has multiplicity one. Consequently

    ell=e*k+(number of those other nearby preimages).    (ZC2)

This is the actual local conservation identity defining b, including when v has other image branches. If any additional irreducible curve in pi_z^(-1)(C) passed through z, finiteness would make it dominate C and it would contribute a positive number to the last term in (ZC2). Thus b=0 implies the equality of REDUCED SET GERMS

    pi_z^(-1)(C)_red=E.                                (ZC3)

There are no isolated extra components: a finite map pulls a plane curve back to a curve; equivalently a nonzero Cartier equation on the normal Cohen-Macaulay surface cannot have an isolated component. Its possible embedded structure is not used in (ZC3).

All ramification of pi_z is along E, because it is etale on U and there is no other boundary component in this local summand. Equivalently the finite trace cokernel has no isolated support and has only the divisorial ramification support. Other analytic branches at v may be branch values of OTHER local summands of the full pi. They are not branch values of pi_z away from C and must not be deleted by fiat from its domain.

It follows from (ZC3) that

    X_z minus E -> B minus C                           (ZC4)

is a CONNECTED finite unramified covering of degree ell. Connectedness follows from the irreducible normal germ and from its endpoint complement. This is the whole-preimage assertion which cannot be obtained merely by replacing e with e*k in Orevkov's earlier lemma.

## 4. The target branch is smooth

By Section 2, the covering (ZC4) embeds an infinite cyclic group as a subgroup of finite index in the group of the link complement of the irreducible plane branch C.

For clarity, the exact plane-knot fact used is the following standard consequence of the Milnor fibration, also used in Orevkov's Lemmas 5.1-5.2. A singular irreducible plane branch has a Milnor fiber of positive genus g, with one boundary component. Its link-complement group contains the free group of rank 2g as the kernel of its fibration onto Z. Such a group cannot have a finite-index cyclic subgroup: intersecting that subgroup with the free group would make a nonabelian free group virtually cyclic, whereas a subgroup of index d in a free group of rank r>=2 has rank 1+d(r-1)>=2. A smooth branch has disk Milnor fiber and the unknot group Z.

Thus C must be smooth. This excludes singular individual branches, not arbitrary tangency between different branches at the same target value.

## 5. Normal extension identifies the germ and proves k=1

Choose analytic target coordinates (r,s) with C={r=0}. The connected degree-ell coverings of a small punctured bidisc have the unique subgroup ell*Z of its fundamental group Z. They are therefore isomorphic as holomorphic coverings to

    (u,w) |-> (u^ell,w),   u!=0.

The finite normal extension across the missing divisor is unique: it is the normalization of the base in the corresponding meromorphic function-field extension. Thus this isomorphism extends over r=0 to the finite normal germ pi_z. In particular X_z is smooth, its reduced preimage E is smooth, and the restriction E -> C is a local isomorphism. The transverse ramification index is ell. Comparing with the original e gives ell=e and k=1. This proves (ZC1) and Theorem ZC.

No simple connectedness of the original nonproper F has been invoked. The cover was constructed in Section 3, and normal extension is used only for a proved finite cover of the local complement.

## 6. Exact hostile control: finite flatness and b=0 are insufficient without the endpoint

Consider the finite normal surface germ

    X0={w^2=r^3-s^2},      pi0:(r,s,w) |-> (r,s).

Its ring is free of rank two over C{r,s}; the only singular point of X0 is the origin. A hypersurface is Cohen-Macaulay, and this isolated singular locus gives regularity in codimension one, so the surface is normal. The reduced branch curve is C0={r^3=s^2}, and E0={w=0} maps isomorphically to C0. At the origin,

    ell=dim C{w}/(w^2)=2,    e=2,    k=1,    b=0.

Nevertheless X0 is singular and C0 is cuspidal. This is NOT an original plane Keller map. The pair (X0,E0) fails the endpoint-complement premise: its complement is the two-sheeted unramified cover of the cusp-knot complement, whose group is not virtually cyclic. Its boundary curve therefore cannot be substituted for the endpoint curvette of the actual plane compactification.

This falsifies the dimension-independent or arbitrary-normal-surface upgrade at its first additional premise, while preserving ZC for the original data.

## 7. Scope, higher-dimensional control, and the next producer

WHY THIS IS PLANE-SPECIFIC: original plane polynomial compactification gives endpoint rational chains and the local complement is a 3-manifold knot complement with the cyclic-group property. A general normal surface, even a finite flat hypersurface, need not have that pair. In three dimensions the removed boundary is a surface and there is no such endpoint-chain/Milnor-surface argument.

On the ORIGINAL three-variable control the generic double-root points are ordinary cyclic folds, so the analogous zero-correction conclusion there does not contradict that control. Its triple-root locus has positive local excess: degree three versus generic index two. The locus is a positive-dimensional C* stratum of Euler characteristic zero, not finitely many positive plane corrections. ZC neither deletes that locus nor proves the plane corrections vanish.

The previous claim 'b=0 does not yet establish k=1' was an accurate open proof obligation, not a proved impossibility. ZC now discharges it using the newly checked endpoint input. The FIRST remaining implication is global: exclude the positive-correction points or their possible global gluing together with smooth zero-correction branches. Even an entirely smooth local germ is not a global polynomial inverse.

Imported inputs: Orevkov's unrestricted endpoint-chain resolution and its local plumbing computation; the Milnor fibration fact just stated; finite-cover classification and uniqueness of finite normal extension; and the repository's proved normalization, flatness, boundary separation, and local-length conservation. Primary text inspected including the relevant displayed formulas and graph premises: https://www.math.univ-toulouse.fr/~orevkov/jc86.pdf , Lemma 2.1 and pages 8-9. No dependence on a claimed solution of JC2, no independent reviewer, no formalization, and no historical-novelty certification.
