# Paper proofs for the reducible sector: the k-component Euler bound and product actions

Author: coordinator (Fable 5.1), 21 September 2026. AUTHOR-PROOFS; not Luna-reviewed. Inputs: the reviewed identity (E1), the reviewed C3P theorem, note 15 (fingerprint B_4 x B_4 for two dual-of-graph (3,4) curves through O).

## 1. The k-component Euler bound

Let D = h_1 cup .. cup h_k be an admissible nonproper set whose components are dual-of-graph (3,4) curves through O (2 cusps and 1 node each), meeting each other affinely in I_(ij) ordinary nodes (I_(ij) = 16 - (intersection multiplicity at O)). Special points: the 2k cusps (1 branch), the k nodes (2 branches), the sum_(i<j) I_(ij) intersection nodes (2 branches). For component i, beta_i = 4 + sum_(j != i) I_(ij). With m_i = mu - d_i missing sheets over h_i and n_p >= 0, (E1) gives

    sum_i (mu - d_i)(beta_i - 1) = sum_p (mu - n_p) - (mu - 1) <= mu (3k + sum_(i<j) I_(ij)) - mu + 1.

For I_(ij) = I constant this is

    sum_i m_i <= [ mu (3k - 1 + k(k-1) I / 2) + 1 ] / (3 + (k-1) I).                       (EB_k)

For k = 1: mu <= 1 + 3d (note 09). For k = 2, I = 9 (the certified sample two_dual34 has 9 affine intersection points): d_1 + d_2 >= (10 mu - 1)/12, so the two retained fractions average at least 5/12. As k grows the right side of (EB_k) is asymptotically mu k / 2: on average each component must retain at least half of the sheets, more than the one third of the irreducible case. Equality in (E1) (test T2) additionally fixes sum_p n_p; the inequality is what a scan uses first.

## 2. Product actions

Hypothesis (P): G = pi_1(A^2 minus D) = G_1 x .. x G_k with the meridians of h_i in the factor G_i (fingerprint-exact for k = 2, note 15), and (H*): for every i the peripheral subgroup Gamma_i contains G_j for all j != i. (H*) holds when the meridians of h_j at the I_(ij) points of h_i cap h_j generate G_j; these are half-twists of B_4 along I_(ij) >= 9 arcs, and three suitably placed half-twists already generate B_4, so (H*) is expected and is checkable from the marked braid data of the union; it is not proved here.

Lemma 2.1. Under (P) and (H*), for a transitive action rho satisfying C2 and C3P, the retained set R_i is a union of orbits of G_(i^) := prod_(j != i) G_j, all these orbits have the same size b_(i^) (G_(i^) is normal in G, so its orbits are blocks), and d_i >= b_(i^), b_(i^) divides d_i. Moreover G_i acts transitively on the mu / b_(i^) orbits of G_(i^).

Proof. R_i is Gamma_i-invariant (C3P) and Gamma_i contains G_(i^); the orbits of a normal subgroup of a transitive group are blocks of equal size; R_i is nonempty (C2); transitivity of G = G_i x G_(i^) on Omega induces transitivity of G_i on Omega / G_(i^). QED.

Corollary 2.2 (k = 2, I = 9). Combining Lemma 2.1 with (EB_2): b_1 + b_2 <= d_2 + d_1 and d_1 + d_2 >= (10 mu - 1)/12 are compatible, but Lemma 2.1 also gives d_1 = e_1 b_2 with e_1 the number of G_2-orbits contained in R_1, and the meridian m_1 fixes every point of R_1, so m_1 acts trivially on e_1 of the mu / b_2 orbits of G_2 and G_1 permutes these orbits transitively; the induced action of G_1 = B_4 on Omega / G_2 is a transitive B_4-action of degree mu / b_2 in which the half-twist m_1 fixes at least e_1 >= 1 points and, if b_2 < mu, moves at least one. So every irreducible-sector obstruction (notes 08, 09: C/22 for the strand image, the Euler window, the finite-image results) applies to the induced action of each factor on the orbit space of the others. In particular if the irreducible B_4 programme proves that no transitive B_4-action of degree > 1 with a fixed half-twist point satisfies the source conditions inherited by the quotient, then under (P) and (H*) each G_(i^) must be transitive (b_(i^) = mu), i.e. R_i = Omega for all i, which contradicts the existence of a missing sheet over h_i. That is the reduction of the reducible sector to the irreducible one, conditional on (P), (H*) and on identifying which source conditions descend to the orbit space (C2 descends as stated; the Euler condition must be recomputed for the quotient action, which is the induced action on a smaller set and is not itself a Keller cover).

## 3. What is proved and what is not

Section 1 is unconditional given (E1). Lemma 2.1 is unconditional given (P) and (H*). Corollary 2.2's last step is a programme, not a theorem: the descent of the Euler condition to the orbit space is not established, and (P), (H*) are fingerprint-level.

## 4. Descent lemma for T1 (added 21 September, later)

Lemma 4.1. Let G = G_1 x G_2 act transitively on Omega with stabilizer H of omega_0, let the meridians of component 1 lie in G_1, and let the retained set R_1 be a union of G_2-orbits (this holds under (H*), since Gamma_1 contains G_2, and R_1 is Gamma_1-invariant by C3P). If T1 holds for (H, R), i.e. H is the normal closure in H of the lifts of the meridians at the retained sheets, then the induced G_1-action on the block space Omega / G_2, with retained set R_1 / G_2, also satisfies T1: its point stabilizer H_1 = pr_1(H) is the normal closure in H_1 of the lifts of m_1 at the retained blocks.

Proof. The stabilizer in G of the block omega_0 G_2 is H G_2, whose image under pr_1: G -> G_1 is pr_1(H) = H_1, the stabilizer of the block in the induced action. A surjective homomorphism carries normal generators to normal generators: H = << lifts >>_H gives H_1 = << pr_1(lifts) >>_(H_1). The lifts of m_2 (component 2) lie in G_2 and project to 1; a lift of m_1 at a retained sheet omega in R_1 is t^-1 m_1 t with t omega_0 = omega, and pr_1 of it is pr_1(t)^-1 m_1 pr_1(t), the lift of m_1 at the retained block pr_1(t) [omega_0] = [omega] (the block of omega is retained because R_1 is a union of G_2-orbits). So H_1 is the normal closure of the lifts of m_1 at the retained blocks. QED.

Consequences. (a) Every T1-obstruction proved for irreducible actions (C/22: the strand image of the stabilizer is S_k and P_k acts transitively; the B_3 theorem of note 08; the small-index C4 failures) applies to the block action of each dual-of-graph factor of an admissible union, with the retained blocks as retained set. (b) T2 does not descend in this form (the Euler count of the union is not the Euler count of a block action); the union's T2 is the k-component identity of section 1. (c) With note 23, the reducible sector under Conjectures A' and P is: transitive actions of B_(r+1)^a x Z^b whose every B_(r+1)-factor block action satisfies T1 (hence C/22 and the finite-image constraints), subject to the union Euler identity (EB_k). In particular, if the irreducible programme proves that no transitive B_(r+1)-action with a retained half-twist fixed point satisfies T1, then (H*) forces every G_2 to act transitively on Omega (all blocks retained is impossible with a missing sheet), i.e. the reducible sector dies with the irreducible one, without any descent of T2.
