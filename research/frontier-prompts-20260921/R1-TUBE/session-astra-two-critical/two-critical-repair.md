# Two-critical projection programme: realification survives, general transport is OPEN

2026-09-21. **CORRECTION / OPEN GEOMETRIC GAP.** This status supersedes the AUTHOR-PROOF CANDIDATE header at commit 31395070a6c4fc0e76cd334ac8523f672022e283. The original detailed draft remains at that immutable revision; its Section 2 must NOT be consumed as a theorem. No independent review is claimed.

## 1. Exact unsupported step found during further discovery

The withdrawn draft considered Q=t^(n-1)(1+t), a cusp cluster of n-1 punctures, and one outside real puncture. It tried to transport the whole cusp subgroup across arbitrary real projected nodes by keeping an outside cut in a thin real strip.

The difficulty is a node of TWO NONREAL CONJUGATE SEED punctures. They can approach the real line on the outside-cut side of the outside puncture. The cut may then separate the two local branches, so the intersection of the seed disk with the node disk need not be connected. Rerouting the cut around this pair is not automatically an automorphism of the old based seed subgroup: a transported meridian can acquire conjugation by the outside meridian. The node relation only says that the ACTUAL locally based pair commutes; it does not identify that pair with the previously chosen seed basis.

This is a real missing geometric bridge, not an independently proved counterexample to the broad two-critical theorem. The claim that arbitrary internal seed-pair nodes can be discarded has been withdrawn. The proposed two-outside extension has the same problem and is likewise not established.

An exact algebraic warning is already visible in S4. Put a=(12), b=(13), c=(14), let H=<a,b>, and let b'=c*b*c^-1=(34). Then [a,b']=1, but H has order 6 while <a,b'> has order 4 and is not contained in H. All three original generators are transpositions and <a,b,c>=S4 is transitive. Thus a local commuting relation does not by itself preserve the old based subgroup when the node's connector crosses the outside cut. This is an abstract based-group control, not a polynomial curve or a Keller source.

## 2. What remains proved at author level: a marked realification lemma

Fix n>=3 and ell>=2 coprime, Q=t^(n-1)(1+t), and a monic p of degree ell. Assume its finite birational image has one bad unibranch point at t=0, only nodes elsewhere, and the other Q-critical point has a globally smooth image. Then the original pair has a marked ambient deformation, including the line at infinity, to a real p in the same fixed projected-characteristic/nodal stratum. This is a topological realification result, NOT local generation.

Here are the exact algebraic and topological ingredients, with the full argument retained in Sections 4--6 of the immutable draft.

Put m=n-1, z=t(1+t)^(1/m), Q=z^m. For p=sum a_j t^j the projected Puiseux coefficients are real affine-linear functions

    c_k(p)=sum_{1<=j<=min(ell,k)} a_j (j/k) binom(-k/m,k-j).

The original projected characteristic is imposed by finitely many real-linear vanishing equations, followed by nonvanishing at each successive gcd-dropping exponent. Their solution space W is the complexification of a nonempty real affine space. Intrinsic semigroup exponents must not be confused with this projected characteristic: for p=t^4+2t^3+4t^2 and Q=t^4(1+t), the latter is (4;2,5), although the intrinsic semigroup is <2,7>. The exact coefficient c_5=-7/4 is not zero.

The divided-difference resultant R_p has constant nonzero leading coefficient and degree (n-1)(ell-1). Its order M at zero is fixed by the projected characteristic:

    M=sum_{zeta^m=1,zeta!=1}(beta(zeta)-1).

Write R_p=t^M D_p. The conditions p(-1)!=p(0), the characteristic nonvanishings, D_p(0)!=0 and Disc(D_p)!=0 define the exact residual-nodal open set. Requiring p'(c)!=0 and D_p(c)!=0, c=-(n-1)/n, makes the other fold globally smooth. Squarefree residual roots are unique transverse pairs by the finite-free multiplication/resultant length argument. These are real-defined algebraic nonvanishing conditions, and the original p belongs to this open U.

Thus U is a nonempty Zariski open subset of W, has a real point, and is path connected. Along a path the cusp characteristic, number of ordinary nodes and infinity pair stay fixed. At infinity the orders are max(n,ell)-min(n,ell) and max(n,ell), which are coprime, with fixed contact to the infinity line. The local point-blowup resolution has analytic labelled centres; horizontal fields tangent to the resulting relative normal-crossing divisor give proper resolved trivializations. Preserving every exceptional fibre and the infinity line permits descent through blowdown to a homeomorphism of (P2,C union line at infinity). Positive normal disks, tubes and local group inclusions are carried by that same homeomorphism.

Primary comparison inspected: Parusinski--Paunescu, Advances in Mathematics 309 (2017), 254--305, DOI 10.1016/j.aim.2017.01.016, Theorems 2.1--2.2, with their reduced-discriminant coordinate-power-times-unit hypothesis. Their local trivialization theorem is not substituted for the global infinity/blowdown check just described. Historical novelty and independent verification of this adaptation remain pending.

## 3. What the source consumer still says, conditionally

IF a cusp local inclusion has actually been proved surjective, it can be rewhiskered into the actual tube because there is only one bad local group and conjugating the whole G leaves it G. C/284--285 then gives n_1=1 and n_1=|R intersect Fix(rho(G))|, contradicting transitivity for mu>1.

The missing antecedent is local surjectivity; marked realification alone does not establish it. No deformed polynomial Keller map is asserted. The original finite normalization, original sheet set and complete divisor must remain the objects to which the consumer is applied.

## 4. Replacement under active construction

The rigorous replacement isolates a **fixed separated seed disk before crossing any node**, and places all new nodes inside that disk. This avoids the disconnected node-disk intersection above. The all-degree family

    p_a=t^m+a*t^(m-1),   Q=t^m(1+t),   m>=4,

has such a region for sufficiently small nonzero real a. Its nodes can be located uniformly by the exact partner equation

    a=(1-z^m)^2/((1-z^(m-1))(1-z^(m+1))).

After a=b^2 they approach the cusp with distinct leading parameters t/b satisfying (t/b)^2=-1/zeta for zeta^m=1, zeta!=1. Hence all nodes lie in the seed region, while the other projection root remains near -1. A clean final real fold corridor exists outside this region. Extending to all admissible complex a uses a connected one-parameter fixed-profile stratum. This replacement is written separately in `separated-family.md`; it does not rely on the withdrawn real-frontier lemma.

The (5,11) boundary control in `multi-fold-boundary.md` still refutes universal AFFINE one-outside forcing. Its two-outside projection is only a next target, not an established source exclusion from this packet.

## 5. Authority

The universal R1 tube producer remains OPEN. The broad two-critical source theorem remains CONDITIONAL/OPEN. The realification result and exact polynomial controls are author-level pending independent review. The narrower separated-family theorem has its own proof and review status; it cannot promote the parent.

Correction written against fresh main a3806873b233ad5e0a35467ebb4a55f90c73cc28 using the existing blob b037a1645b728cf77dfaf974680733bc7d5ecdc1. This is an author-found repair, not a fresh independent review PASS.
