# Independent audit of FF(C25)

VERDICT: INDEPENDENT-PASS-WITH-SCOPE for the all-finite-index support inequality for the specified curve. No universal FF or JC2 claim.

Frozen base: `6b65ff22085d7292e5edbd4bc9c2232b9acfa404`.
Candidate patch SHA256: `14e659470553aceef08c89a4df6053f362ce74e0ec4db6212efbcf539a23bead` (verified).
Frozen marked presentation SHA256: `9e78aa199688875fcea48fe218abe52f9fb5faa7b762e08eff26cba6b2089407` (verified).

## Proof validity

The abstract statement is elementary and correct. Put A=supp(a), B=supp(b), C=supp(c). The two subgroup supports are A union B and A union C. Since a,b,c generate and the action is transitive on more than one letter, A union B union C is the whole set. Thus mu <= |A union B|+|A union C|-|A|, which is precisely D<=0. It does not use the node rule, any relator, faithfulness, a bound on index, or common-tube topology. The identity <c,c^-1 a c>=<a,c> is exact. No arbitrary rewhiskering theorem is being used.

The normalization argument is correct: monicity makes the parameter integral over C[p,q], and the function-field index divides 3 and 5. The derivative and divided-difference computations independently reproduce the two cusps and unique node. At t=0 a transverse coordinate has first odd term of order 5 after removing the quadratic tangent contribution; at t=-2/3 the slope derivative is nonzero, giving order 3. The off-diagonal collision parameters are distinct, neither critical, and have distinct tangent slopes. Finite birationality then exhausts finite singularities.

## Topology and actual curve

I reran Sage 10.9/sirocco braid_monodromy on the exact resultant of the stated p and q, using the audited bm2gap.sage algorithm. This is a fresh computation from the polynomial, not a scan of the saved abstract group. It completed successfully; `topology.log` and `recomputed.g` retain the output. The projection is finite of degree three, with no vertical component; its discriminant events are the two cusps and node. Hence the affine Zariski–van Kampen presentation is the full complement group, with no relation at infinity added. It is not NG.

The fresh fibre basis x,y,z differs from the frozen basis. Its cusp images are <y,z> and <z,k>, where k=z^-1 y^-1 x y z. They contain the common meridian z and together generate x,y,z (recover x=y z k z^-1 y^-1). This independently supplies the actual-curve adapter needed for the inequality.

An explicit change of free basis relates the frozen marking to the fresh marking:

    a=z, b=y, c=y^-1 x y;
    x=b c b^-1, y=b, z=a.

For additional direct verification, the eight frozen relations reduce to the local relations ababa=babab, aca=cac, and [aba^-1,c]=1. The A4 relation is unchanged upon exchanging its two generators. The fresh A2 relation is z k z=k z k; conjugation by z gives z c z=c z c. The fresh node generators are k and k^-1 y k, whose commutation is equivalent to [k,y]=1. Conjugating the frozen node relation by z^-1 gives [y,k]=1. Thus the change of basis preserves all three local relations and all peripheral subgroup conjugacy classes. Redundant fibre relators are the remaining strand relations of these same local braids. This verifies the frozen full-group presentation belongs to the stated curve.

The computational topology certification uses Sage/sirocco's certified continuation implementation and Zariski–van Kampen, not merely a plotted braid or floating sample. It is reproducible computational evidence, not a formally verified topology theorem. The original packet alone did not independently certify its inherited geometry; this review supplies a fresh replay and an explicit marking comparison. Sage's primary documentation specifies the affine complement interpretation and the conjugate-positive decomposition used here: https://doc.sagemath.org/html/en/reference/curves/sage/schemes/curves/zariski_vankampen.html .

## Calibration, controls, and applicability

The saved permutation oracle passes: all eight relations, transitivity, noncommutation, disjoint node supports, and D=0. Its finite action proves sharpness and nonabelianness; it is not the all-index proof.

The hostile NG action with D=1 has an extra stable-letter generator outside the cusp/meridian subgroup, so it violates exactly the generation premise. No assertion that it descends to this full group is made.

For an actual Keller source with complete active support equal to this curve, use the separately reviewed same-normalizer saturated Euler identity D=1+u. The node rule matters at that source adapter, not in the support inequality. Completeness and the original source contract cannot be dropped. The fold-map control is compatible with D=0 because it is ramified and lacks the actual Keller budget. In dimension three there is a complement fundamental group, but no plane-curve incidence/local-branch Euler identity of the reviewed form. The dimension-free finite-set inequality by itself does not exclude the noninvertible 3D control.

## Novelty and boundaries

Within the frozen dossier this removes the index<=7 limit for C25 and gives a direct nonabelian all-action example. I do not certify historical novelty or a new exclusion beyond older ADE results. It does not establish a common-tube frame, universal FF, a general topological transport theorem, any new Keller map, or unrestricted JC2. The group-theoretic proof needs only the displayed shared-meridian generating arrangement, so the permutation example, node relation, and finite-index search are unnecessary to that proof.

FIRST BAD BRIDGE: none within the scope above. Reopen if the curve, marked local subgroup identification, complete-active-support source adapter, or coefficient field changes.

Optional automation note: `timeout 120 sage isomorphism.sage` exited 124 without output. It supplies no evidence; the explicit inverse free-basis and local-relation comparison above is the isomorphism proof. The successful topology replay exited 0.
