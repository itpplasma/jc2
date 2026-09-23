# Fresh independent review: Theorem SA7 and Lemma CB (R7(v) sole-active, r=3)

## Card
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for Theorem SA7, Lemma CB and the 3-cycle corollary.
- SA7: no noninvertible plane Keller map has a sole-active W with deg x|W=3 and mu=7. Reconstructed: MG forces s=3, c=1. Cases (i) and (a)/(b) are impossible. Each of the two (2,n) cusps has U>=5, so the Delta sum is at least 4, but [SAT] gives 3-u.
- CB: mu<=3s-2c-1-u for every r=3 sole-active datum. Valid, because mu-2s+c>=c>=1 by s<=mu/2.
- Corollary: a 3-cycle meridian needs mu in {6,7}. mu=6 is exactly the PIN/SA3 datum, which is closed (IPWS). mu=7 is SA7.
- Inputs: [MG] bb7 Lemma MG, Opus IPWS (review file only, no proof-graph node). [SAT] C_20260923_SATURATED_MULTI_ACTIVE_WEIGHTED_CORE, Luna IPWS. [TA] IPWS. C_20260923_R7_SOLE_ACTIVE_A6_ALL_DEGREE_EXCLUSION, IPWS.
- The census carries no load. U>=mu-s+c is a counting lemma. My oracle (different code path) matches every count checked.
- Controls: the fold cusp satisfies every step except MG's s<=mu/2 in (a). The 3D control has no plane pencil. Keller is used only through [MG] and [SAT].
- Non-claims: I did not independently check the Euler second route, apart from its cusp and node terms. I did not check s.5 (link5), which carries no load. R7(v) beyond 3-cycles stays OPEN (first gap: mu=8 4-cycle).
- Base befbc3aa. sha256/16 of the inputs: proof f88c717a65f41011, census.g 85ff6e8521cd6da3, census_py 8a4b7cf6dd9d8e30, pairs.g e145a5e4acc9f84b, cb_table 47c108843d40c3a5.

## 1. Reconstruction of the decisive steps
Setting: W is the sole ramified target curve, W^nu=A1 [TA], and the meridian sigma has support s and c nontrivial cycles.
x|W^nu is a cubic polynomial p. Then p' is quadratic, so the finite places satisfy sum(k-1)=2. Either (i) one place has k=3,
or (ii) two simple critical places have k=2 each. These lie on different x-fibres, since 2+2>3.
- ZvK: W is proper over x (a finite polynomial parametrisation), so the r=3 meridians of a generic fibre generate the
  transitive image G. This is MG Step 1, reviewed. A local disc containing the strands that enter w gives consecutive
  basis elements, and their images generate the based local group K_w.
- (i): all three strands enter w, so K_w=G is transitive. Hence n_w=0, and SAT (1) gives Delta_w=mu-s>mu-1-u-s. This
  contradicts SAT (2), since all Delta_y>=0. (The proof's "otherwise case (b)" is vacuous: a k=3 place is alone in its
  fibre. The slip is harmless.)
- (a) A smooth vertical tangency: pi_1(B\W)=Z, so a=b, and <a,c> is transitive. This gives 2(s-c)>=mu-1, but
  MG's s<=mu/2 gives 2(s-c)<=mu-2c<=mu-2. Correct.
- (b) Two branches at w with all three strands entering: K_w=G would be transitive. SAT (4) splits K_w into branch
  factors on disjoint nonempty orbits, which is not transitive. Equivalently, a transitive K_w would give a single
  Y-point over two branches, and the reviewed source-preserving descent that SAT quotes forbids that. Correct.
- (d) A unibranch point of multiplicity 2 has intersection number 2 with the vertical line, which is therefore not
  tangent. So the point is a (2,n) cusp. K_w=<a,b> has support U=|supp a u supp b| and at least mu-U+1 orbits.
  c merges at most s-c orbits, so transitivity forces U>=mu-s+c. For the unibranch point, n_w is the number of fixed
  points, mu-U (a degree-one point of the normal Y is etale, by ZMT). So SAT (1) gives Delta_w=U-s>=mu-2s+c
  exactly, without needing the factor splitting.
- Budget: SAT (2) with h=1 and e_1=s gives sum_y Delta_y=mu-1-u-s, with all terms >=0 and both cusps in Sing(W).
  So 2(mu-2s+c)<=mu-1-u-s, which is CB. At mu=7: 3(s-c)>=6 and s<=7/2 force s=3 and c=1, so U>=5, the sum is >=4,
  and 4<=3-u is false. QED.
- Euler second route: I re-derived only the special-fibre terms. At a cusp, chi(F)=6-U, contribution 5-U. At a node
  with k=1 strands the contribution is 0. The total 1+(5-U_+)+(5-U_-)+... =2+u reproduces E=3-u. This is consistent,
  but it rests on the same [TA]/saturation inputs, so it does not count as an independent proof.

## 2. Applicability and dependency closure
- "deg x|W=3 for some target coordinate": MG gives r>=3 in every coordinate, so r=3 is automatically minimal, as PIN assumes.
- The sole-active hypothesis is exactly SAT's case h=1. SAT counts companions (index-one primes) in u>=0. Inactive
  components do not change K_w. SAT's boundary requires a nonempty active support, which holds here.
- MG is reviewed only in bb7 review-opus (IPWS at the F2 Section-1 package scope). It has no graph node, and the
  coordinator should register it before promotion. HS3/Thm 3 enter only through MG's s<=mu/2.
- Corollary: SA3 pins every r=3, mu=6 datum to one 3-cycle with image A_6. That is PIN's hypothesis, which is closed
  at all d (IPWS). Novelty: the registry has no SA7/CB entry. The mechanism is PIN (P1)-(P2) extended to general
  mu and sigma, and the proof says so.

## 3. Oracle (review-opus/oracle.py, oracle.log; control.py, control.log; timeout 120, exit 0)
The oracle uses a different code path: tuples, conjugates by relabelling through all mu! bijections, orbits by DFS,
and group orders by sympy Schreier-Sims (no GAP and no union-find).
- O1 (D) over all transitive triples, with g1 fixed. mu=4 transposition: 96 total, min U=3=bound. mu=6 3-cycle: 23040,
  min U=4=bound (PIN tight). mu=7 3-cycle: 35280, min U=5=bound, 0 violations, and every group has order 2520 (A_7).
- D-general, on classes where HS fails: [2,2]@6 57240, [2,2,2]@6 3000, [3,3]@6 63360, [4]@6 570240, [2,2]@7 282240.
  All have 0 violations, and every total equals census.log.
- O2 MG/HS3/CB table, mu=4..14: the kill counts and survivors with u_max are identical to cb_table.log.
- Control (exact, sympy): the fold cusp F=(z^3+wz,w), mu=3, with x=u+w, has x|W=-2t^3-3t^2. It has a smooth
  vertical tangency at t=-1 (grad disc=(-108,-108)) and a singular k=2 cusp at t=0: the structure of case (ii).
  Step (a) fails for it only because s=2>mu/2. There <a,c>=S_3 is transitive. So the proof breaks exactly at the
  Keller collision input (HS3), as it should.

## 4. Controls and plane specificity
- Plane and mate enter through MG Step 3 (HS3, Thm 3) and through SAT's chi(U)=1+u with disjoint A1 primes.
- Finite non-Keller covers (fold) break at MG/SAT. The 3D control has a surface branch locus and no plane pencil.
  C*xC sources give chi=0, so the SAT budget fails. Briancon has no mate. The A_6 datum meets CB with equality, so
  CB alone cannot exclude it. That is consistent with PIN needing LAT+SF.
- Permutation data alone survive at mu=7 (A_7 exists with U=5 pairs). The exclusion is the budget, not group theory.
  This is as claimed.

## 5. Scope of the pass
The pass covers SA7, CB and the 3-cycle corollary as stated, for actual plane Keller pairs, on the reviewed [MG],
[SAT], [TA] and PIN/A6 inputs. The census, Hurwitz orbits and link5 data are ECS corroboration only.
