# The first nonabelian nonproper-set candidates are duals of polynomial graphs; their complement group is the braid group, and Keller covers of the braid group

Author: coordinator (Fable 5.1), 21 September 2026, early morning. Status: section 1 is an exact author proof (relator algebra, three lines, plus certified input); section 2 is an author derivation plus a literature import that has NOT been read at theorem level; section 4 contains two author lemmas with a uniform proof and one classical import (Artin, Lin) read at abstract level only; everything else is conjecture or bounded computation. Not Luna-reviewed. Consumer: PLAN lane C, the peripheral-saturation and intersection-form routes, and note 06.

## 1. The (3,4) two-cusp complement is B_4 (exact)

Input: the certified unsimplified Zariski-van Kampen presentation `sage/G_cusp34b_full.g` of the complement of the curve xi -> (xi^3 - 3 xi, xi^4 + 4 xi^3 - 2 xi^2 - 12 xi) (type (3,4), two ordinary cusps and one node; the same relator set, up to renaming, was produced for the three seeded samples k34c2s1..3 of note 06). Write a = F1, b = F2, c = F3 for the three meridians on a generic fibre. The three relators are

    R3:  b a b a^-1 b^-1 a^-1                          i.e.  a b a = b a b
    R2:  c^-1 (b^-1 a^-1 b a b) c (b^-1 a^-1 b^-1 a b)
    R1:  c^-1 x c x c^-1 x^-1   with  x = b^-1 a b     i.e.  x c x = c x c

Using R3: b^-1 a^-1 (b a b) = b^-1 a^-1 (a b a) = a, and b^-1 a^-1 b^-1 a b = (b a b)^-1 a b = (a b a)^-1 a b = a^-1. So R2 says c^-1 a c a^-1 = 1, i.e. [a, c] = 1. Also b^-1 a b = a b a^-1 (multiply a b a = b a b on the left by b^-1 and on the right by a^-1). Conjugating R1 by a^-1, using a^-1 c a = c and a^-1 x a = a^-1 (a b a^-1) a = b, gives b c b = c b c. Hence

    G = < a, b, c | a b a = b a b,  b c b = c b c,  a c = c a >  =  B_4,

with a, b, c the standard generators sigma_1, sigma_2, sigma_3; the meridian of the curve is a standard half twist. Conversely the B_4 relators follow from R1-R3 by the same steps, so this is an isomorphism, not only a quotient. Fingerprint check (`sage/braid_fingerprint.g`, `braid_fingerprint.log`): B_4 and G_cusp34b have the same number of conjugacy classes of subgroups per index 1..7, namely [1, 1, 2, 5, 2, 12, 7], and the same counts of epimorphisms onto S3, A4, S4, A5, SL(2,3), PSL(2,7), PSL(2,8), PSL(2,11).

The (4,5) three-cusp sample k45c3s1 has per-index counts [1, 1, 1, 1, 2, 2] to index 6 and one S5 quotient, exactly as B_5; the (5,6) four-cusp sample k56c4s2 has [1, 1, 1, 1, 1, 3] to index 6 and one S6 quotient, exactly as B_6. These two are fingerprint matches, not proofs.

## 2. Why: c = r - 1 cusps means the curve is the affine dual of a polynomial graph

Let h be parametrized by (p, q) of type (r, s), gcd = 1, with c ordinary cusps at parameters where p' and q' vanish simultaneously. If c = r - 1 then p' = alpha prod (xi - xi_i) has no other roots, so q' = l(xi) p' with l a polynomial of degree s - r. For s = r + 1, l is linear, l = alpha xi + beta; after an affine reparametrization q' = xi p', i.e.

    dq/dp = xi,     q = xi p - P_1(xi),   P_1' = p,   deg P_1 = r + 1.

So the tangent line of h at the parameter xi is y = xi x - P_1(xi): h is the envelope of the lines y = xi x - P_1(xi), which is the affine (Legendre) dual of the graph y = P_1(x). Its cusps are the flexes of the graph (P_1'' = 0, r - 1 simple roots generically), its nodes the bitangents. A point (x, y) lies off h iff the polynomial P_1(t) - x t - y in t has no multiple root. Therefore

    A^2 minus h  =  { (x, y) : disc_t( P_1(t) - x t - y ) != 0 },

the (a_1, a_0)-plane section of the discriminant in the space of monic degree r + 1 polynomials with the other coefficients fixed. The complement of the full discriminant has fundamental group B_(r+1) (Arnold, Fox-Neuwirth). For r = 3 section 1 proves that this plane section already has fundamental group B_4. Literature that should settle the general case, to be read at theorem level before import: Zariski 1936 (the complement of the dual of a smooth plane curve of degree d, whose affine analogue this is), Dolgachev-Libgober 1981 (fundamental group of the complement of the discriminant of a generic plane section of the versal deformation of a simple singularity is the corresponding Artin group). The (a_1, a_0)-plane is not a generic plane in the strict sense, so the applicability of the Dolgachev-Libgober statement to this exact slice is an open literature check; the r = 3 proof and the r = 4, 5 fingerprints are the present evidence.

Conjecture G. For every irreducible polynomial curve of type (r, r+1) with r - 1 ordinary cusps and (r-1)(r-2)/2 nodes (the generic dual of a polynomial graph of degree r + 1), pi_1(A^2 minus h) = B_(r+1), with the meridian a standard generator.

Conjecture A (from the 21 abelian cells of note 06). Among irreducible m' = 1 polynomial curves whose affine singularities are nodes and ordinary cusps, the complement group is nonabelian only for (s, c) = (r + 1, r - 1). Every sampled cell with s >= r + 2, or with c <= r - 2, gave Z, including the cells outside Nori's inequality.

## 3. Consequence: the family reduces to representations of the braid group

Assume Conjecture G for the family (proved for r = 3). A Keller counterexample whose nonproper set is such a curve h gives a transitive monodromy rho: B_k -> S_mu, k = r + 1, mu > 1, in which the standard generator sigma (the meridian) fixes at least one point (a retained sheet, condition C2) and has a cycle of length at least 2 (a ramified missing sheet, generation bound), and which satisfies C3 and C4 of `../98-handover.md` section 4 (reviewed forms on main: C3P, C4).

Lemma A (cyclic images are excluded). If rho(B_k) is cyclic then, all sigma_i being conjugate, rho(B_k) = < rho(sigma) >; a transitive cyclic group acts regularly, so rho(sigma) has no fixed point when mu > 1. So every Keller cover has noncyclic image.

Lemma B (representations through the symmetric group with an intransitive stabilizer fail C4). Let rho be the composite B_k -> S_k -> Sym(S_k / K) for a subgroup K of S_k that is intransitive on {1..k}, and let H = rho^-1(Stab) be the stabilizer of a retained sheet, so that the permutations of the braids in H lie in a conjugate of K, which we rename K. For beta in H define L(beta) = the signed number of crossings between the strands starting in one K-orbit O and the strands starting outside O. Since braids in H map O-strands to O-strands, L is well defined, invariant under braid relations, and additive: a homomorphism H -> Z. It is nonzero: the pure braid A_(ab) with a in O, b not in O lies in H and has L = 2. Every lift of the meridian at a retained sheet is a conjugate of sigma lying in H whose permutation is a transposition (a b) in K, so a and b are in the same K-orbit; realizing it as a half twist along an arc from a to b with a thin support, no crossing with the other orbit occurs, so L = 0 on every lift. Hence the normal closure N of the lifts lies in ker L, a proper subgroup: C4 fails. The standard representation (K = S_(k-1), mu = k) is the case O = {1}; the action on j-subsets (K = S_j x S_(k-j)) is another. Computation (`test2_B4.log` .. `test2_B7.log`, `test_c1_c4_v2.g` applied to the presentations `G_B4.g` .. `G_B7.g`): for B_4 to degree 8 and B_5, B_6, B_7 to degree 7, the only representations passing the fixed-point filter and the crude C3 are the standard ones (and for B_4 one more of degree 8 with cycle type (1,1,1,1,4)); all fail C4 with H/N of nontrivial abelianization, as Lemma B predicts. No survivor.

Import (Artin 1947; Lin, "Braids and permutations", arXiv math/0404528, read at abstract level only). Every homomorphism B_k -> S_n has cyclic image if n < k, k != 4; every transitive homomorphism has cyclic image if 6 < k < n < 2k; for k > 6 there are, up to conjugation, exactly three transitive homomorphisms B_k -> S_(2k) with noncyclic image, all imprimitive; the transitive ones B_k -> S_k are the standard one up to conjugation for k != 4, 6 (Artin), with exceptional ones for k = 4 and 6.

Corollary (conditional on Conjecture G, the imports, and the reviewed necessary conditions). For a nonproper set of type (r, r+1) with r - 1 cusps and r + 1 = k >= 7, a Keller counterexample has covering degree mu = 2k realized by one of Lin's three imprimitive representations, or mu >= 2k + 1. The degrees mu < k and k < mu < 2k are excluded by Lemma A, and mu = k by Lemma B. For k = 4, 5, 6 the degrees up to 7 (8 for k = 4) are excluded by the computation.

## 4. What remains for this family, and what it means

1. Read Lin's three imprimitive representations of B_k into S_(2k) and test C2-C4 on them uniformly; they are explicit and the L-homomorphism argument may extend (imprimitive means a block system; if the meridian's fixed points and its 2-cycles sit inside blocks the linking count between blocks is again a homomorphism killing the lifts).
2. Degrees mu >= 2k + 1: no classification of transitive B_k -> S_mu exists in general. This is the genuine open problem for the family, in a clean form: classify transitive permutation representations of the braid group in which a standard generator has a fixed point, and show that none satisfies C3 and C4. It is a problem about one explicit group per k, not about all plane curves.
3. Conjecture G for all r (literature check first), Conjecture A for the other cells (the braid-factorization route of note 06 section 6), and then the m' > 1 relatives (curves of type (m'r, m'(r+1)) with the same cusp structure) and reducible unions with a dual-of-graph component, whose complement groups are computable by the same certified pipeline.
4. The peripheral-saturation route of the reviewed packet 16 asks whether Gamma = G for these curves; since G = B_4 and the meridian is sigma_1, Gamma is the subgroup generated by sigma_1 and the push-offs of the loops of h^o, computable from the braid monodromy. A negative answer for the standard representation is already implicit in C3P: the retained sheets 3, 4 of the degree-4 cover are separate Gamma-orbits, so rho(Gamma) is intransitive for that (non-Keller) rho; this says nothing about Keller covers.

## 5. Files

`sage/G_cusp34b_full.g` (input presentation), `sage/braid_fingerprint.g`, `sage/braid_fingerprint.log`, `sage/G_B4.g` .. `sage/G_B7.g`, `sage/test2_B4.log` .. `sage/test2_B7.log`, `sage/test_c1_c4_v2.g`. Reproduce:

    cd research/unblock-round-20260920/torsion/sage
    gap -q -b braid_fingerprint.g                                  # writes braid_fingerprint.log, about 10 minutes
    gap -q -b -c 'name := "B5"; mumax := 7;' test_c1_c4_v2.g       # about a minute
