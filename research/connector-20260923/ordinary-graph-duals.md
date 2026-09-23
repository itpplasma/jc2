# Ordinary graph duals: all-degree common-tube generation

23 September 2026. ChatGPT connector session. **AUTHOR-PROOF; independent review required.** No authoritative status is changed. This packet completes the proposed argument at the scope stated here, not unrestricted JC2.

## Card and frozen inputs

For a polynomial p of degree r>=2 set

    q(t) = t p(t) - integral_0^t p(z) dz,
    C_p = {(p(t),q(t)): t in C}.

Assume the finite singularities of C_p are only ordinary nodes and ordinary cusps. The claim is:

**G.** Its r-1 cusp local groups admit actual connectors in one common normal tube of the smooth curve, and these based groups generate G=pi_1(C^2 minus C_p).

**K.** Such a C_p cannot be the complete reduced nonproper divisor of a polynomial plane Keller map of degree mu>1.

Projection coincidences are allowed: different nodes, or a node and a cusp at different curve points, may have the same p-value. Higher intrinsic singularities, a cusp lying on another branch, and higher-place/infinity classes are not claimed.

A pair q'=A p' with deg A=1 and nonzero leading coefficient is reduced to this form by an affine target shear and scaling; target translations are harmless.

Inputs read on main through `56d5d46a11f1cd4ed5ec48931c6efa1c6501594d`:
- `research/connector-20260923/ray-separation.md` at `edf485c4`: new all-degree (R'') proof, author level, 312 exact algebra checks.
- `research/coord-20260922/w6r1-graph-dual-clean-star/{proof.md,review-opus/review.md}`: the symmetric-star construction and its scoped review. Sections 1-3 below spell out the remaining transport rather than asserting a generic-base-point adapter.
- `research/frontier-global-20260920/C/284-heavy-r1-tube-frame-repair.md` and `285-luna-review-heavy-r1-tube-frame-repair.md`: independently passed actual-tube source consumer.
- `research/unblock-round-20260920/torsion/review-foundation-b-opus/review.md`, section 3: ordinary coprime non-graph-dual curves were already treated. Do not count them as new exclusions from this packet.

The mathematical addition is the all-degree graph-dual exception, using the new ray inequality and an explicit marked transfer. The ordinary topology and common-frame transfer in this packet still need independent review. This is not a claim of a new literature result; novelty outside the repository is unassessed.

## 1. The symmetric protected star, including odd degree

Take p_*(t)=t^r-r t and q_*(t)=r/(r+1)t^(r+1)-r t^2/2. Its critical parameters are zeta with zeta^(r-1)=1; its cusp values are (1-r)zeta. Every critical parameter is simple, and q_*'=t p_*' makes the image an ordinary cusp there.

The real-arm theorem in `ray-separation.md` proves that the two carried real branches are joined by a segment which meets no other puncture, for every r and every 1-r<x<0. It also excludes any other sheet at the actual cusp point. Rotation sends this statement to every cusp ray. A collision of other punctures can be detoured with support disjoint from this segment. This does not require other collision clusters in the same projection fibre to be absent.

Let rho=r^(1/(r-1)) and Y=r(r-1)rho^2/(2(r+1)). At x=0 the parameter roots are 0 and rho zeta, with ordinates 0 and Y zeta^2.

### 1.1 Even r

Squaring permutes the r-1 roots of unity. Thus x=0 is a regular fibre of C_*, and the r-1 transported segments are the distinct radial spokes from 0 to Y zeta^2. They form an embedded spanning star of the r fibre punctures.

### 1.2 Odd r: resolve the paired endpoints before choosing the fibre

At x=0 the parameters rho zeta and -rho zeta have the same ordinate Y zeta^2. These are ordinary nodes: their branch slopes dq/dp are rho zeta and -rho zeta, hence distinct. Different pairs have different ordinates, and none has ordinate 0.

All roots of p_*(t)=x are analytic near x=0, because p_*'(0) and p_*'(rho zeta) are nonzero. Write their ordinates as v_0,v_+,v_- for one opposite pair. Uniformly in a sufficiently small disk,

    v_0(x)=O(x^2),
    v_+(x)=Y zeta^2+rho zeta x+O(x^2),
    v_-(x)=Y zeta^2-rho zeta x+O(x^2).                 (1)

Choose x_0=epsilon with an argument different from arg zeta modulo pi for every pair, and then choose |epsilon| sufficiently small. The two endpoints in (1) are distinct and not collinear with the hub; endpoints from different pairs lie in disjoint angular sectors.

Here is the based arc check. After rotating the ordinate plane by zeta^(-2), the pair is Y+-rho zeta^(-1)x+O(x^2). On the ray x=-s zeta, s>0, the plus-labelled endpoint is the near endpoint. In the linear model Y+-z, a segment from the hub to Y+z meets the other endpoint only when z is positive real. Move x from -s zeta to epsilon through the argument interval avoiding the positive zeta ray. The analogous segment to Y-z can fail only on the negative real z-ray; for the opposite cusp, use the argument interval avoiding the negative zeta ray. These two choices transport the two cusp arcs to the two straight spokes from the common hub to the split endpoints.

For fixed r these are finitely many compact angular intervals avoiding their forbidden ray by a positive angle. The O(x^2) errors in (1) are smaller than the O(|x|) split for sufficiently small |x|. Hence the same nonintersection and arc isotopies hold for the actual branches, not just their linearization. Outside disjoint small disks around the Y zeta^2, different radial sectors remain separated. Inside each disk the two arcs have disjoint interiors. At the reference fibre the resulting arcs are isotopic, simultaneously, to the straight spokes to all r-1 split endpoints. Thus they too form an embedded spanning star.

No uniform numerical bound on epsilon as r varies is required: for each fixed finite r the positive choices above exist. The forbidden set of arguments is finite. The carried parameter is the branch t_0 near 0 throughout the small base disk, so it is the SAME carried sheet for all cusps.

### 1.3 Actual tube basing and generation

Along every chosen arm the carried parameter continues from the common reference sheet to the relevant cusp. Push this smooth curve path a sufficiently small distance in its oriented normal circle bundle. Stop at a regular branch point inside the cusp ball. These are actual common-tube connectors, not arbitrary complement paths subsequently realigned.

The cusp's two-meridian local fibre disk transports to a regular neighbourhood of its spoke. Take all these neighbourhoods to contain one fixed small disk around the hub and one basepoint on its normal circle. Their pairwise intersections can be that punctured hub disk. A regular neighbourhood of the whole star is a disk containing all r punctures. Van Kampen then shows that the based two-meridian subgroups generate F_r of the reference fibre. The fibre map F_r -> G_* is onto by monic Zariski-van Kampen. Their images lie in the cusp local groups with precisely the normal push-off connectors just chosen. Hence those groups generate G_*.

The same statement for r=2 is the one-edge/two-puncture construction, or the direct local-group calculation for the single ordinary cusp.

## 2. Protected certificates survive nearby coefficients

Only finite compact data are used in section 1: the regular reference fibre, the transported spoke disks, a finite union of smooth normalization paths, and disjoint balls about the r-1 cusp points. All other curve branches are separated from these local carriers. Near a cusp this follows from the strict endpoint statement of `ray-separation.md`; away from cusp endpoints it follows by compactness and the real-arm inequality.

Under a sufficiently small change of p, its simple critical parameters persist, and q'=t p' keeps their cusp type A_2. The degree of p remains r. Over a compact set in the x-plane every root of p(t)=x remains uniformly bounded; consequently all r fibre punctures and their local transports vary continuously. Choose the perturbation small enough to preserve the separation from each carrier.

If unrelated singular values coincide in the reference symmetric member, they may separate under perturbation. Their collision disks are outside the protected carried disks, so small detours around the separated values have support outside the transported spokes. A cusp ball can remain disjoint from an unrelated node ball even when their x-values coincide. Thus the argument does NOT assume that a cusp projection value contains no other singular point anywhere else in its fibre.

The resulting common-tube cusp groups have the same embedded-star certificate. Therefore there is an ordinary coefficient neighbourhood of p_* such that every ordinary graph dual in it has property G. No assertion that p_* itself belongs to the generic U_{r,r+1} stratum is used.

## 3. The ordinary coefficient locus and the marked transfer

Normalize p to be monic (simultaneous scaling of x and y does this). Its coefficients form the irreducible affine space V_r=C^r. Let W_r be the locus where C_p has only ordinary nodes and ordinary cusps.

### 3.1 W_r is open and, when nonempty, connected

Its conditions are: p' has simple roots; no critical parameter has the same image as a different parameter; and no three distinct parameters have the same image. When two regular parameters a!=b have the same image, their tangent slopes are a and b, so the intersection is automatically transverse. The cusp is ordinary because, at a root of p',

    p'' q'''-q'' p''' = 2(p'')^2 != 0.

The bad incidences above are algebraic and cannot escape to infinity at bounded coefficients. For the latter assertion suppose p_j(t_j)=p_j(u_j), q_j(t_j)=q_j(u_j), t_j!=u_j, and max(|t_j|,|u_j|)->infinity while coefficients remain bounded. Normalize by that maximum and pass to a limit. The leading degrees r and r+1 force the two nonzero limiting parameters to have both the same rth power and the same (r+1)st power, hence to coincide. But then

    (p_j(t_j)-p_j(u_j))/(t_j-u_j)

has nonzero leading limit r a^(r-1) after scaling, a contradiction. Critical parameters are bounded by the root bound for p'. Limits on the diagonal either remain regular (impossible for collisions) or enter the already excluded cusp/critical degeneracies. Thus, after those conditions are included, the degeneracy incidences are closed; equivalently one obtains the stated Zariski-open locus by elimination. W_r is therefore a nonempty Zariski-open subset of an affine space whenever it contains the curve being tested, and is path connected.

The affine delta total is r(r-1)/2; its r-1 ordinary cusps leave exactly (r-1)(r-2)/2 ordinary nodes. One can also obtain this count from the projective genus formula below. It is constant on W_r.

### 3.2 Why no separate all-degree nonemptiness theorem is needed

For a universal assertion about a particular C_p in W_r, that very p witnesses W_r != empty. Since W_r is dense in V_r, it meets the protected coefficient neighbourhood of p_* from section 2. Choose p_1 in that intersection. There is a path in W_r from p_1 to the specified p.

This does NOT infer nonemptiness from openness. It uses the candidate itself as the witness. If W_r is empty for a degree, the universal exclusion at that degree is vacuous.

### 3.3 Carry the complete based configuration, not just labels

Along a path in W_r, compactify C_p in P^2 and include the line at infinity. There is one point at infinity. In coordinates u=X/Y, v=Z/Y and parameter z=1/t, the curve has u=unit*z and v=unit*z^(r+1). It is smooth there and has contact order r+1 with the line v=0. This embedded local pair has a fixed analytic normal form after a local unit change of v.

The finite nodes and cusps have fixed types A_1 and A_2 and cannot collide along the path in W_r. Locally their parameter points and their normal forms can be followed continuously. Away from disjoint balls about these points and the point at infinity, the compactified curves form a smooth compact family of embeddings. Isotopy extension, glued to the local normal-form trivializations, gives an ambient isotopy of the pair (P^2, C_p union L_infinity) along the path. One can construct it on successive small parameter intervals by lifting the parameter vector field tangent to the smooth curve, using the local normal-form lifts in the balls, and a partition of unity; compactness makes the flows exist on each interval.

Transport the basepoint, ALL cusp balls, ALL whiskers, and the oriented normal tube by this SAME isotopy. It induces an isomorphism of the complement groups carrying each based cusp group to the corresponding based cusp group. The pushed-forward normal disk bundle is an oriented normal bundle of the new smooth curve, and can be chosen as its common tube. Thus the whole generating family is transported together. There is no independent rewhiskering of its entries and no inference from endpoint labels.

The argument allows coincidences of projection values: the distinct curve points have disjoint ambient balls. It requires neither a far-based geometric basis nor the unreviewed near-to-far adapter of the older Theorem T. It transports an actual based tube configuration in the plane.

Property G holds at p_1 by section 2 and hence at the specified p. This proves G.

## 4. Actual-source exclusion

Let C_p be the complete reduced nonproper divisor of an actual plane Keller map of degree mu>1. Let R be the retained set in the common tube, |R|=d, and k=r-1. Apply the reviewed C/284-C/285 consumer to the generating cusp groups K_i constructed above. It gives

    n_i = |R intersect Fix rho(K_i)|,
    sum_i n_i = (k-1)d+1,
    |R intersect intersection_i Fix rho(K_i)| >= 1.

Since the K_i generate G, the source monodromy fixes a sheet globally. The source cover is connected, so its action is transitive; a transitive action of degree mu>1 has no global fixed sheet. Contradiction. This proves K, with exactly the original-source hypotheses of C/284-C/285.

The source and its Keller map have NOT been deformed. Only a topological generating certificate for the specified target curve was constructed by moving through a coefficient family. The Euler identity is applied to the original hypothetical plane source at the end.

## 5. Scope, controls, and review handoff

- Claimed completed scope: ordinary graph duals at every degree, including ordinary members with nongeneric projection-value coincidences. For the notation of R1-clean-chain, this in particular supplies the whole U_{r,r+1} family for every r.
- Not claimed: graph duals with higher unibranch singularities, cusp/other-branch collisions, triple points; arbitrary nonordinary no-fold or fold classes; m'>1; mixed unions; or unrestricted JC2.
- Ordinary coprime non-graph-dual cells were already handled by the separately reviewed torsion/28 mechanism (see foundation-b review). This is not new credit for those cells.
- Dirty canonical straight-arm bases do not contradict the construction: it selects symmetric rays, specified detours, and then transports the entire configuration. Arbitrary arms are not claimed clean.
- The S3 rewhiskering countercontrol of C/284 is avoided by one ambient isotopy transporting the complete tuple and tube, not by independent conjugations after generation has been proved.
- Punctured-plane controls do not satisfy the plane-source Euler equation with right side 1. There is no dimension-free inversion claim.

**Independent reviewer targets:** reconstruct the odd-degree paired split in section 1.2; verify protected-carrier openness at simultaneous but spatially disjoint projection events in section 2; verify the ordinary-locus and one-common-isotopy statements in section 3; then compose only with the exact C/284 scope. The 312 algebra checks in the companion are not a check of these topological arguments. No independent review of this new packet has been performed by its author, and no authoritative green status is asserted.
