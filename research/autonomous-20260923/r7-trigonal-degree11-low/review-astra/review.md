# Independent audit: degree-eleven trigonal tacnode quotient

VERDICT: INDEPENDENT-PASS-WITH-SCOPE.
FIRST BAD BRIDGE: none in the stated scope.

Frozen base: `b22105bf2a23d66b7d0218c7e7dd5e04c1c677d1`.
Candidate patch SHA-256: `a3b0d807005df7d8fd83889b5948835dbadcfe527adbf046580787c1033d9d32`.
Candidate proof SHA-256: `ce44910d05a9feaef4902ee9496560891e207db3d56e6f14d986fae7ac3f1048`.
All twenty candidate/dependency file hashes in freeze.json match the files reviewed; source-hashes.json records them. The patch is reproducibly frozen despite being uncommitted. No authoritative status, index, commit, or push is changed by this review.

## Reviewed scope

The literal complex class has p=t^3+t^2, deg(q)<=11, q'=hp', birational parametrization, and genuinely unibranch image germs of transverse order at least seven at both critical parameters. The classification, the full marked quotient at each of the four tacnodal parameters, and its composition with the pinned saturated actual-source interface pass. For arbitrary transitive finite actions, the inequality D<=0 is proved at the tacnodes only when the two local branch meridians commute. The source exclusion is for COMPLETE irreducible ACTIVE support with the reviewed inactive decorations; it inherits the boundary/saturation premises of the pinned reviews.

## Classification reconstructed independently

The new oracle starts with all twelve coefficients of an arbitrary q, without imposing q'=hp' or importing the author's jet system. It uses the actual local involution exchanging the two roots of p(s)=p(t) near each critical parameter. In the local coordinate t=c+z, its other root is

    s=(-(c+z)-1 ± sqrt(1-2(c+z)-3(c+z)^2))/2,

with the sign chosen so s approaches c. Requiring q(c+z)-q(s) to vanish through degree six produces a rank-six system. Its kernel is exactly the span of 1,p,p^2,p^3,Q,R. This is an independent behavioral jet oracle for the whole linear class. Adding t^4 to R fails the oracle. The graph subspace has parametrization degree three and is properly removed. With a nonzero R coefficient, coprime degrees (3,11) prove birationality; with only Q, use (3,10). Finiteness follows from integrality over C[p].

For q=R+aQ the seventh coefficients in this involution difference are 768(a-55) and -768(a-99). At the respective upgrades the ninth coefficient is -8448. The involution coordinate is not itself the transverse normal form, but its odd vanishing order is invariant and gives precisely A6 or A8.

Independently reducing the raw ordered-pair equations (p(t)-p(s))/(t-s) and (q(t)-q(s))/(t-s), then putting u=s+t, reproduces (3). Critical values of the rational collision parameter a=a(u) give exactly the factors (a-57)(a-97)E(a). Exact resultant checks also reproduce both abscissa evaluations and the abscissa discriminant in (4). Over Q[a]/(E), N has exactly one double root, no higher root, and avoids 0,-4/3,-1,-1/3. Its abscissa polynomial has exactly one double root. At 55 and 99 both residual and abscissa polynomials are squarefree. The extra endpoint preimages at 57 and 97 are verified as actual equalities of p and q.

These facts identify the geometry, not just numerical multiplicities. At the four E-roots the colliding parameters are distinct and noncritical for p; both branches are graphs over x. Since dx/du is nonzero there, the double zero of their difference gives contact two, an A3 tacnode. The other two collisions are transverse and have distinct abscissae. At the diagonal roots the quadratic relation between u-u0 and the local pair separation gives the stated cusp upgrade. All other finite singularities are exhausted by these pair collisions because the normalization is finite and immersion fails only at the two critical parameters. The delta totals are consistently 10: 3+3+4, 4+3+3, or 3+3+2+2. Fixed coprime degrees (3,11) prevent a change at infinity under the small perturbation used below.

## Full marked quotient, including connectors

I reconstruct §4 as a local replacement in a common global van Kampen presentation, not as an inference from a local group alone.

Choose a sufficiently small closed x-disk Delta about the tacnode abscissa. It contains neither critical value of p nor another singular abscissa. Over it the three normalization roots of p(t)=x are analytic single-valued branches. Two q-values are close to the tacnode ordinate; the third is separated uniformly on a small product neighborhood in x and parameter a. A vertical disk containing the pair and missing the third can therefore be trivialized over that contractible neighborhood. The pair's midpoint moves harmlessly inside this disk. The only braid invariant left is the winding of the difference of their two analytic graph functions.

At the special parameter that difference has a double zero, giving sigma^4; near it there are two simple zeros, each giving sigma^2. Choose one external stem to Delta and paths to the two internal disks. All internal path changes act in B2, which is cyclic. Thus both node braids use the same transported pair disk and connector gamma, up to conjugations that leave sigma^2 unchanged. There is no third-strand braid inside Delta. An arbitrary third-strand entanglement along the external stem is retained in gamma, not discarded.

For the left Artin convention of the candidate, sigma(r)=s and sigma(s)=s^-1 r s. Put c=rs. Then sigma^2 acts on r,s by c^-1(-)c, fixes the third generator, and sigma^4 acts by c^-2(-)c^2. Its fixed relations reduce to rsrs=srsr. The sigma^2 fixed relations reduce precisely to [r,s]=1 and imply the sigma^4 relations. Conjugate this entire statement by the same gamma. It is essential that r,s denote the transported pair meridians in this same frame.

Outside Delta, every remaining discriminant point and its lasso stem deforms continuously without crossing another discriminant or Delta. Identifying the fibre group by this transport identifies all the other braid relation subgroups. The monic projection gives the full affine group as F3 modulo these finite braid relations: filling base lassos eliminates base generators, and there is no additional projective infinity relation in the affine complement. Consequently replacing the one tacnode disk by its two node disks changes exactly its local normal relation subgroup, yielding

    G_near = G_special / normal_closure([r,s]).

This is an identity-induced quotient on the common F3, after the stated identifications. The cusp disks and their stems remain outside Delta. Hence it preserves their subgroup images and a positive generic meridian. It preserves the image group and transitivity of every action factoring through it, as well as w and both cusp defects. No independent rewhiskering is used afterward.

The exact free-word oracle verifies the square/fourth-power formulas, third-generator fixation, and conjugacy through a nontrivial connector involving the third strand. This is a separate algebraic check, not a numerical braid continuation or a substitute for the disk/connector argument above. The Artin-four relation alone is weaker: for example r=(12), s=(13)(24) have rs of order four, satisfy rsrs=srsr, and do not commute. The extra quotient premise is necessary.

## Reviewed imports and original-source composition

C244 §1 provides the real simultaneous frame K0=<d,b>, K1=<b,c>, with the three fibre meridians generating the full affine group. This portion does not need its retained-test argument or the existence of a Keller source. C258 §§1–3, as reviewed in C259, transport that frame through the same marked ambient isotopy, preserving the infinity line and the local cusp inclusions. The exact cusp-profile open sets include the A6+A8 upgrade strata as well as A6+A6. The degree-eleven curves meet the required coprime-degree and no-other-nonordinary-singularity hypotheses. C260's source composition is consistent, but its extra retained-set machinery is not needed for this group-level extraction.

In a transitive action on more than one letter, the union of the supports of d,b,c is all letters. The two cusp supports intersect in at least supp(b), of size w, so their union gives mu<=w+delta0+delta1. This applies to the nodal quotient with the unchanged cusp images. The reviewed degree-ten theorem handles the R-coefficient-zero case independently.

The source contract actually needed at the tacnode is the arbitrary-contact branch-factor statement in multi-active-fixed-core §§1–3 and its pinned review, corroborated by the saturated multi-active review and the branch-separation scope of C126. It applies to singular finite normalizers and to smooth analytic branches at tangencies. Distinct branch factors have disjoint supports. Thus the actual tacnode meridians commute, while each of its two smooth branch factors has zero defect. Nodes likewise contribute zero defect. The only defects are the two unibranch cusp defects. Specializing the reviewed same-source equation (4) to one active component gives

    w+delta0+delta1=mu-1-u,

where u counts index-one missing primes and chi(U)=1+u. These inactive costs are retained, not silently set to zero. This yields D=1+u>0 on the original source and contradicts the quotient inequality. No deformed cover is asserted to be a polynomial Keller map; no Euler identity is evaluated on a deformed source.

## Evidence, dependencies, and limits

`timeout 120 python3 .../review-astra/oracle.py` exited zero; oracle.log and oracle-results.json retain the compact exact output. Arithmetic is over Q and the irreducible quartic field. A preliminary development run used structural symbolic equality for a factored expression and failed that assertion; replacing it by polynomial equality gives the exact zero check now in the oracle. This was a checker-expression issue, not a failed mathematical identity.

UNNECESSARY DEPENDENCIES: C244's common retained-test transport and C260's original complete-divisor Euler suffix are not needed once the shared-meridian group frame is extracted. No certified numerical braid run, finite-index search, or local-NG-to-global inference is used for the new quotient.

CONDITIONAL SUFFIX THAT SURVIVES: the topological all-action inequality is independent of Keller existence, conditional only on commutation at a tacnode. The actual-source contradiction additionally consumes exactly the pinned saturated boundary interface. Its premises are not re-proved or weakened by this audit.

NON-CLAIMS: no unquotiented tacnode shared-meridian generation, no unconditional FF theorem for arbitrary tacnode actions, no admission of every surviving mu=10 R7 profile to this polynomial class, no higher-degree exclusion, and no JC2 solution. The three-dimensional normalization control has no supplied plane-curve saturated Euler and branch-separation interface; the dimension-free support inequality does not rule it out.

REOPENING CONDITION: change to the projection, degree bound, endpoint image-unibranchness, a local branch/connector marking, or the complete-active-support source interface. Historical novelty outside the pinned project results is not audited.
