# Edge M = mu/2 on (3,4) and (3,5) polynomial curves: complete singularity census and reduction to five curves

| Card | |
|---|---|
| Claim | (i) Conductor identity (a): sum_z 2delta_z = (p-1)(q-1) (Sec. 1, two derivations). (ii) Census: for p = 3 the finite singularities are the roots of an explicit polynomial Q of degree q-1 in sigma = s+t (Sec. 2). The admissible edge combinatorics (a b = 2 point plus a unibranch singular point) are 3 classes for (3,4) and 9 classes for (3,5) (Sec. 3). (iii) (3,4) edge EXCLUDED for every polynomial curve and every mu <= 12, which covers all of 09's list mu in {4,6,12}. (iv) (3,5): 4 of the 9 classes are excluded for all mu (pi_1 = Z). The other 5 are single explicit curves. At mu = 6 and 10, L8 and L9 are excluded, and L4 and L7 are excluded at mu = 6. There is ONE edge-type candidate: L5 (A4+A2+A1), mu = 6, image A_6, meridian = 3-cycle. It needs the local Sigma test. |
| Status | (i) AUTHOR-PROOF. (ii)-(iii) AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED; (iii) is CONDITIONAL on T123/09 (mu list) for the claim "all mu". (iv) EXACT-COMPUTATION-SCOPED; a partial exclusion, not a theorem. Reviews: none. |
| Base | bbe041be (HEAD moved to 5b3b1556 during the work; no input file changed). Writes only this directory. |
| Depends | gluing-two-branch Sigma, EDGE, LM (AP); T123/09 capacity (P),(D) (CONDITIONAL, review-sonnet); gluing-two-branch Sec. 5 B_4 scan (ECS); stratum constancy of pi_1 (Lemma T, standard, stated). |
| Controls | Punctured plane C*xC: S_F is smooth, so the census never starts (no b=2 point); Sigma fails at chi(source)=1 (Sec. 5). B_4 edge covers: survive the census and the edge-type filter, and die only at Sigma (sum Delta = d), line C1. C3 control: (a) is a plane-curve genus formula with no analogue for a branch surface, line 1.1. Briancon: has no S_F and no rho, so it fails at the first line (a Keller rho). Henon: mu = 1, S_F empty. RK factory: passes (ii) on its own target curve. It fails only at Sigma's chi = 1 line, because chi(Omega) != 1. |
| Where (a)/(b) enter | (a) plus the parametrization structure make the census finite: only 3 cusps are possible, at x' = 0, and A3+A2 in (3,4) is forced into D5 (Sec. 2-3). A topological configuration has neither. (b) Lin-Zaidenberg does NOT apply: S_F has a b = 2 point, so it is not homeomorphic to C. |
| First gap | The local Sigma test on L5 at mu = 6. It needs local meridian words from braid monodromy. Then the scans at mu = 10 (L4, L7) and mu = 30 (all 5 curves). Sibling edge-scan-graph-duals reached L5's group but had no parametrization. Here it is: (t^3-3t, t^5-5/2 t^4+5t^2-5t). |
| Survivor | None yet. L5 at mu = 6 is an edge-TYPE datum (cycle type only), not yet a Sigma/(E1)-(E3) survivor. |

## 1. The conductor identity (a)

Let S be the image of t -> (x(t), y(t)), with deg x = p < deg y = q and gcd(p,q) = 1, and let its closure in P^2 have degree q.
**1.1 (genus formula).** At infinity, [x:y:1] = [s^{q-p}u : 1 : s^q v] with s = 1/t and u(0)v(0) != 0. After reparametrizing, the germ is (s'^{q-p}, s'^q * unit), with gcd(q-p, q) = 1. Its only characteristic pair is (q-p; q), so delta_inf = (q-p-1)(q-1)/2. The curve is rational, so 0 = (q-1)(q-2)/2 - delta_inf - sum_z delta_z. This gives
**sum_z 2delta_z = (p-1)(q-1).** This is the only step that uses plane-curve genus theory, and the C3 control has no analogue of it.
**1.2 (cross-check, Kouchnirenko/Broughton).** The implicit f has leading weighted form a x^q - b y^p, so f is convenient and nondegenerate at infinity. Its global Milnor number is (p-1)(q-1), and it has no atypical values at infinity. So chi(S) = 1 - (p-1)(q-1) + sum mu_z. Together with chi(S) = 1 - sum(b_z - 1) and mu_z = 2delta_z - b_z + 1, this gives the same identity. Both derivations also agree with the degree of Q in Sec. 2 and with the Tjurina totals in the logs, for every representative.
**1.3 (multiplicity).** A vertical line meets S in exactly p points, so mult_z(S) <= p = 3. Capacity (09 (B)) gives b_z <= 2 for (3,4) and (3,5).

## 2. The sigma-polynomial for p = 3 (normal form and dictionary)

Up to affine changes of target and parameter, x = t^3 - 3t or x = t^3, and y has no t^3 term. For (3,4) this is y = t^4 + c t^2 + e t; for (3,5) it is y = t^5 + a t^4 + b t^2 + c t. Double points are pairs s != t with equal image. Put sigma = s+t. Then st = sigma^2 - 3 (respectively sigma^2), and the y-condition is one polynomial Q(sigma) of degree q-1:
- (3,4), x = t^3-3t: Q = -sigma^3 + (6+c) sigma + e.
- (3,5), x = t^3-3t: -Q = sigma^4 + a sigma^3 - 3 sigma^2 - (6a+b) sigma - (9+c).
- (3,5), x = t^3: -Q = sigma^4 + a sigma^3 - b sigma - c.
So the elementary symmetric function e_2 of the roots is forced: e_2 = -3 for x = t^3-3t, and e_2 = 0 for x = t^3. The other e_i are free.
Dictionary, checked on every representative by point count and Tjurina total:
- A root sigma = +-2 is the cusp at t = +-1 (s = t). For x = t^3, the cusp root is sigma = 0.
- A cusp root of multiplicity k gives A_{2k}.
- Any other root of multiplicity k gives A_{2k-1}.
- The root -+1 is special. It is the pair (+-1, -+2), whose second branch passes through the cusp at t = +-1. With the cusp root present it produces D5 (the root doubled), E7 (tripled) or D7 (with an A4 root).
- A cusp exists only where x' = 0. Hence p = 3 allows at most 2 cusps, and E6 = (t^3, t^4) arises only for x = t^3.

## 3. Census (b = 2 point + unibranch singular point, total delta = q-1)

**(3,4)**, total delta = 3:
- C1: A1 + 2A2, roots {2,-2,0}. A single curve: the B_4 curve.
- C2: A1 + A4, roots {2,2,-4}. A single curve, (t^3-3t, t^4+6t^2-16t).
- C3: 2A1 + A2. A two-parameter stratum.
- NOT REALIZED: A3 + A2. The roots {1,1,-2} give D5 (one point, (2,0)), so there is no unibranch point and EDGE excludes it.
- EDGE also excludes, for lack of a cusp: 3A1, A3+A1, A5, D5.
**(3,5)**, total delta = 4, with e_2 = -3 unless stated (x = t^3 for L9):
- L1: A2 + 3A1. Two-parameter stratum.
- L2: 2A2 + 2A1, roots {2,-2,r,1/r}.
- L3: A4 + 2A1.
- L6: A2 + A3 + A1.
- L4: A6 + A1, roots {2,2,2,-5/2}.
- L5: A4 + A2 + A1, roots {2,2,-2,1/2}.
- L7: A4 + A3, roots {2,2,-7,-7}.
- L8: A2 + D5, roots {2,-1,-1,-2}.
- L9: E6 + A1, the curve (t^3, t^5 + t^4).
L4, L5, L7, L8 and L9 are single curves up to t -> -t and scaling.
Forced collapses:
- A5 + A2 needs (r+1)^2 = 0, which gives E7.
- 2A2 + A3 needs r = +-1, which gives L8.
- A4 + A3 at r = -1 gives D7.
- 3 cusps are impossible.
- b = 3 points are excluded by capacity (3*8 > 15).
Each class was checked by Sage: the number of singular points and the Tjurina total equal sum(2delta - b + 1) (out_*.txt).

## 4. Exclusions

**Lemma T (stated, standard).** Consider a connected stratum of polynomial curves of fixed type (p,q) and fixed local types. On it, (C^2, S) is topologically constant: the Milnor numbers and the (p,q) place at infinity are constant, and f is tame (1.2). Each stratum is open in an irreducible parameter set (the cusp locus is parametrized by (t_0, c)), so it is connected. This lemma is used only for the two-parameter and one-parameter strata. Every one of them was also checked at a second point (s_*.txt).

**Abelian classes (all mu).** pi_1(C^2\S) = Z holds for C3, L1, L2, L3 and L6 (pi1_34.sage, pi1_35.sage), each at two points of its stratum. In that case rho is cyclic and the meridian is a mu-cycle, so d = 0. That is not an edge: EXCLUDED by EDGE(d).

**C2 (3,4).** There are 12 subgroups of index <= 12, and all have cyclic image (c2_lowindex.g, simplified presentation). An independent libgap run on the unsimplified meridian presentation finds no nonabelian transitive image of degree <= 10 (m_C2.txt). This EXCLUDES mu <= 12.
**C1 = B_4.** gluing-two-branch Sec. 5: the edge covers mu = 4, 8, 12 all have sum Delta = d. The edge is EXCLUDED for mu <= 13 at line C1.
**Consequence.** Every (3,4) polynomial curve with a b = 2 point fails the edge for every mu <= 12. With 09 (mu in {4,6,12}) this is all mu, CONDITIONAL on 09.

**(3,5) nonabelian classes.** An edge requires fix(meridian) >= mu/2. At an edge, fix = d + #{sheets with m_i = 1} and M = mu/2. The table lists the transitive nonabelian images of degree n, from merid.sage (unsimplified ZvK presentation, generator 1 = meridian). 09's (3,5) edge list is mu in {6, 10, 30}.

| class | index scanned | edge-type images (fix >= n/2) | verdict at mu in {6,10} |
|---|---|---|---|
| L4 A6+A1 | <= 6 (10 timed out) | none (no nonabelian image at all) | mu=6 excluded; mu=10 open |
| L5 A4+A2+A1 | <= 6 | (6, meridian 3-cycle, image of order 360 = A_6) | **mu=6 candidate** |
| L7 A4+A3 | <= 6 | none (only (5,3-cycle), (6, two 3-cycles)) | mu=6 excluded; mu=10 open |
| L8 A2+D5 | <= 10 | none (meridian moves 5 of 6, or all 10) | excluded at 6, 10 |
| L9 E6+A1 | <= 10 | (4, transposition, S_4), (8, 4-cycle, order 192) | excluded at 6, 10 (4 and 8 are not in 09's list) |

mu = 30 is open for all five curves, and mu = 10 is open for L4 and L7.

## 5. L5 at mu = 6: what the survivor test needs

The data: M = 3 = d, a single Z-cycle of length m = 3, and no m_i = 1 sheets, so the C^2-sheets are exactly the 3 meridian-fixed sheets.

At a unibranch point z, the Z-orbits have size >= 3. So n_z = #(common fixed points of G_z), and Delta_z = 3 - n_z.

Sigma (Keller) requires n_{A4} + n_{A2} = 4. The control-type value sum Delta = d requires n_{A4} + n_{A2} = 3.

At the node, EDGE/LM requires n = 0: the two local meridians must have disjoint supports.

The end test (E1)-(E3) with h = 1: A_6 has trivial centre, so N = 1 and D = 6. A genus-0 triple (x of type 3^2, y of type 5.1, a of type 3.1^3) has cycle deficit 4 + 4 + 2 = 10 = 2*6 - 2. So the end count alone does NOT kill it. Existence of such a triple compatible with rho has not been checked.

Missing: local meridian words at the three singular points, taken from Sage braid_monodromy of the displayed parametrization. After that, Sigma and (E1)-(E3) decide L5 at mu = 6.

If L5 at mu = 6 passes Sigma, LM, (E1)-(E3) and 09's cap data (A = 5, r = 2), it becomes a survivor. The next missing algebraic input would then be the realization of a degree-6 Keller cover with this rho. This is exactly where the RK factory shows that a topological cover of Omega is not enough.

## 6. Why this is not the implication asked for

No uniform proof of chi(X\Z) <= 0 was found. The exclusions are class-by-class:
- pi_1 = Z;
- no edge-type image;
- Sigma failing by one on B_4.
The conductor identity is load-bearing only through the census: it makes the curve list finite and explicit. It does not enter the inequality itself.

Punctured-plane line: C*xC has smooth S_F, so Sec. 3 is empty for it. Sigma with chi(V) = 0 reads sum Delta = d. This is the same equality that the B_4 covers satisfy and the Keller case forbids.

Files: pi1_34.sage, pi1_35.sage, strata_check.sage, merid.sage, c2_lowindex.g; logs out_*.txt, s_*.txt, m_*.txt, m6_*.txt.
