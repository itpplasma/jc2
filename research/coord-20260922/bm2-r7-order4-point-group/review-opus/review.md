# Fresh review: bm2-r7-order4-point-group (order-4 point (b,e0)=(-4/3,0))

| Card | |
|---|---|
| VERDICT | INDEPENDENT-PASS-WITH-SCOPE for claims (1) reproduction and (2) C1 meridian noncentral. FAIL for claim (3) as stated (first bad bridge below). |
| SCOPE | pi_1(C^2 - C1 u C2) at (b,e0)=(-4/3,0) only. This is an exact pi_1 identification. It excludes nothing. |
| NEW (reviewer) | C2 = C1 - 4/27: C1={g=0}, C2={g=4/27} with g=y^2-x(x+1)^2, so the curves are DISJOINT in C^2 and G ~= F<a,b> x| F<s,t>, with s,t acting by Dehn twists T_a,T_b, a.b=1. Group identified (closes the author's gap (i)). |
| FIRST BAD BRIDGE | Claim (3): "both curves nodal is a new third local type ... meeting at an order-4 tangency". c1=1+3b/2 is nonzero for every b!=-2/3, so C2 is nodal on all of nodal Delta off b=-2/3; this is not new. C1 and C2 do not meet in C^2 at all (f2-f1=-4/27). |
| THM M / M* | Both are stated only on b=-2/3 (c1=0, C2 cuspidal), so they are inapplicable here for that reason alone. The noncentrality is still true and proved twice. |
| DEPENDENCIES | bb6 normal form (IPWS), Prop S (bm1, sampled, unreviewed), sirocco output (ECS). The reviewer's identification needs only the tameness of g and Picard-Lefschetz (standard). |
| CONTROLS | No Keller implication is claimed, so the six controls do not bite. The oracle is a statement about the plane curve pair only. |
| LEAD | The reviewed C_20260921_PAIRWISE_DISJOINT_REDUCIBLE_EXCLUSION (IPWS) excludes any Keller map whose COMPLETE nonproper divisor is >=2 pairwise-disjoint A1-normalized components. It closes this point if the cell's complete divisor is exactly C1 u C2. Unchecked. |
| STATUS | EXACT-COMPUTATION-SCOPED + reviewer AUTHOR-PROOF (fibration identification); the point stays OPEN for R7(i). |
| FILES | review-opus/{oracle,quot,surj}.{g,log}, homsearch.{py,log}, surj.py |

## 1. Independent reconstruction (different code path: topology, not braid monodromy)

At b=-4/3, c1=-1, so C2: y^2=(x+4/3)(x+1/3)^2. Expanding gives f2 = f1 - 4/27 (sympy; the
author's logs print exactly this). Hence C1, C2 are the two fibres g=0 and g=4/27 of
g=y^2-x(x+1)^2. The critical points of g are (-1,0) (value 0, det Hess 4) and (-1/3,0)
(value 4/27, det Hess -4): two Morse points, one per fibre. g is semi-weighted homogeneous
with leading part y^2-x^3 (isolated singularity), so g is tame and has no atypical values at
infinity (Broughton). Total Milnor number 2 = mu(y^2-x^3). The generic fibre is a torus
with one puncture (Euler characteristic 1-2=-1). Euler check:
1 = (-1)(1-2) + 0 + 0 (affine nodal cubics have e=0). Hence
C^2-(C1uC2) -> C-{0,4/27} is a locally trivial fibration with aspherical fibre and free base, so
1 -> F<a,b> -> G -> F<s,t> -> 1 is split. Each nodal fibre has one positive Dehn twist
(Picard-Lefschetz). The monodromy at infinity has order 6 (j=0, y^2=x^3+t), so
tr(T_aT_b)=2-(a.b)^2=1 and |a.b|=1. The lift to Aut(F_2) is fixed up to Inn, which does not
change the semidirect product, so
  G ~= < a,b,s,t | s a s^-1=a, s b s^-1=ba, t a t^-1=a b^-1, t b t^-1=b >.
A C1 meridian maps to a free generator s of pi_1(C-{0,4/27})=F_2, so it is NOT central
(conceptual proof, independent of the author's S_4 witness). Killing s forces a=1, then b=1,
so G/<<C1>>=Z; the order-4 symmetry (x,y)->(-x-4/3,iy) (verified: g -> 4/27-g) swaps C1 and C2.

## 2. Computational cross-checks (all under timeout 120)

- oracle.log: the GAP fingerprint of the model H (index<=5 profile, plus abelian invariants of
  every subgroup of index<=3) equals the fingerprint of the author's eps=0, eps=1/2,1/3 and eps=2
  presentations: [1,3,7,30,97]; index 2: 3x Z^3; index 3: 6x Z^4, 1x Z^4+Z/2. This includes
  the eps=2 run, whose census the author did not do. Caveat: the (+,-) twist model is also printed and
  matches; it is abstractly isomorphic (t -> t^-1), so it is not a discriminating control.
- homsearch.py/surj.py: an exact word problem in H (normal form f*w, with base action by
  substitution) finds a meridian-preserving homomorphism from the author's eps=0 group:
  x1->s, x0->t, x2->(a s^-1) t (a s^-1)^-1. All 3 relators reduce to 1, for both the eps=0 and
  eps=1/2,1/3 presentations. It is surjective: the base-orbit of v=a b a^-2 generates F<a,b>
  (GAP free-group membership, surj.log). No isomorphism certificate between the sirocco
  presentation and H is claimed. Iso follows from the topology, not from this search.
- quot.g: SimplifiedFpGroup gives 1 generator and 0 relators for both G/<<x1>> and G/<<x0,x2>>,
  so both are Z. The author's o4_quot1.log only showed [0] plus a profile, and its "confirmed by
  IsomorphismSimplifiedFpGroup-style collapse" has no log. It is now confirmed.
- The author's S_4 witness (o4_perm.log: x1 -> (2,4) in an image of order 24) is a valid
  finite-quotient proof of noncentrality in the sirocco presentation.

## 3. Defects and narrowings

1. (3) is not a new structural fact. bm1's Delta samples are all nodal-nodal as well. The
   genuinely distinctive feature at the order-4 point is that the curves are affinely disjoint
   fibres of one pencil. That is why pi_1 is F_2 x| F_2 and not Z^2.
2. "meeting at an order-4 tangency" is false. The curves meet only at infinity (the base point
   [0:1:0] of the cubic pencil). The Delta factor (3b+4)^3+108e0^2 vanishes here, presumably because the
   affine intersection disappears.
3. The card says "e0=0 collapses the cusp". In fact c1 depends only on b, and b=-4/3 gives c1=-1.
4. s.4 inference "cyclic complement => only nodes" is not a valid implication in general. The
   curve type is read correctly from the equation, so this does not matter here.
5. s.5 "x0,x2 identical cycle type in every image" is automatic: both are meridians of the
   irreducible C2, hence conjugate. It carries no information.
6. "Two independent engines" means one engine (sirocco) with different projections. It is still a
   valid cross-check, now superseded by the topological identification.

## 4. Consequence for consumers

G is nonabelian with noncentral meridians, so Lemma G / Thm N3 (Z^2) and Thm M/M* (b=-2/3) are
all silent. The F1-F3 census can now run on the explicit 4-generator presentation H. Recommended next test: check
whether the R7(i) cell's complete nonproper divisor is exactly C1 u C2. If it is, the reviewed
pairwise-disjoint exclusion (C/276, Luna IPWS) should close this point without any census.
