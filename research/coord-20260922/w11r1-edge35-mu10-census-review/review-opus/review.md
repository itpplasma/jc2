# Fresh review: w11r1 edge (3,5) mu=10, L8/L9 meridian census

| Card | |
|---|---|
| Verdict | INDEPENDENT-PASS-WITH-SCOPE for C2 only, restricted to the two explicit representative curves L8 = (t^3-3t, t^5+2t^4-4t^2-5t) and L9 = (t^3, t^5+t^4): no transitive rho: pi_1(C^2 - C) -> S_10 sends the meridians to cycle type 5+1^5. The status is EXACT-COMPUTATION-SCOPED. C1 (the 9 classes are complete, L1-L3 and L6 have pi_1 = Z, and pi_1 is constant on each stratum) remains the author's proof and is not reviewed here. |
| Base | c2cfecf2. Reviewer files: review-opus/oracle.py (sha256 d52f6d2f9a0f6ef1...), cmp.sage, gen_np.sage, nrels_L{5,8,9}.txt. |
| Depends on | w10r1 s.2 (at mu=10 the edge meridian is exactly a 5-cycle plus 5 fixed points; AUTHOR-PROOF), adapter AD1 (AUTHOR-PROOF), r1-edge-polynomial census C1 (author only), and the w10r3 closure of L4, L5 and L7 at mu=10 (ECS). |
| Controls | This is a finite computation on named curves and has no universal step for a control to break. C3 fails at the first line because it has no plane branch curve. Briancon fails at the edge set-up because it has no mate and hence no Keller rho. C*xC fails because S_F is smooth and census (O) never starts. Henon has mu=1, so S_F is empty. RK G1 fails at (R1) because its source has chi != 1. The positive control is that L8 with meridian type 5+5 finds 50 raw solutions with image A_5, which matches r1's m_L8.txt. |
| Defect found | The author's presentations come from Sage's default fundamental_group(puiseux=True) with the x-projection. For L9 this does NOT present pi_1: the x-projection puiseux=False run, the y-projection run and a generic projection all have only cyclic subgroups up to index 6, but the author/r1 presentation has 23 (including S_3 at index 3). The verdict survives because the rerun on the puiseux=False presentations also gives 0. |
| First gap | C1 (completeness, the pi_1 = Z classes, and constancy on each stratum). r1's m_L9.txt and m_L8.txt image lists, and any claim built on the puiseux=True presentations, need rechecking. |

## 1. Transcription and cycle type
I reran the author's `gen_pres.sage` for L5, L8 and L9 (Sage 10.9). The relators it printed match
`run_search.py` exactly. The edge cycle type is 5+1^5: w10r1 s.2 gives "one e-cycle plus d fixed
points" with e = d = 5. The claim's wording "fix>=5" is loose, but the search uses this exact class.
The class has 6048 elements and the centralizer has order 600; both are correct. The orbit reduction
is also correct. The triple is conjugated by an element of Cent(g1), and g3 still ranges over its
full class. The composition convention does not affect the result: g -> g^-1 is an
anti-automorphism that preserves the class and transitivity.

## 2. Independent oracle (different code path)
`oracle.py` shares no code with the author's search. It uses numpy. It builds the class by BFS
conjugation under the generators (0 1) and (0..9). It does not reduce by orbits: g2 runs over the
whole class and is first filtered by the relators supported on {g1,g2}. All g3 in the class are
then tested at once, and transitivity is checked by union-find. The results are:
- The calibration L5 at mu=6 (3+1^3) gives 18 raw solutions with g1 fixed and image order 360
  (A_6). This matches w10r3 and registry l.54.
- The positive control at degree 10 is L8 with type 5+5. It gives 50 raw solutions with image
  order 60. Then 50*72576 = 10!, so there are exactly 10 index-10 subgroups, one conjugacy class
  of A_5 acting on 10 points. This matches r1 m_L8.txt entry (10,10,[,,,2],60).
- L8 with type 5+1^5 has 31 g2 passing the {g1,g2} relators and 0 transitive solutions.
- L9 with type 5+1^5 has 28 g2 passing the {g1,g2} relators and 0 transitive solutions.

## 3. Is the presentation a presentation of pi_1? (defect)
For L9, f = x^5 + x^4 + 3x^3y - y^3. The x-projection is centred at [0:1:0], which is the curve's
only point at infinity, although the projection is still proper (f is monic in y). `cmp.sage`
computes AbelianInvariants and LowIndexSubgroupsFpGroup(6) for four presentations:
- x-projection with puiseux=True (the author's and r1's): Z, with 23 subgroups of index <= 6.
- x-projection with puiseux=False: Z, with indices [1,2,3,4,5,6].
- y-projection (5 generators): Z, with indices [1,2,3,4,5,6].
- generic projection (x+3y, y+2x): Z, with indices [1,2,3,4,5,6].
Three independent projections agree, so the author's L9 group is not pi_1(C^2 - L9). Its extra
quotients are spurious. (r1's m_L9.txt list of nonabelian images, such as S_3 at index 3,
inherits this.) I then took the puiseux=False meridian presentations from `gen_np.sage`
(L5 with 9 relators, L8 with 6, L9 with 6) and reran the oracle. The results were unchanged:
L5 mu=6 gives 18 solutions with image A_6, and L8 and L9 at mu=10 give 0. The generic-projection
check for L8 timed out at 115 s, so I did not audit whether L8's puiseux=True group is also wrong.
The C2 verdict does not depend on this, because both presentations give 0.

## 4. Applicability and scope
The conclusion covers only the two representative curves. For it to exclude the classes L8 and
L9 of the cell (3,3,4,2,3,5,5,10) for an actual Keller pair, three inputs are needed:
(a) AD1: S_F is a polynomial curve of degree type (3,5). This is AUTHOR-PROOF.
(b) The 9-class census is complete, and pi_1 is constant along each equisingular stratum,
including behaviour at infinity. This needs connectedness of each stratum. It is not proved in
r1, and I did not audit it.
(c) The edge meridian type from w10r1. This is AUTHOR-PROOF.
Together with w10r3 this gives "all five nonabelian classes excluded at mu=10", conditional on
(a)-(c). Note also that the L9 puiseux-free group may be Z: every subgroup of index <= 6 is
cyclic. If so, L9 is abelian and belongs with L1-L3 and L6, and the r1 dictionary of which
classes are nonabelian needs rechecking. That does not weaken the exclusion.
The author's C1 rederivation of Q(sigma) with e_2 = -3 was not re-checked by me.

## 5. Recommendation
Promote C2 (L8, L9 at mu=10, 5+1^5 type) to IPWS on the named curves, with this scope. Before any
reuse, rerun every consumer of the puiseux=True x-projection presentations (r1 m_*.txt, w10r2,
w10r3 pres_L4/L7, registry l.54) on puiseux=False or generic-projection presentations. The
registry l.54 L5 mu=6 fact reproduces on the puiseux=False presentation.
