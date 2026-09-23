# Fresh review: bb3 r8c-B-orbit-bound, Theorem (L) and Corollary (C) (reviewer, not the author)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for (L) and for (C) at mu = 54. The j=2 leaf is excluded at mu = 54 only. mu > 54 stays OPEN, and so do row 8c and JC2.
- CLAIM REVIEWED: proof.md s.1-4, wk_enum.py, run_all.py, xcheck_t.py and their logs, as they are on disk at base 3a495f80 (untracked).
- SCOPE: every missing torus met by Q~ (over C_2) and by the W_k (over C_1) has f = 1 and the reviewed cap chart sigma = -h + 4m (smooth Y). Singular Y (R5) and f = 2 are not covered.
  (C) also rests on (J2), which is INDEPENDENT-PASS-WITH-SCOPE in the sibling review bb3-r8c-B-review/review.md. The coordinator has not integrated that review yet.
- ORACLE (my own code, no imports from the author): review-opus/oracle.py computes H_1 on covers of the free-by-cyclic complex <a0,a1,a2,t> through a spanning tree and my own SNF.
  It lifts x and y as the words a0^-1 a1^-1 t and a2 a1 a0, and enumerates t by tau (order dividing 3) on the h_1-cycles. keller_scan.py runs a complete Keller-type scan in the two cases that were capped.
- RESULT: the embeddable list is the same as the author's. d=1: {u=3v mod 9} with F lambda = +-(3,-2), q = 13 (3 covers), and <(9,0),(0,1)> with q = 2. d=2: <(18,0),(0,1)> with q = 1. d=3 and d=4: none.
- CONTROL: flipping the cap sign (h m^4) removes the V~_1-type cover (H_1 is no longer Z). So the reviewed complex orientation is used, and it reproduces the reviewed V~_1 data.
- FIRST GAP (unchanged): mu > 54, where W_k contains further P_2-lifts. In pattern (1,1,4), BOTH W_k with d = 1 and d = 4 must then be multi-piece (see s.4).
- BASE: 3a495f80. I wrote only research/coord-20260922/bb3-r8c-B-orbit-bound/review-opus/.

## 1. Lemma P (VERIFIED by hand)
In F_3 x| Z (t^-1 a_k t = a_{k+1}), put x = a0^-1 a1^-1 t and y = a2 a1 a0. Then xy = a2 t = t a0 = yx, and x^3 y^2 = (xy)^2 x = t a0 t a1^-1 t = t^3.
The inverse map is a0 -> t^-1 xy, with a_k -> t^-k a0 t^k. It respects t^-1 a2 t = a0 because t^3 = x^3 y^2 is central. On generators, psi(phi(x)) = y^-1x^-1y^-1x^-1 t^3 = x and psi(phi(y)) = t^-3 (xy)^3 = y.
So Lemma P is an isomorphism. The oracle also asserts, for every t it tests, that the two words act as the translations (1,0) and (0,1).
Cover model: with a single T-lift, the sheets are Z^2/Lam, and x, y act by translation. The group <m,h> is the whole peripheral group (m.h = +-1), so its orbits are the inner tori.

## 2. Theorem (L): an independent reduction by hand, then computation
The block structure follows from the definitions. A retained orbit is one h-cycle: base degree 1, cone 1. A missing orbit is one m-cycle of length e with h = m^4 on it.
Such an orbit has o = e/g with g = gcd(e,4), base degree g and cone 4/g. The cone-3 fibres are the tau-fixed h-cycles, where t = h^k and 3k = 1 mod o, so they need 3 not dividing o.
Orbifold Riemann-Hurwitz over A(3) gives b = 1 - 2g_B + 2n_1, where g_B is the genus of the base and b the number of inner holes. If g_B >= 1, then rank H_1(W) >= 2g_B + 1 >= 3.
S3 filter. W is Seifert over a disk, so the cones > 1 must form one of {}, {2}, {3}, {4}, {3,2}, {3,4}. Two cones sharing a factor give torsion, and >= 3 exceptional fibres cannot occur.
Remark on the quote: the <= 2 bound does not need Moser. If W is not a solid torus, the other side of the boundary torus is a solid torus, by Alexander. Filling W along a slope other than the fibre gives a Seifert fibration of S3. The fibre slope is excluded by Heil. So the bound comes from the same quoted facts as (J2).
Case analysis (d | 5o and o | N):
- d=4: o = 36 would need a cone-3 fibre with 3 | 36. o = 12 forces all-retained, so t = xy, (0,1) is in Lam, and the order of h_2 is 18, not 9.
  o = 4: n_3 = 0 and b = 7, with sizes in {1,4} summing to 9, which is impossible.
- d=3: o = 27 fails as above. o = 3 forces x_2 = 2, so at least cones {2,2}, which gives torsion.
  o = 9 is the only case that needs computation. The oracle enumerates all 162 t for each of <(3,3),(0,9)> and <(3,6),(0,9)> and finds no Keller t at all.
- d=2: o = 18 fails. o = 2 needs 3x_4 = 2. o = 6 forces all-retained, which gives <(18,0),(0,1)>.
- d=1: o = 9 fails. o = 1 forces x_2 = 2, so cones {2,2} (torsion). o = 3 is either all-retained, giving <(9,0),(0,1)>, or {R,R,M(e=3)} with cone 4.
  All-retained W is an unbranched cover of the solid torus V_x. So lambda is the lift of l_y, F lambda = (0,1) and q = 2/d.
Computation (oracle_d1..d4.log). The enumerations in d = 1 and d = 2 are complete: counts 5769 and 197793 match the tau formula.
- d=1: 2628 Keller fillings at o = 1 (including both fills where m = h = 1 on one sheet), and all of them have H_1 != Z.
  (3,1,3): 3 covers, H_1 = Z, F lambda = +-(3,-2), q = 13 and |lambda.h~_1| = 4. (9,0,1): q = 2.
- d=2: 3105 Keller covers at o = 2, none with H_1 = Z. (18,0,1): q = 1.
- keller_scan.log (complete, 16 processes). (9,0,3): 14112 Keller t. Every one has g_B >= 1, or g_B = 0 with cones containing {2,2} or {4,4}.
  (6,1,6): 40041 Keller t, of types (M16,M16,R4) with n_3 in {0,3,6}. That gives g_B = 2, 1, or g_B = 0 with six cone-3 fibres. None embeds.
Lattice lists: my HNF lists match lattices.log for d = 1..4. The values q = |det(F lambda,h_2)|/d and |lambda.h~_1| = o|det|/N follow from intersection numbers scaling by the degree N.

## 3. Applicability and dependency closure
- Single piece at mu = 54. The degrees of the P_2-lifts sum to mu, so Q~ is the only P_2-lift. Every T-lift bounds Q~, and every torus in S3 separates.
  So each P_1-lift carries exactly one T-lift, and W_k = R~_k together with its fills. The (L) hypotheses hold, with fibre degree 9 on T~'_k taken from o_2 = 9.
- Inputs. Q27 + review (IPWS): Lam(T~), F(mu~_V), 13. CAP_hM and 03-marked-collar (IPWS, via the w10r3 review): the cap sigma = -h + 4m and l = -h. L2 (IPWS). (J2): see the card.
  The bb1 s.1 presentation and coordinates are GAP-checked (ECS) but have no separate review. The coordinates are confirmed here in two ways: the path-independent recovery of the reviewed V~_1 data, and the sign control.
- (C) at mu = 54. (J2) needs exactly one q_k = +-6 mod 13 and the other q_k' = 1. In (1,1,4) the d = 4 region does not exist, and the d = 1 region has q in {2,13}. In (1,2,3) the d = 3 region does not exist. Both patterns are dead. VERIFIED.

## 4. Defects (none decisive)
1. Independence. xcheck_t.py imports chain_data from wk_enum.py, so paths 1 and 2 share the covering-complex code. My oracle replaces path 2 as the independent cross-check.
2. Statement of (C). In pattern (1,1,4), W with d = 1 fails both roles: q in {2,13} is neither 1 nor +-6 mod 13. W with d = 4 does not exist as a single piece.
   So at mu > 54, BOTH non-T~ outer regions contain a further P_2-lift, so there are at least two further P_2-lifts. The CLAIM names only one region.
   In (1,2,3), only the d = 3 region is forced to be multi-piece.
3. s.2 hand check d=3, o=3. The g_B = 0 survivors are (M3^2, M6^2, R3^3) and (M3^5, M6^2). Calling this "base D(2,2)" is imprecise, although the torsion conclusion stands.
4. Scope sentence. s.6 should state that f = 1 and the cap chart are needed on the C_1-side tori inside W_k, not only on the Q~ inner menu.
5. The frontier and FA/10 must not read (L) as excluding mu > 54. The non-claims in s.6 are correct.

## 5. Controls
- C*xC: dW = S1xS2. H_1(W) = Z (Alexander) and "every torus separates" both fail, so the mu = 54 single-piece step fails.
- Fold cusp: not etale, so X-sheets can ramify along C_1. "Retained implies m fixes the sheet" fails, and so does the model of Lemma P.
- Danielewski: no plane target, so no E and no P_1. Briancon: no mate, so no F. 3D: link S5, no Seifert pieces, (L) void. RK: dW_X != S3, filter fails.
- Morrow/Ramanujam P^3 = Q^2 model: it is not Keller, so the dichotomy retained/missing-with-cap-sigma has no source. Its valuation data do not reach (L).
- The cap sign (my run) shows that the complex orientation is used. The dimension-two inputs are this orientation, the source S3 = dW_X, and etaleness on X.

## 6. Recommendation
Record (L) as INDEPENDENT-PASS-WITH-SCOPE (its computational part is EXACT-COMPUTATION-SCOPED, cross-checked on a different code path). Record (C) as INDEPENDENT-PASS-WITH-SCOPE at mu = 54, conditional on integrating (J2).
Then state the residue exactly: (1,1,4) needs multi-piece W at both d = 1 and d = 4, and (1,2,3) needs a multi-piece W at d = 3. Next: the two-level classification of s.5 (U).
