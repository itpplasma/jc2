# Fresh review (Opus): id-12 residue curve c=-12, mu=9, degree-9 census

## Card
1. VERDICT INDEPENDENT-PASS-WITH-SCOPE. No bad bridge. The c=-12 id-12 residue curve (s!=0) is excluded for the (4,6) mu=9 survivor.
2. Decisive fact: pi_1(A^2\C) has exactly ONE subgroup of index 9. It is the kernel of the abelianization Z->Z/9, so every transitive degree-9 action is the regular C9 action.
3. Presentation: the reviewer's own Sage ZvK run reproduces bl4's logged relators letter for letter at (1/2,-3,-33/4) and at the orbit point (1,-12,-66).
4. Second presentation: the projection X->X+Y/5 gives different relators, but the subgroup counts to index 9 are identical (1,1,1,1,6,7,1,1,1).
5. Oracle: the reviewer's own from-scratch C enumerator agrees with GAP and with the author's enumerator on both presentations.
6. Bridge: the cover over A^2\C is connected, so the monodromy is C9 (regular). That makes L/K Galois, and F1 (Luna IPWS) gives N=1, contradicting mu=9.
7. Whole curve: the weighted C* action (l^4x,l^6y) was re-verified exactly. The orbit lemma is IPWS; the author's "AUTHOR-PROOF" label understates it.
8. Defect (non-decisive): the s.4 control text says the Jacobian of (x^9,y) is "identically constant". In fact J=9x^8 is not constant and vanishes on C.
9. Scope: EXACT-COMPUTATION-SCOPED on sirocco ZvK (one engine, two projections). C is the complete irreducible nonproper divisor, as the cell requires. The s=0 point, ids 7 and 8, and other strata are not covered.
10. BASE: HEAD bbb7cbb4, author BASE f6baa25b. sha256[:16]: proof a22b184b, gap_cF_logged 1ee334f9, lowindex.c 58d64716, words 6c00e394.

## R1. Presentation and provenance (independent)
`zvk_rev.sage` is the reviewer's own script. It builds p,q from the closed forms in bb6 s.1, not by
integrating, and asserts that p' and q' match the family. It checks that k=6s(s^2+m) (id-12) and c=-12.
It then takes F=Res_T(p-X,q-Y). F is irreducible and not a power, so the parametrization is birational.
F has total degree 6 and is monic of degree 4 in Y, so the x-projection has no vertical asymptotes.
- `logs_zvk_sample.txt`: the output is exactly bl4's `logs_cF.txt` default relator list (3 gens, 4 rels, abinv [0]).
- `logs_zvk_l2.txt`: the orbit point (1,-12,-66) gives the same list letter for letter.
- `logs_zvk_shear.txt`: under X->X+(1/5)Y the leading coefficient in Y is the constant 1/15625, so there are
  still no vertical asymptotes. The relators are new, with lengths 6,10,12,12.
The author's decision to follow the log instead of `gap_cF.g`/`gF.g` is right. Their relator set is not
what sirocco produces at this point. Its origin is still untraced, but that is not needed.

## R2. Census (own code path)
`mkwords.py` is the reviewer's own parser for the sirocco strings. Its letter lists were checked against GAP's
`LetterRepAssocWord`: both presentations report "parse-agrees-with-GAP true".
`li.c` is the reviewer's own enumerator. It builds standardized coset tables, filling the first undefined entry
in row-major order, and scans every relator from every coset to a deduction fixpoint. Classes are counted by
re-standardizing from every base point. Timings: 9.7 s (logged presentation) and 26 s (shear), under `timeout 120`.
- Logged presentation, subgroups by index 1..9: 1,1,1,1,6,7,1,1,1 (`logs_li_sample9.txt`). This matches the
  author's subgroup and class counts; the classes by index are 1,1,1,1,2,2,1,1,1. There is one index-9 subgroup,
  and each of x1,x2,x3 maps to (0 1 3 5 7 8 6 4 2). The node count, 7,422,475, equals the author's, as it should
  for the same deterministic standard search.
- Shear presentation: identical counts to index 9, with the same 9-cycle for all three generators
  (`logs_li_shear9.txt`). This also cross-checks the sirocco input. The previous shear census, at c=8/81, timed out.
- Rerunning the author's `gap_cF_logged.g` reproduces "[1,1,1,1,2,2,1,1,1], img size 9 abelian normal".
Structural reading: every relator has exponent sum 0, and H_1=Z. Sending all generators to one 9-cycle is
therefore the map through Z->Z/9. Uniqueness of the index-9 subgroup gives exactly the claim that no other
transitive degree-9 action exists.

## R3. Bridge to an actual Keller pair
Cell hypothesis (bb6 s.1, FA/08 R6(a')): C=C_(s,m,k) is the complete irreducible nonproper divisor of a Keller
map F=(P,Q) whose generic degree is N=mu=9. Over A^2\C, F is finite étale of degree 9. Its source is A^2 minus
a curve, which is connected, so pi_1(A^2\C) acts transitively. By R2 the image is C9, acting regularly, so the
Galois closure equals L and L/K is Galois of degree 9. F1 part 1 (or part 3: G nilpotent) then forces N=1,
a contradiction.
The second route (a meridian is a 9-cycle, but a retained sheet is a fixed point) needs only one retained
sheet, which F1 part 2 supplies. It does not need the unreviewed d=5 ledger count. Either route closes the step.
Affine target normalizations preserve pi_1 of the complement, so the normal form costs nothing.

## R4. Whole curve
`orbit.sage` gives an exact identity: p(lt;ls,l^2m,l^3k)=l^4p and q(...)=l^6q. On id-12 with m=cs^2, the
points with s!=0 form the single orbit of (1,-12,-66), and the sample is its l=1/2 member. Hence
C_(s,-12s^2,-66s^3)=phi_s(C_(1,-12,-66)), and the complements are isomorphic by a plane automorphism, so no
genericity along the curve is needed. The point s=0 is not on the orbit. It is the separately treated s=0
stratum and is correctly a non-claim.

## R5. Controls
- (x,y)->(x^9,y) with C={x=0}: pi_1=Z carries the same regular C9 action, and a genuine degree-9 étale cover
  exists. The argument fails exactly here: F1 needs J(P,Q)=1, and this map has J=9x^8. It has no Keller mate.
  The census alone never excludes; the mate enters only through F1. (Fix the author's wording, per card item 8.)
- 3D control (docs/control-normalization.md): the decisive input is pi_1 of this specific plane curve
  complement, plus the plane R6(a') reduction to the C_(s,m,k) family. F1 is applied only to that group.
  Nothing here proves the 3D control invertible.
- Danielewski, fold cusp, Briancon, C*xC, RK: each has a different target or germ, or lacks the plane or the
  mate. None has this target curve, and none is affected.

## R6. Dependency closure and novelty
- Reviewed: F1 (Luna IPWS); the grading-orbit lemma (bm2-...-grading-orbits/review-opus, IPWS).
- Exact computation, reproduced here: the sirocco ZvK presentation, at 2 orbit points and 2 projections.
  The census agrees across 3 engines on the logged presentation and 1 engine on the shear presentation.
- Used as stated upstream: the bb6 family normal form, and "mu=9" as the generic degree of the survivor.
  The F1 route does not consume the e, c, J or L ledger entries.
- Novelty: the registry has no c=-12 entry. The prior review's R4 recorded this observation but did not
  promote it. This packet is the frozen version it asked for.
Integration scope: EXACT-COMPUTATION-SCOPED exclusion of the (4,6) two-cusp mu=9 survivor on the id-12 c=-12
curve with s!=0. The s=0 point, ids 7 and 8, the 6 E-strata, and R6 depth>=2 remain OPEN.
