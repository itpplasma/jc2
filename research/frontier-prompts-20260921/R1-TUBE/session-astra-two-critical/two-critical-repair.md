# A two-critical projection repair: one local group in the actual tube

2026-09-21. AUTHOR-PROOF CANDIDATE; fresh independent review required.
This is a uniform proper subclass theorem, NOT closure of the universal R1 producer. The particularly delicate new step is the based real-frontier lemma in Section 2; its proof must be independently reconstructed, not inferred from its title or from the successful algebra checker.

## 0. Exact theorem and source scope

Fix integers n>=3 and ell>=2 with gcd(n,ell)=1. Put

    Q(t)=t^(n-1)(1+t),      c=-(n-1)/n.

Let p in C[t] be monic of degree ell, and let C be the reduced image of (Q,p). Assume:

(A) the image of t=0 is a genuinely singular unibranch point, with no other normalization preimage;
(B) every other finite singularity of C is an ordinary node;
(C) the image of t=c is SMOOTH, not merely an immersed branch at a node.

**Theorem T (author candidate).** The local complement group at the point from (A) surjects onto G=pi1(C^2 minus C). Consequently, for any actual polynomial Keller source having C as its COMPLETE reduced nonproper divisor and field degree mu>1, the single bad-point group may be based by a path in the actual normal-circle tube and its permutation image equals rho(G). C/284--285 then gives a contradiction.

The assertion is uniform in both integers, the Puiseux characteristic, all complex coefficients, and every nodal profile allowed by (A)--(C). Canonical R1 is not required for Theorem T; in particular it covers every canonical R1 member in this class. It does NOT assert that every surviving R1 member has such a projection. Legal affine parameter/target changes giving this displayed form are allowed. Changing a target topologically below is not claimed to produce a new polynomial Keller map.

Monicity of Q makes the normalization finite. Coprimality makes it birational: [C(t):C(Q,p)] divides both n and ell. Thus the normalization is the stated A1, not an unproved parametrization degree. The reduced image equation for projection Q is monic in the other target coordinate of degree n, since [C(t):C(Q)]=n. The integer n is a coordinate-projection degree, NEVER the Keller field degree mu.

Condition (A) implies p'(0)=0 and p(-1)!=p(0). Condition (C) requires p'(c)!=0 AND no other parameter with the same (Q,p) value as c. The second condition must not be dropped.

## 1. The real projection geometry

First take p real. Let v=Q(c)=(-1)^(n-1)(n-1)^(n-1)/n^n and let I be the open real interval between 0 and v. Q'=t^(n-2)(nt+n-1), so Q has no critical value in I.

For x in I there are two real roots t_out(x),t_in(x) in (-1,0), with

    -1 < t_out(x) < c < t_in(x) < 0.

As x approaches 0, t_out approaches -1 and t_in approaches 0. As x approaches v the two coalesce at c. For even n these are the only real roots; for odd n there is one additional positive real root. All remaining roots occur in conjugate pairs. These statements follow directly from the derivative signs on the intervals cut out by -1,c,0.

At a sufficiently small regular x near 0, n-1 roots lie near 0 and their p-values lie in a small disk D inside a local representative of the cusp germ. The last p-value lies near p(-1), outside D. The first n-1 punctures will be called the seed punctures and the last the outside puncture. This is a geometric puncture cluster, not a choice of abstract generators.

The outside puncture p(t_out(x)) stays real. An ordinary collision involving it can only involve another REAL normalization root: collision with a nonreal root would also involve its conjugate, giving three distinct preimages, contrary to (B). A nonreal normalization root can have real p-value only at a collision with its conjugate. Such a collision is a node of two seed branches. Other nonreal collisions are also between seed branches, with their conjugate node at the same real x if appropriate.

At c, Q''(c)!=0 and p'(c)!=0. By (C) its image has no extra branch. Thus the last collision is an isolated simple smooth fold between the outside puncture and one seed puncture. In a sufficiently small terminal interval, its actual vanishing arc is their short real interval: every other p-value is separated from the fold point. Conditions (A)--(C), rather than an abstract transposition count, establish this geometry.

## 2. Based real-frontier transport modulo actual node relations

Here is the extra assertion beyond the disk-overlap consumer of C/280. All groups in the following argument are mapped into the ONE actual global complement G using the root-bound section and the specified base paths.

**Real-frontier lemma.** In the situation of Section 1, let H be the image in G of the initial punctured seed disk D. At a regular fibre immediately before the terminal fold, a geometric meridian basis can be chosen such that all seed meridians have image in H, generate H, and the remaining meridian is the outside meridian. Moreover the two meridians at the terminal fold can be chosen in the same basis, adapted to the short real vanishing arc.

**Proof.** Subdivide I at the finitely many projected nodes. Multiple nodes over one real value have disjoint small target disks; treat them in these separate disks. On compact subintervals avoiding these values, real punctures have a fixed order, while each nonreal p-value stays in an open half-plane. All nonreal punctures are seed punctures.

Use a large fixed fibre disk and a basepoint on its boundary. A thin horizontal strip contains the real punctures and is disjoint from the nonreal ones on each such compact subinterval. Straighten the motion of the ordered real punctures by an increasing real homeomorphism, extended across this strip. Real stems and their small detours can be continued by this same homeomorphism. The remaining motion is supported in the upper and lower half-planes, outside a thinner real strip. It concerns seed punctures only.

To make the subgroup assertion explicit, draw a cut from the outside puncture to the boundary, within the thin strip, bypassing other real punctures by small arcs. The complement of a regular neighbourhood of this cut is a disk containing precisely the seed punctures. At the initial fibre choose the cut so this disk retracts to the original seed disk with empty collars. Its based punctured-disk group is the initial seed group, not an arbitrary conjugate. Motion supported above or below the strip is disjoint from the cut. It induces only automorphisms of this entire seed punctured-disk group. Ordered real motion carries the cut and its bypasses without crossings. Hence the image H is unchanged across a chamber. Internal braiding of the nonreal seed punctures is allowed; no individual seed meridian is asserted to stay fixed.

It remains to compare chambers at a node. Take the actual small target disk containing its colliding pair and a consistently chosen small semicircle around its projection value. Since Q is unramified at both normalization parameters in the open interval, both local branches are graphs. Ordinary transversality makes their difference have a simple zero. The open semicircle gives a supported half twist of this pair; closing it gives the actual nodal full twist. Use stems outside that disk. With tracked normalization labels, the open half twist either leaves a meridian unchanged or conjugates it by the other colliding meridian (with the inverse variant for the other convention).

If the pair consists of seed punctures, every such change is within their seed group. If the pair consists of the outside puncture and a seed puncture, both are real and adjacent at the collision. The local node relation in G is [a,b]=1 for these SAME based branch meridians. It kills the open-detour conjugation of the tracked seed meridian by the outside meridian. Conversely the inverse detour gives the reverse containment of the two seed images, so their images are equal, not just contained in a larger subgroup.

When a seed-pair node lies on the chosen strip cut, reroute the cut along the boundary of that pair disk before taking the detour. The comparison word involves only the two seed meridians and therefore preserves their whole subgroup. For an outside/seed node the cut endpoint follows the labelled outside branch; the only change to the seed group is exactly the preceding conjugation, killed by the node relation. All other stems avoid the supported disk and are unchanged. Simultaneous disjoint node disks cause commuting supported modifications. This proves the chamber induction using actual based paths.

Near the terminal fold the outside puncture and its seed partner are isolated from every other puncture. Choose the endpoint of the strip cut on the outside side of this pair, and choose the meridian stems in their small disk adapted to the short real interval. The preceding construction permits these local choices: changes among seed stems are internal seed automorphisms, and the outside cut has been carried with its recorded nodal comparisons. A basepoint moved into the overlap with this two-puncture disk conjugates the WHOLE configuration simultaneously. This does not independently rewhisker a selected local group. The resulting basis has exactly the asserted property. QED.

**Why the hypotheses matter.** A complex outside puncture can wind around the seed cut without crossing the real discriminant. The above half-plane argument then fails. Likewise, in the absence of the actual node relation, an outside/seed half twist need not preserve the seed subgroup. C/295's arbitrary twisted-tree control is therefore not covered by this lemma. The proof does not use normal generation or a finite permutation fingerprint.

## 3. Finish the real local-generation proof

At the final fold let a be the seed meridian and b the outside meridian in the basis of Section 2. The local smooth-fold chart, transported along the actual terminal real vanishing path, gives a=b in G. The associated two-puncture disk and the seed disk can be taken to overlap in a disk containing just a; their union contains every puncture. Equivalently apply ordinary van Kampen to these two disks in this common frame. Before imposing the fold relation, the fibre group is generated by the seed group and b. After it, its image equals H.

For completeness, the monic affine fibre-surjection used here is the direct fixed-polynomial statement. Over the complement of the finite discriminant, the curve complement is a punctured-line bundle. Over a disk containing all relevant base values, the monic root bound supplies a section outside every puncture. When the exceptional fibres are restored, its base loops contract, and the generic fibre group surjects onto the full affine complement group. No universal coefficient-space group is substituted for this member. This is the proof used in C/267 and C/280.

Thus G=H. Since the initial seed disk lies in a local representative at the cusp, H is contained in its local group image. That local image is consequently G. All later node fibres, other discriminant values, and infinity can only impose additional relations in this argument; none is discarded in the source ledger.

## 4. A real-defined linear space for each complex Puiseux profile

Now p may be complex. Put m=n-1 and use the convergent local coordinate

    z=t(1+t)^(1/m),       Q=z^m,

with the unit root having constant term 1. Its inverse t=t(z) has real coefficients. For p(t)=sum_{j=0}^ell a_j t^j, a_ell=1, write

    p(t(z))=sum_{k>=0} c_k(p) z^k.

For k>=1 the exact coefficient formula is

    c_k(p)=sum_{1<=j<=min(ell,k)} a_j*(j/k)*binom(-k/m,k-j).

This follows from formal change of variable in coefficient residues, or Lagrange inversion. In particular every c_k is a real rational affine-linear function of the free coefficients of the monic p.

Take the ORIGINAL projected characteristic sequence (m;beta_1,...,beta_g): starting with e_0=m, beta_i is the first exponent with nonzero coefficient not divisible by e_{i-1}, and e_i=gcd(e_{i-1},beta_i), ending at e_g=1. Finiteness/birationality makes the local parametrization primitive, so this terminates. Impose all the finitely many preceding vanishing equations and require c_(beta_i)!=0. Terms whose exponent is divisible by the current gcd are unrestricted.

Let W be the affine space defined only by those vanishing equations and a_ell=1. They are real affine-linear equations, and the original complex p is a solution. Therefore W is the complexification of a nonempty real affine space, including the zero-dimensional case. The exact projected characteristic is a Zariski-open condition in W. This is NOT an assertion that arbitrary equisingular moduli spaces are connected.

A nongeneric projection must use its own characteristic sequence. For the normalized control p=t^4+2t^3+4t^2, Q=t^4(1+t), the projected sequence is (4;2,5), although the intrinsic semigroup is <2,7>. Indeed c_2=4, c_3=0, c_5=-7/4. Confusing the intrinsic exponent 7 with the exponent for the Q-projection would impose a false vanishing equation. The coefficient checker explicitly tests this distinction.

## 5. The exact nodal locus is a real-defined Zariski open set

Define the divided-difference resultant

    R_p(t)=Res_u((Q(t)-Q(u))/(t-u), (p(t)-p(u))/(t-u)).

Its degree is (n-1)(ell-1) with nonzero constant leading coefficient independent of the lower coefficients. To see this, take the highest homogeneous terms: the ratio product over the nontrivial n-th roots of unity is nonzero because gcd(n,ell)=1. In particular no collision divisor escapes to infinity when coefficients stay bounded.

Near t=0, the m-1 companion roots are t(zeta z), zeta^m=1, zeta!=1. The remaining Q-root approaches -1. Under p(-1)!=p(0) its contribution is a unit. The product formula for the resultant gives

    ord_0 R_p = M = sum_{zeta^m=1, zeta!=1}(beta(zeta)-1),

where beta(zeta) is the first characteristic exponent not fixed by that zeta. This M is determined by the fixed projected characteristic. Thus on W,

    R_p=t^M D_p,

with polynomial coefficient functions for D_p; the lower coefficients vanish identically on W because they vanish on its nonempty exact-characteristic open subset. On that subset, D_p(0)!=0.

Require in addition

    p(-1)!=p(0),   p'(c)!=0,   D_p(c)!=0,
    D_p(0)!=0,    Disc(D_p)!=0.

For a constant residual polynomial use discriminant 1. These conditions, together with the characteristic nonvanishings, define a real-defined Zariski open U in W.

Here is the exact interpretation of the residual discriminant test. Away from t=0 the parametrization is immersive if p'(c)!=0, because Q' has no other zero. Both divided differences have constant nonzero leading coefficients as polynomials in u, so the first defines a finite free algebra over the t-line. The resultant is the determinant of multiplication by the second in this algebra. At a root t0, its order is the length of the local cokernel, summed over the partner points. A simple residual root therefore has one partner, with intersection length one. The partner is not t0 (that would require Q'=p'=0), and the divided-difference Jacobian is a nonzero multiple of

    Q'(t0)p'(u0)-p'(t0)Q'(u0).

Thus it is exactly one transverse ordinary double point. Conversely an immersed transverse pair with no third preimage contributes a simple root at each of its two parameters. This proves equivalence with the stated residual nodal condition, not merely a generic nodality assertion. D_p(c)!=0 excludes a node containing the fold parameter, which is why (C) is a genuine extra hypothesis.

The original p is in U by (A)--(C). Hence U is nonempty. Its real points are nonempty because W(R) is Zariski dense in W, and the excluded algebraic subset is proper and defined over R. A nonempty Zariski open subset of a complex affine space is path connected. Therefore choose a real p_R in U and a piecewise analytic path in U from the original p to p_R. Every point of the path retains the exact cusp characteristic, only ordinary residual nodes, and a globally smooth other fold. The residual degree is constant, so the number of nodes is constant as well.

## 6. Marked ambient transport, including the line at infinity

We need transport of local inclusions, not an unmarked group isomorphism. Along the path in U the cusp has fixed projected characteristic; the nodes are simple and remain disjoint, and their normalization preimages may be labelled along the interval. At infinity the projective parametrization has one point. Put N=max(n,ell), L=min(n,ell). In the infinity chart the two orders are N-L and N, which are coprime. Its characteristic and its contact N with the line at infinity stay fixed, with nonzero leading coefficients.

Follow the point-blowup resolution of each parametrized branch and of the pair with the infinity line. Locally in the coefficient path, the next centres are analytic sections: the fixed characteristic nonzero coefficients prevent a change of the Euclidean/Puiseux resolution pattern. At nodes one blowup separates the branches. Label the centres along the interval, shrinking parameter neighbourhoods so distinct centres do not collide. This produces local families of smooth proper resolved surfaces with relative normal-crossing divisors, including every labelled exceptional component and the infinity divisor.

A horizontal vector field tangent to every divisor component and crossing stratum exists in normal-crossing coordinates; patch the local lifts by a partition of unity. Properness integrates it over a small parameter interval. Its flow preserves the exceptional fibres as labelled unions. It therefore descends through the blowdowns to a homeomorphism of the pair (P2, C union line at infinity). Concatenation along the compact path gives an ambient homeomorphism h from the original affine pair to the real pair. It continuously carries the complex-oriented normal disks, hence positive meridians, the normal-circle tube and all local complement inclusions.

Primary literature check: Parusinski--Paunescu, *Arc-wise analytic stratification, Whitney fibering conjecture and Zariski equisingularity*, Advances in Mathematics 309 (2017), 254--305, DOI 10.1016/j.aim.2017.01.016, Theorems 2.1--2.2. The primary full HTML was inspected on 2026-09-21. Their local input is an analytic polynomial family whose reduced discriminant is a coordinate power times a unit; our fixed characteristic and nonvanishing coefficients give precisely constant local Puiseux/contact data. Their theorem is only a local comparison here: the infinity marking and the global blowdown argument above still have to be audited. No inference from their theorem alone to an arbitrary global family is made.

The earlier repository analogue C/258--260 uses this strategy for two trigonal endpoints. Here the new input is the arbitrary projected characteristic expressed by the displayed real-linear coefficient formula, plus the single-outside real-frontier argument. Historical novelty has not been established.

## 7. Pull back to the ORIGINAL source and the actual retained tube

Section 3 gives surjectivity of the cusp local inclusion on the real member. Pull the local ball and its based inclusion back by h. This proves that the original cusp local image is all of its original G. No holomorphic or polynomial source on the real member is postulated. The original finite normalization, original sheet action, missing/retained data and source Euler counts are unchanged; h is only used to find based paths on the original target.

There is only ONE bad unibranch point in this theorem. Choose a basepoint in the actual normal-circle tube P of C_smooth, a local tube basepoint near the cusp, and any connecting path inside P; P is connected. Replacing the previously obtained connector by this path conjugates the single local image in G. Since that image is G itself, it remains G. This is precisely why the manoeuvre is legitimate here and does not repeat C/285's failed independent rewhiskering of several proper local subgroups.

Use this actual tube connector in C/284--285. With N arbitrary nodes and k=1, the original-source equality is

    n_1 = (k-1)d+1 = 1,
    n_1 = |R intersect Fix(rho(K_1))|.

But rho(K_1)=rho(G), and the actual complement cover is connected and transitive on mu>1 sheets, so Fix(rho(G)) is empty. Contradiction. This composes on the original polynomial Keller source and its COMPLETE divisor, not on an abstract action or a deformed polynomial pair.

## 8. Exceptions, controls and the precise remaining frontier

The proof includes coincident projection values of distinct nodes by disjoint supported disks. Nodes at the terminal critical value but away from the smooth fold point do not alter its local chart or terminal arc. A node AT the fold point is expressly excluded by (C); this case is not called smooth merely because p'(c)!=0. The cusp is isolated from the other Q=0 root by (A). Zero-dimensional coefficient strata, higher Puiseux characteristics, ell>n, and a smooth infinity branch when N-L=1 are included by the same arguments.

The theorem does not cover nonordinary multibranch finite singularities, noncoprime total coordinate degrees, reducible complete support, a nonbirational parametrization, or projections with several outside roots. The source degree-one case is not an input and is not reproved here.

Control `proof.md` is in this class after t -> t/2 and target scalings, although it refutes saturation for its other projection. All n>=3 also admit the pure cusp calibration p=t^(n-1), for which a target shear gives the familiar monomial cusp. For odd n>=5, p=t^(n-2) gives an infinite nodal calibration with cusp semigroup <n-2,n-1> and (n-3)/2 ordinary nodes; the partner of a node parameter is -1-t. Finite executed instances test arithmetic only, not the universal real-frontier topology.

FIRST UNRESOLVED IMPLICATION for the assigned parent: every surviving canonical R1 source curve must admit either this geometric form, a proved multi-outside analogue with actual simultaneous tube connectors, or another uniform source obstruction. That existence assertion is NOT proved. A separate boundary control in this lane tests why it cannot simply be replaced by affine two-critical-projection forcing.

## 9. Review contract

Status of Theorem T: AUTHOR-PROOF CANDIDATE, pending independent review. Do not mark it REVIEWED or promote C_20260921_HEAVY_R1_TUBE_FRAME_GENERATION.

Required fresh review gates: (i) the seed-subgroup/cut induction through real and conjugate node crossings, especially the outside/seed case; (ii) the fixed projected-characteristic affine space and resultant-open exhaustion; (iii) simultaneous resolution with the infinity LINE marking and blowdown descent; (iv) source composition with k=1 and actual tube rewhiskering. If gate (i) fails, Sections 4--6 remain a separately useful realification theorem, but the source exclusion must be demoted to conditional.

Frozen baseline for this write: main de646b58cb9eb8169fb73809d2ef7e67a30221fb. The compare from 19609ce84f4c3dbb87d4bd5205d5e5db6dbba400 adds only the disjoint UNION-CORE packet; no cited dependency changed. Independent reviewer availability has not been established; no self-review PASS is asserted.
