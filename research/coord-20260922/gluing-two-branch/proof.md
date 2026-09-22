# Two-branch gluing residual: the defect identity and the edge M = mu/2

| Card | |
|---|---|
| Claim | (Sigma) irreducible S_F: sum over finite singular z of Delta_z = d - 1 (d = mu - M, Delta_z = mu - n_z - b_z M). EDGE: if M = mu/2 then EVERY multibranch point is an edge point (b=2, n=Delta=0) and the unibranch singular points carry total defect mu/2 - 1 >= 1; so the edge is EXCLUDED when S_F has no cusp with non-abelian local monodromy (e.g. all singular points multibranch). LM: at an edge point the two local meridians have complementary supports. |
| Status | Sigma, EDGE, LM: AUTHOR-PROOF. B_4-curve scan: EXACT-COMPUTATION-SCOPED. Lin-Zaidenberg Theorem A: QUOTED-CHECKED (PDF p.1), so CUSP is now unconditional up to its own review. Edge in general: OPEN. |
| Base | fea28153 (HEAD moved to d68ae960 during the work; no input file changed). Writes only this directory. |
| Depends | Theorem A (Z_i disjoint, unibranch, normalization A^1), X normal finite of degree mu, identity (1) of T123/09 used as the DEFINITION of Delta_z, Gtilde ≅ A^1, chi(C^2)=1. Not used: packets 07-09, (P)/(D), Borisov caps. |
| Relation | Sigma is (B) rewritten: equivalent to it given Riemann-Hurwitz for Z_i -> Gtilde (Section 2). New content is the per-point form and the EDGE consequences. |
| Controls | Punctured plane C^* x C: Sigma reads sum Delta = d - chi(source) = d; control has smooth S_F, d = 0, so it satisfies the chi = 0 form and fails the Keller form exactly at the -1. Vitushkin: no finite normalizer, Gtilde need not be A^1, Sigma undefined. B_4 edge covers: fail by exactly one (sum Delta = d). |
| Survivors | none found: on the (3,4) curve (t^3-3t, t^4-2t^2) (node + two cusps, pi_1 = B_4) the only edge actions of index <= 13 are covers 1-3 (mu = 4, 8, 12), each with sum Delta = d, i.e. chi(X\Z) = 0. |
| First gap | A LOWER bound sum_cusps Delta_z >= d (equivalently chi(X\Z) <= 0) for edge data, as seen on all B_4 edge covers. Local monodromy cannot give it: a Whitney cusp realizes Delta = 1 with a smooth germ. |

## 1. Setting and notation

F Keller, noninvertible; pi: X -> C^2 the finite normalizer (degree mu), Z = X\C^2 =
disjoint Z_i (Theorem A: unibranch, normalization A^1), S_F irreducible, so its
normalization nu: Gtilde -> S_F has Gtilde ≅ A^1 (image of A^1, one place). Over a
generic y in S_F the fibre has d points of C^2 (unramified) and Z-points of total
multiplicity M = sum f_i m_i = mu - d (f_i = deg(Z_i -> Gtilde)). A := F^{-1}(S_F), a
closed curve in C^2; Abar its closure in X, Abar~ its normalization, E := Abar~ \ A~
(the places of A at points of Z). At a finite point z with b_z analytic branches, n_z
= #(F^{-1}(z)), and for x in pi^{-1}(z) on Z_i the germ Z_i,x maps onto ONE branch
beta_x with degree t_x; d_x = t_x m_i + c_x, where c_x counts C^2-sheets near x over
beta_x. Then mu = n_z + Delta_z + b_z M with Delta_z = sum_x c_x >= 0 (identity (1)).

Local facts (local group of a smooth germ is Z): at a smooth point of S_F each
x in Z is a cyclic germ, t_x = 1, c_x = 0, and pi^{-1}(S_F) near x is Z_i,x only.
Hence Abar meets Z only over singular points, and Z_i -> Gtilde ramifies only there.

## 2. Theorem Sigma (AUTHOR-PROOF)

**Theorem.** sum_z Delta_z = d - 1, the sum over the singular points of S_F.

*Proof.* (a) C^2\A -> C^2\S_F is finite etale of degree mu, and
chi(C^2\S_F) = 1 - chi(S_F) = beta := sum_z (b_z - 1). So chi(A) = 1 - mu*beta.
(b) F is a local isomorphism, so A has n_z points over z, each with b_z branches, one
over each branch of S_F: chi(A) = chi(A~) - sum_z n_z(b_z - 1).
(c) Abar~ -> Gtilde is finite (pi is) of degree d and unramified at points of A~ (a
branch of A maps isomorphically to a branch of S_F). Riemann-Hurwitz on this proper
map: chi(Abar~) = d - R, R = sum_{P in E}(e_P - 1). Over the point g of Gtilde of a
branch at z the degrees sum to d, and n_z of them are A~-points with e = 1, so
sum_{P in E over g} e_P = d - n_z; hence R + #E = sum_z b_z (d - n_z).
(d) chi(A~) = chi(Abar~) - #E = d - sum_z b_z(d - n_z). Combine with (a), (b):
d - sum_z [b_z d - n_z] = 1 - mu sum_z (b_z - 1), i.e.
sum_z [mu - n_z - b_z(mu - d)] = d - 1. The bracket is Delta_z. QED.

For a source V with finite normalizer the same proof gives sum Delta_z = d - chi(V).
*Equivalence with (B).* (B) minus Sigma is M - sum_i m_i = sum_z sum_x (t_x - 1) m_i,
which is sum_i (f_i - 1) m_i by Riemann-Hurwitz for A^1 -> Gtilde (ramification only
over singular points, Section 1). So Sigma adds no global input; it localizes (B).

## 3. Lemma LM (local monodromy at an edge point; AUTHOR-PROOF)

Let z have b = 2 and n_z = Delta_z = 0, local meridians gamma_1, gamma_2 (conjugates of
the global meridian), local group G_z. Orbits of G_z <-> points of pi^{-1}(z) (X normal),
all on Z. Split sheets S_j = union of orbits with beta_x = beta_j; |S_1| = |S_2| = M.
(i) On an orbit with beta_x = beta_1, every sheet over beta_2 near x is a C^2-sheet, so
gamma_2 acts trivially; since the orbit is G_z-invariant, the whole normal closure of
gamma_2 does, and the action factors through pi_1(B\beta_1) (the knot group of beta_1).
(ii) gamma_1 moves exactly supp S_1 minus the cycles of Z_i with m_i = 1; so
supp(gamma_1) and supp(gamma_2) are disjoint and fill {1..mu} when all m_i >= 2.
(iii) If beta_1 is smooth, pi_1(B\beta_1) = Z, so each side-1 germ is cyclic and smooth:
t_x = 1, d_x = m_i, and Abar passes through x with gcd(m_i, I) branches (I = (beta_1.beta_2)_z),
each of ramification m_i/gcd over beta_2.
(iv) Node separation (pi1-lattice test "node") is passed automatically.
CUSP's mechanism stops here: G_z is not the global group, and (i)-(iii) are realized
locally (w^m = u over a node), so no local contradiction exists.

## 4. Corollary EDGE (AUTHOR-PROOF)

Suppose some b=2 point has n_z = Delta_z = 0, i.e. M = mu/2 = d.
(a) For every multibranch z: 0 <= Delta_z = mu - n_z - b_z M <= mu(1 - b_z/2). So b_z = 2,
n_z = Delta_z = 0: every multibranch point is an edge point (and b >= 3 never occurs).
(b) By Sigma, the unibranch singular points (cusps) carry sum Delta_z = d - 1 = mu/2 - 1.
(c) mu >= 4: if all m_i = 1 the meridian acts trivially, rho is trivial (pi_1 is normally
generated by one meridian), contradicting transitivity; so M >= 2 and d - 1 >= 1.
(d) A cusp with Delta_z > 0 has x with c_x > 0 and m_i >= 2: on that local orbit the
meridian has both fixed and moved points, so the local image is NOT abelian (a transitive
abelian group acts regularly).
**Exclusion.** The edge is impossible when S_F has no unibranch singular point with
non-abelian local monodromy image; in particular for S_F whose singular points are all
multibranch (nodal, tacnodal, ...), and whenever every cusp's local image is abelian, or pi_1(C^2\S_F) is abelian.
(e) In the (3,4), b = 2 case the 09 list gives mu in {12, 6, 4} (A = 1, 2, 3); mu = 4 is
also Domrina-Orevkov's scope (irreducible ramification curve; not re-read here).

## 5. Computation on the B_4 curve (EXACT-COMPUTATION-SCOPED)

`curve.sage`: S_F = (t^3-3t, t^4-2t^2), implicit f = x^4+6x^2y-y^3-2x^2+6y^2-9y, singular
points (0,3) node and (+-2,-1) ordinary cusps; Sage ZvK gives <x0,x1,x2 | [x0,x2],
x1x2x1=x2x1x2, x1x0x1=x0x1x0> = B_4 (node <x0,x2>). It is the curve of pi1-lattice.
`sigma_check.py` (independent recount, own orbit code) on the 118+1 covers of
pi1-lattice/covers.txt: edge-type actions (supp s1, supp s3 disjoint, 2M = mu) are exactly
covers 1, 2, 3 (mu = 4, 8, 12; s1 of type 2, 4, 6 plus fixed points). Each has
sum_cusps Delta = d, not d - 1, and chi(X) - 1 = 0 < s: (B) fails by one. No index-6 edge action exists
(so the 09 datum mu = 6, A = 2 is absent on this curve). Cross-check: pi1-lattice's chi test
(a different formula) gives chi(X) - 1 = 0 on 1-3; with s = 1 (f = 1) the general form
sum Delta = d - chi(X) + s returns sum Delta = d, as recounted.
`c37b.sage a b`: (3,7) curves (t^3-3t, t^7+a t^5+b t^3+c t), c = -7-5a-3b (cusps at t = +-1),
for (a,b) = (0,0), (1,0), (0,1), (-2,1): 6 singular points each and pi_1(C^2\S_F) = Z. A cyclic
image makes the meridian a mu-cycle (d = 0), so no edge datum exists on these curves.

## 6. Controls

* Punctured plane (u,v) = (z^m + w^2 + w^3, w) on C^* x C: S_F = {u = v^2+v^3} smooth,
  d = 0, M = m; the general form sum Delta = d - chi(V) = 0 holds with chi(V) = 0. Sigma
  (with -1) fails there exactly at chi(source) = 1; EDGE never starts (no multibranch).
* Vitushkin-type non-algebraic data: Section 2(c) needs a finite map Abar~ -> A^1 of
  finite degree and finitely many singular points; neither exists without a finite
  normalizer, and LM's orbit/point correspondence needs normal X.
* B_4 edge covers 1-3: pass node, ubr, loc, cop, genmax (lattice_fox.log); they fail
  Sigma by one (punctured-plane signature chi(X\Z) = 0).

## 7. First gap and next step

Needed: for edge data, sum_cusps Delta_z >= d (or chi(X\Z) <= 0). Candidates:
(i) the pole order of a generic source coordinate along Z restricted to the places E of
A (Abar~ carries ALL d sheets over each edge branch into E); (ii) scan further polynomial
curves with nodes and non-abelian cusp images in the regime b(p+q) <= pq; the (3,7) curves
with x = t^3-3t tried here all have pi_1 = Z, so (4,5) or other (3,7) x-polynomials are next.
Local cusp data per singular point needs Sage braid monodromy (not implemented here).
