# Fresh independent review: Theorem ST (product strata) and Proposition VL8 ((V),(L) at mu<=8), bb6-r7-equal-kappa-strata

| Card | |
|---|---|
| Verdict | **INDEPENDENT-PASS-WITH-SCOPE** for Theorem ST (at the same quoted-input level as SP/SE) and for Proposition VL8 as EXACT-COMPUTATION-SCOPED at mu<=8. |
| Scope | An actual plane Keller map whose ramified part is exactly C u D, with C={y^2=x^3} and D an equal-kappa (2,3) A1-parametrized partner (bb5 s.1 normal form). ST: every mu, every position in S5n, S5c, S4n, S4c, S3n. VL8: every position in (V) and (L) (single scaling orbits), mu<=8 only. |
| Quoted | Topological triviality of equisingular families of projective plane curves over a connected base (C u D u L_inf), and Zariski's classification of germs of smooth branches by pairwise contacts. This is the same class as SP/SE, which passed review with it quoted. |
| Dependencies | Theorem A, (F)/(*), SP step 3 (IPWS); Lemma G and SE step (i) (IPWS in bb5-shared-end-product/review-opus, although the card says unreviewed); (B) (IPWS, Orevkov QC); normal form (IPWS). No unreviewed repo lemma is load-bearing. |
| Oracle (mine) | xbm.py: my own numerical tracker in the x-projection, from the end [0:1:0] (4 strands, not Sage's 6), with its own Hurwitz action and geometric local meridians. prodtest.g/rfilter.g: my own GAP filter code, written separately from the author's. |
| Reproduced | (V) 295/229/0/0 and (L) 115/75/2/0 for [all, K0, K1 at mutual nodes, K3]. My degree<=6 totals are 125 and 62, and the noncommuting counts are 52 and 10. The two (L) K1 survivors have mu=6, image of order 48, and supp sum 6>5. The product is literal on all five stratum samples. |
| First bad bridge | None in the scoped chain. |
| Minor | The K3 line "... = mu-1" is not (B) as registered (mu-1 = sum m_i + excess); it needs the Riemann-Hurwitz step of s.3 below. The card understates the review status of Lemma G/SE. |
| Frozen | Author base beb26c00 (directory untracked; HEAD at review c886abb1). proof.md sha256 1fae9ace1376. Author hashes in s.5 are the ones that were reviewed. Mine: xbm.py df90a2ffe031, rfilter.g 0c1dab86cb83, prodtest.g 42d634bc164c. |
| Non-claims | Nothing is established for (V)/(L) at mu>=9, a nodal C, g>=2 at equal kappa, or the mu=6 datum with r_0>=3. R7, row 8c and JC2 stay OPEN. |

## 1. Strata (reconstructed by hand)
h = y(t)^2 - x(t)^3 has coefficients 2b, b^2+2c-3a, 2bc+2d, c^2+2bd-3a^2, 2cd, d^2-a^3. This matches strata.log.
- deg 5 iff b!=0.
- deg 4 iff b=0 and 2c!=3a.
- deg 3 iff b=0, c=3a/2 and d!=0. Here c!=0 exactly when a!=0, which gives S3n; otherwise we are in (V).
- deg 2 iff b=d=0 and c=3a/2 with a!=0: the t^2 coefficient is -3a^2/4. This is (L).
- a=b=c=d=0 gives D=C.
The seven strata therefore partition C^4\0. Each is Zariski-open in a linear subspace.
D is a rational cubic with one singular point: a node at (a-c, d-bc) if c!=0, which is transverse because the tangents (2s,2bs-2c) and (-2s,-2bs-2c) are parallel only if c=0; or a cusp at t=0 if c=0.
At q=[0:1:0], in u=x/y and v=1/y, both branches are smooth with v ~ u^3. So the germ is three smooth branches with contacts (3,3,9-deg h). Bezout gives 9, and the affine part is sum ord_t h because the parametrization is birational.
On G_S, squarefree h excludes D through the cusp of C and the cusp of D on C (each forces a multiple root). The node on C is removed separately. So G_S carries deg h transverse nodes at smooth points and is a connected equisingular family.
(V) and (L) are single orbits of (x,y)->(l^2x,l^3y): D -> (s^2+l^2a, s^3+l^2cs+l^3d) with s=lt.

## 2. Theorem ST
Step 1 (constancy over G_S). This is the quoted equisingular-triviality input. The homeomorphism of pairs keeps the component labels, so N_C and N_D are carried to N_C and N_D.
Step 2 (product at one point). I did not reuse the Sage files. My own presentations at (1,1,2,3), (1,1,0,3), (1,0,2,3), (1,0,0,2) and (2,0,3,1) simplify (by an exact Tietze isomorphism) to presentations in which:
- the generators split as S_C | S_D;
- the images of the base C- and D-meridians are words in S_C and in S_D respectively;
- every [s,t] with s in S_C and t in S_D is a literal relator.
Hence <S_C> and <S_D> are normal and commute, and they contain N_C and N_D. There are also 0 noncommuting classes up to degree 6. This agrees with prodcheck.log and simp.log.
Step 3 (every position). A small ball of the span around P0 lies in S, and it meets the dense set G_S, so the segment exists. Along it:
- deg h is constant, so no mutual point escapes to q and all of them stay in the balls;
- the germ at q is constant, since its contacts are constant;
- the own singular point of D keeps its type and moves continuously, inside a ball if it started on C;
- C is fixed.
This is exactly SP step 1 at SE step (i), so SP step 3 (IPWS) transports rho, using only (F) at the actual mutual points. Those points include the cusp of C and the node or cusp of D when they lie on the other curve.
Lemma G (IPWS) then applies at an actual affine mutual point, which exists because deg h>=3. Behavioural check of this step: on my S4c, S3n and S5n presentations, (*) at the mutual nodes kills every transitive rho up to degree 7 (93/66/66 classes, all K1-dead). VALID.

## 3. Proposition VL8
- K0 is the definition of "ramified".
- K1 is (*) of SP s.1 (Theorem A) at the actual mutual nodes. Commuting local meridians with disjoint supports is the same as each nontrivial <g,h>-orbit being a single cycle of one of them.
- The local pairs taken from w^-1 s^e w are well defined up to simultaneous conjugation and swap. My tracker takes them geometrically instead, as fibre loops transported along the path. It agrees: the counts are identical, and every local pair commutes under every rho.
- K3 needs more than (B) as registered. Over a generic point of C, a missing curve Z_i -> C (degree nu_i, index m_i) gives nu_i cycles of length m_i, so supp(a) <= sum_{Z_i->C} m_i nu_i. At x in Z_i the local degree d_x >= m_i e_x, where e_x is the local degree of the polynomial map Z~_i=A^1 -> C~=A^1. Its finite ramification sums to nu_i-1. So (B) gives mu-1 >= sum m_i + sum m_i(nu_i-1) = sum m_i nu_i >= supp(a)+supp(b). K3 is valid; the proof should carry this line.
- The author's K1 also imposes (*) at the self-node of D. This is sound by the unibranch clause of Theorem A, but it is not load-bearing (runLm.log; my filter is mutual-only).
Result (mine, identical to run8.log): no class of degree 2..8 survives. VL8 is EXACT-COMPUTATION-SCOPED: it rests on Sage in two generic projections, independently confirmed by my tracker in the end projection. It is not a proof for mu>=9.

## 4. Controls and dimension two
The plane enters through the plane-curve complement (ZvK and the equisingular QC), Theorem A (source C^2, giving (*)), and the plane form of (B).
- 3D control: there is no plane complement or stratum, so Step 1 and Step 2 fail.
- (z^2,w^2) on C*xC*: (*) fails at the origin, the budget shifts by chi=0, and Lemma G fails.
- RK and C*xC pairs: Theorem A fails.
- Danielewski: the target is not A^2.
- Fold cusp: there is one component.
- Briancon: there is no mate, so there is no rho.
- Parallel parabolas: translation changes the contact at q. ST correctly uses in-stratum segments, and deg h is constant along them.
Each control fails at a line that uses the plane or the mate. None fails in a Keller-free line.

## 5. Files (review-opus/)
- xbm.py: tracker. Outputs V.g, L.g, S5n.g, S5c.g, S4n.g, S4c.g, S3n.g.
- prodtest.g: product test.
- rfilter.g: K0/K1/K3 filter.
- rfilter_lib.g + ctrl.g: Lemma G behavioural control.
All runs completed in under 120 s.
