# Independent review of the two-A6 trigonal class

VERDICT: INDEPENDENT-PASS-WITH-SCOPE.

Frozen base: `4e601b78827b83f23b7fc3112a83a352ccf6854a`.
Candidate patch SHA256: `2667e1076df18c73c0e0b1d75bee513f663596c2b3e0436f5a2548eb898bdc07`.
All candidate and dependency hashes in the author freeze.json were verified by oracle.py before review. No authoritative state, commit, or push is part of this review.

REVIEWED SCOPE: over C, the literal class p=t^3+t^2, deg(q)<=10, q'=hp', birational parametrization, and transverse cusp orders at least seven at both critical parameters. All such curves are polynomial-target-equivalent to the displayed Q curve. Its full affine complement has the marked shared-meridian generation needed for D<=0 in every transitive finite action of degree greater than one. This gives exclusion only through the separately reviewed complete irreducible active-support source contract.

FIRST BAD BRIDGE: none in this scope.

## Algebra and independent oracle

The four Taylor constraints in the candidate correctly suppress the first odd transverse coefficients at orders three and five. Elimination of even terms is triangular because p-p(a) has a nonzero quadratic coefficient. The remaining h space is exactly the displayed four-dimensional space. Integrating adds the constant term; the coefficient of Q is c7/1620. The graph case lambda=0 is not birational and is rightly excluded. For lambda nonzero the function-field degree divides both 3 and 10. Monicity of p makes the map finite, so it is the normalization.

I independently reconstructed this classification by a different linear system, retained in oracle.py. For the two roots s,t in a local p-fibre, u=s+t satisfies st=u^2+u and (s-t)^2=-u(3u+4). Near either diagonal collision, u-u0 has order two in s-t. Cusp order at least seven says q(s)-q(t) vanishes to order at least seven, so its divided difference must be divisible by u^3(3u+4)^3. Starting with an arbitrary degree-ten q, rather than h or the author's Taylor equations, this gives a rank-six system on eleven coefficients. Its kernel has exactly the independent basis 1,p,p^2,p^3,Q. This verifies the complete class, not selected examples.

The author's local and collision checker was also replayed successfully. I checked its formulas: the first odd coefficients are 384 and -384; the off-diagonal collision roots are the three simple roots of (3u+2)(6u^2+8u+3). Their abscissae are distinct and avoid both cusp abscissae. The nonzero slope-difference quotient at all three roots proves transverse nodes. Finiteness and normalization exclude further affine singularities. Thus the class has exactly two A6 cusps and three ordinary nodes.

## Fresh full-complement computation and warning

The fresh command was the candidate's bm2gap.sage invocation with output prefix review-astra/recomputed, under timeout 120. It exited 0; topology.log and recomputed.g retain its results. Every presentation line after the filename-dependent first line is identical to the frozen a6a6.g. This includes all relators and all five marked events, not only the event histogram.

The fresh run also printed `Singularity detected. Abort Sirocco`. This is not hidden. The installed Sage 10.9 zariski_vankampen.py, followstrand lines 567–581, calls certified contpath/contpath_mp inside a try block and on an exception recursively retries with doubled precision. The warning therefore does not imply the entire braid computation aborted. Here the subsequent complete return, all five event outputs, successful exit, and exact fresh presentation reproduction support the completed computation; an incomplete run with the warning alone would not do so. The review freeze pins the installed continuation source as well as the replay outputs. A preliminary direct Python import without sage.all failed on an import-cycle error and supplied no evidence; it was unrelated to the successful sage replay.

Projection to x is finite of degree three: the resultant has constant nonzero leading coefficient in y. No vertical components or escaping finite fibres are omitted. Affine Zariski–van Kampen therefore uses the three fibre meridians and all five finite discriminant braids; no projective infinity relation is added. The independently verified singularities give exactly the observed two exponent-seven and three exponent-two events. Counts alone do not certify conjugators; the certified braid replay supplies them.

The two actual cusp generator lists are (c,c^-1 a c) and (b,c). Consequently their images are exactly <a,c> and <b,c>, share c, and together generate the entire presentation group. There is no change of basis needed in this fresh replay. Local marking uses the right Artin action: if beta=gamma alpha gamma^-1, the transported local generators are x_j acted on by gamma^-1. This agrees with the audited pipeline and the conjugate-positive decomposition. Sage's primary documentation for braid_monodromy and conjugate_positive_form was checked: https://doc.sagemath.org/html/en/reference/curves/sage/schemes/curves/zariski_vankampen.html . This remains exact-computation-scoped computational topology, not a formally verified implementation theorem.

## Support argument, source interface, controls

For any finite transitive action, let A,B,C be the supports of a,b,c. Their union is all sheets because they generate and a transitive action of degree greater than one has no globally fixed sheet. The cusp supports are A union C and B union C, with intersection containing C. All three meridians belong to the same irreducible curve and have common support cardinality w. Inclusion-exclusion gives mu<=w+delta0+delta1. No node rule, relator simplification, finite-index bound, or common-tube rewhiskering premise is needed in this set argument.

The exact polynomial target shear and scaling preserve the ambient pair, meridians, and local subgroup conjugacy classes. This transfers the inequality to the full classified family. The separately reviewed Theorem E supplies D=1+u for the same actual cover only when this is the complete irreducible active support with the reviewed inactive decorations and saturation. Nodes have disjoint local branch supports there and contribute no unibranch defect. Singular finite normalizers are allowed by that interface. Hence the conditional source exclusion is valid; no arbitrary permutation action is manufactured into a Keller source.

The hostile NG model contains a stable letter outside its meridian/cusp subgroup. It therefore fails precisely the generation premise supplied by the full complement calculation. Its D=1 is no counterexample. No explicit rewriting of an arbitrary NG convention is required. In dimension three the complement group exists, but the plane-curve incidence and local-branch Euler identity are unavailable; the dimension-free support inequality does not exclude that control.

UNNECESSARY DEPENDENCIES: node relations and finite scans are unnecessary after the actual marked generation is established. C25 is a calibration and pipeline precedent, not a logical premise for the elementary set inequality. The independent classifier provides a direct alternative to the Taylor elimination.

NON-CLAIMS: no universal trigonal theorem, no producer placing every live mu=10 7.7.7+7.7.7 profile in this degree-ten class, no historical novelty certificate, and no unrestricted JC2 result. The scoped extension beyond C25 is the new literal two-A6 class and its full-group marking; older exclusions may overlap.

REOPENING CONDITION: a changed q-degree bound, projection, cusp hypothesis, marked subgroup adapter, coefficient field, or complete-active-support source contract requires a new scoped review. Higher degrees remain open.
