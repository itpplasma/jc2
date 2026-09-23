# Fresh independent review: Theorem PIN (R7(v) sole-active, r=3, mu=6, A_6 datum)

## Card
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for (P0)-(P3), the corollary (5 must divide the reduced d, so d=4 and every d not divisible by 5 are excluded), and d=5 at the scope below. There are two corrections, and neither changes a verdict.
- Scope: an actual plane Keller map in the bb7 SA3 datum (Opus IPWS). d is the y-degree on W after triangular moves, with 3 not dividing d.
- Correction 1: the b=+-2 stratum is NOT a tacnode. eta(1)=eta(-2) at b=2, so a smooth branch passes through the A_2 cusp. (P2)(b) excludes this by theory, so the ECS is not needed there.
- Correction 2: "(P0) P^-1(c)=P^1 minus 5 points" uses u=0, which is only proved in (P2). Before that, companion punctures are possible. The theorem as a whole is fine.
- d=5 generic stratum: EXACT-COMPUTATION-SCOPED on one exact engine (author's sirocco), plus my numerical braid oracle on a separate code path (0 reps at 6 values of b). Extending from samples to the whole stratum is standard equisingular triviality of W_b u L_inf. It is not an extra assumption.
- No-go model b=5/2 confirmed on my own code path: 720 transitive reps, all with product type (1,5). The node pair is disjoint, the A_4 pair has support 5 and the A_2 pair support 4, so E=3>2. I checked the node, which the author left unrun.
- Plane input: only (chi) chi(Y)=chi(X)+chi(Z)+u (Theorem A, X=C^2) and the SA3 tight collision (HS3). Controls fail exactly there.
- Dependencies: SA3/MG (Opus IPWS); Theorem A (IPWS); Thm 3/IB (IPWS scope, redundant for (P3)); purity and affine ZvK (standard). [FR] carries no load and I did not check it.
- Base dd735ccc. sha256/16: proof 00ea14365af60887, hurwitz.g f65f139fa3d4f5b8, hurwitz2.g 2ec896f982548b69, oracle.py 673a63298ec98ed9, local.g 55b23c61d2a74fdd.
- Next: d=10, as stated (FIRST GAP). R7(v) stays OPEN. Novelty: registry grep shows no prior record. Not certified.

## 1. (P0)/(P1) Euler budget, reconstructed
Y normal, pi finite of degree 6; by purity pi is etale off Z (companions have e=1 and are disjoint from Z). For generic L={x=c},
Y_c is smooth and connected (transitivity plus ZvK). RH over P^1: chi = 12 - 3*2 - (6-c_inf) = c_inf, so c_inf=2 and g=0.
For every c: chi(Y_c) = 6 + sum_w (n_w-6), with n_w = r_W(w) + 6 - sum_beta|O_beta|. X-points and companion points are etale fixed
points, and Z-points correspond to normalization points (Theorem A: Z^nu=A^1 -> Z bijective, f=1). Each orbit O_beta contains a
beta-meridian's support, so |O_beta|>=3. Pushing chi forward (constructible functions) gives chi(Y) = sum_c chi(Y_c)
= sum_beta (2k-2) + sum_beta (3-|O_beta|) = 2 deg x' - E = 4-E. With chi(Y)=1+1+u (Theorem A: disjoint, homeomorphic to C),
E=2-u. PASS. Correction 2: X_c = Y_c minus (Z u companions), and the "5 points" needs (P2)'s u=0.

## 2. (P2) local analysis, reconstructed
(a) Smooth point with k>=2: G_w=Z, so T' has equal adjacent entries and <a,b> is two 3-cycles, intransitive. PASS.
(b) Collision: SA3 gives r_W=2 and no X-points or companion points, so the orbits are O_1,O_2 of size 3. The local action on O_beta is
A_3, abelian, so all beta-meridians equal tau_beta. A k=2 branch gives the triple {tau1,tau1,tau2}, intransitive. PASS.
(c) x=t^3: w is unibranch with G_w=G, one orbit of 6, E>=3. PASS. So x=t^3-3t, and the critical values -2,2 are distinct.
(d) Each k=2 place: by (a),(b), unibranch of multiplicity 2, i.e. A_2m with braid sigma^(2m+1). The moving orbit is supp a u supp b.
Size 3 contradicts transitivity. Size >=4 at both cusps gives E>=2, hence u=0 and |O|=4. My oracle (grp.py, composition order
opposite to the author's) gives sigma-periods by support {3:[1,2], 4:[3,4], 5:[5], 6:[2]}. So for odd n, support 4 occurs iff 3|n,
and sigma^5 gives support 3 or 5. PASS. (e) Singular at t=+-1 means q'(+-1)=0. PASS.

## 3. (P3) infinity, reconstructed
Triangular reduction ends with 3 not dividing d, d>=4 (d<=2 contradicts MG for y). The single place at infinity has Puiseux
leading term x^(d/3), and the differences of the roots have leading coefficient omega^(id)-omega^(kd), which is nonzero. So the braid
at |x|=R is conjugate to (s1s2)^d. It equals the product of the local braids, so it fixes T up to a Hurwitz move.
Direct proof without enumeration: (s1s2)^(3d) = Delta^(2d) acts by conjugation by p^d, p = the product. A transitive group has a
semiregular centralizer, so p^d=1. That gives 5|d for (1,5), 4|d for (2,4), and 3|d for (3,3), and the last contradicts 3 not dividing d.
My enumeration (grp.py) reproduces every count in the s.3 table: 23040 triples; types 7200/11520/4320; adjacent disjoint
2880/2880/0; adjacent A_2 with support 4 4320/0/1440; for d<=20, (s1s2)^d fixes (1,5) triples iff 5|d, (2,4) iff 4|d, (3,3) iff 9|d.
(2,4) dies because the cusp column is 0. (3,3) dies at infinity (T3 is not needed). Only (1,5) remains, with 5|d. PASS.

## 4. d=5 stratum
Family: x=t^3-3t is fixed, q'=(t^2-1)(5t^2+beta t+gamma), and y -> y-lambda x moves gamma to 5. So W_b covers every
d=5 curve, b~-b, and (3,5) coprime gives birationality. Cusp nondegeneracy: x''q'''-x'''q'' = 96(b+5/2) at t=1 and 96(b-5/2)
at t=-1 (checked by hand). This matches d5cusp.py.
Direct double-point solve (strata.py, Groebner on x(s)=x(t), q(s)=q(t), with no e1 symmetrization): at b=2 the pairs are
(1,1),(-1,-1),(1,-2). So q(1)=q(-2)=-6 and x(1)=x(-2)=-2: the A_2 cusp at t=1 carries a smooth transverse branch (delta 3), and
there is no tacnode. The braid oracle shows only two special fibres at b=+-2, with a 3-strand local braid of exponent sum 7 at the
shared fibre. This point is a collision with a k=2 branch, excluded by (P2)(b) (also by "every critical place is unibranch").
b=+-5/2: an A_(2m) cusp with 3 not dividing 2m+1 (A_4; A_6 would also fail), plus an A_2 cusp, gives E>=3. Excluded by theory. PASS.
Generic b outside {+-2,+-5/2}: A_2+A_2+2 nodes, in distinct fibres. There is no triple point, since pairs are fixed by e1.
Independent oracle (braid.py): numerical root tracking of t^3-3t=x with adaptive step, crossings in a rotated real order,
star loops from a random base point, then a Hurwitz fixed-tuple count over the 23040 triples. It makes no Sage, sirocco or
presentation call. Being a real curve, the result is insensitive to mirror and reversal conventions.
Results: b=0,1,3,1/2,-5/7,7/3 give 0 transitive 3-cycle reps; b=2,-2 give 0; b=5/2 gives 720, all of type (1,5).
The total exponent sum is 10=2d each time, and the local braids are s^3 for cusps, conjugates of s^2 for nodes and s^5 for A_4.
Scope: my oracle is floating-point tracking, not exact. So the generic stratum is ECS (author, exact) plus numerical corroboration.
Samples extend to the whole stratum because the family of curves W_b u L_inf over the connected set C\{+-2,+-5/2}
is equisingular. Degree, affine types and the (2,5)-type point at infinity with contact 5 are all constant, so the complement
is topologically trivial there.

## 5. No-go model b=5/2
survivor_check.py (same numerical oracle): 720 reps. At the A_4 fibre the pair has |supp|=5. At the A_2 fibre, after the
conjugator s1^-1 s2^-1, it has |supp|=4. At the node, after s1^-1, the pair is disjoint. Each local fixedness was asserted.
So E=2+1=3>2, and the node satisfies the tight-collision condition. The retirement of "group filters + nodal (*) + MG + infinity
=> r=3 closed" is therefore supported, and the Euler budget is indispensable. PASS.

## 6. Controls
fold cusp: fails at the etale X-points in (P1) (JF=0) and at SA3. C x C*: chi(X)=0 breaks (chi). Danielewski: no pencil of lines
in the target. 3D control: the branch locus is a surface, with no Theorem A and no (chi). RK: no Theorem A. Briancon: no mate.
In each case the argument fails at (chi) or at SA3, where the plane or the mate enters. (P0), the (P2) group lemmas and (P3) are
cover-theoretic and dimension-free by design. The decisive exclusions (u=0, x != t^3, the cusp support, the d=5 A_4 stratum)
all go through E<=2, which is plane-specific. PASS.
Files (review-opus/): grp.py, braid.py, strata.py, survivor_check.py. Each ran under timeout 120.
