# Counterexamples are exactly the contractible, simply-connected-at-infinity finite covers: the Ramanujam equivalence

Author: coordinator (Fable 5.1), 21 September 2026. AUTHOR-PROOF using two classical theorems that must be imported at theorem level before load-bearing use: Fujita (a smooth contractible complex algebraic surface is affine; Fujita 1982, "On the topology of non-complete algebraic surfaces") and Ramanujam 1971 (a smooth contractible affine surface that is simply connected at infinity is isomorphic to C^2). Not Luna-reviewed. Consumer: PLAN lanes C and D0; notes 08-10.

## 1. Setting

Let h be a (candidate) nonproper set, G = pi_1(A^2 minus h), H < G of finite index mu, rho the action on Omega = G/H, and R a nonempty union of Gamma-orbits of fixed sheets of the meridians (the retained set; C3P). Let Ybar_H be the normalization of A^2 in the corresponding degree-mu cover and

    X_(H,R) := Ybar_H minus (all components over h except the retained ones).

X_(H,R) is smooth and the map F: X_(H,R) -> A^2 is etale (purity of the branch locus: Ybar_H is normal, F is finite and unramified in codimension one over the retained components, so it is etale there), quasi-finite, and non-proper when mu > 1 (some sheet is missing over h since the meridian is nontrivial in a transitive action of degree > 1).

## 2. Theorem

(a) If F = (P, Q): A^2 -> A^2 is a Keller counterexample with nonproper set h, then A^2 = X_(H,R) for H = pi_1(A^2 minus Sigma) and R its retained set. (This is the reduction chain of `../98-handover.md`: Zariski's main theorem, X open in Ybar with complement the missing divisors.)

(b) Conversely, if X_(H,R) is contractible and simply connected at infinity, then X_(H,R) is isomorphic to A^2 (Fujita: contractible smooth surface implies affine; Ramanujam: affine, contractible, simply connected at infinity implies A^2), and F: X_(H,R) = A^2 -> A^2 is a polynomial map whose Jacobian determinant is a nowhere vanishing polynomial, hence a nonzero constant: a Keller map. It is not injective (mu > 1) hence not an automorphism. So it is a counterexample to JC2.

Consequently: JC2 is false iff there exist h, H, R with X_(H,R) contractible and simply connected at infinity; and JC2 is true iff for every admissible h (Jelonek-Chau) and every (H, R), at least one of

    (i)   pi_1(X_(H,R)) = H / N_ret = 1                        (C4),
    (ii)  b_2(X_(H,R)) = 0, i.e. the exact Euler equality        (E1 with b_1 = 0),
    (iii) pi_1 at infinity of X_(H,R) is trivial                  (the S^3 / filled-end condition)

fails. (Contractibility of a smooth affine surface is equivalent to pi_1 = 1 and H_2 = 0, since the surface has the homotopy type of a 2-complex and H_2 is free; b_2 = 0 gives H_2 = 0 as it is torsion-free for a 2-complex with... more carefully: H_2 of a 2-complex is free abelian, so b_2 = 0 implies H_2 = 0, and pi_1 = 1 with H_2 = 0 gives contractibility by Hurewicz and Whitehead.)

## 3. What this changes

1. Obstruction and construction are the same problem. Every candidate (h, H, R) is decidable: (i) by coset enumeration, (ii) by the fixed-point counts of the local groups (notes 09, 10), (iii) by computing the boundary 3-manifold of X_(H,R) (the mu-fold cover of the link at infinity of h with the retained ends filled: the repository's Z_rho) and its fundamental group, a graph-manifold computation. A candidate passing all three is a counterexample, full stop.
2. The universal theorem needed for JC2 is exactly "no (h, H, R) passes (i)-(iii)". Kaliman's condition (note 10) and the plane-boundary theorem are consequences of (i)-(iii) plus the structure of A^2, useful as fast filters but not additional hypotheses.
3. For the first nonabelian family (G = B_(r+1)): the degree-342 cover of B_4 passes (i), fails (ii) (b_2 >= 197), so (iii) was never needed there. The systematic search for candidates should order the tests (ii), (i), (iii) by cost.
4. The dimension-three counterexamples (Alpoge) are consistent with this picture: there the analogue of Ramanujam fails (contractible threefolds simply connected at infinity need not be A^3), which is exactly why the plane case is special.

## 4. Literature to import at theorem level

Fujita 1982 (Publ. RIMS 18 or J. Fac. Sci. Univ. Tokyo 29), Theorem on contractible surfaces being affine; Ramanujam 1971, Ann. of Math. 94, "A topological characterisation of the affine plane as an algebraic variety", main theorem; Gurjar-Miyanishi for the smooth-contractible-affine classification as a cross-check. Purity of the branch locus (Zariski-Nagata) for the smoothness of X_(H,R).

## 5. Precedent and warning (added 21 September after the coordinator's literature check)

The ingredients have substantial precedent and the note must not claim otherwise. Orevkov 1986 (degrees 2 and 3: finite cover of the complement of the branch curve, the subgroup H of pi_1, an Euler-characteristic constraint) is the direct ancestor of the sequence D -> pi_1 -> H -> Euler. Kulikov's generalized Jacobian construction, as described by Nollet-Xavier ("On Kulikov's problem"), is the ancestor of C4: a finite-index subgroup of pi_1(C^n minus D) generated by geometric meridians; Kulikov's example is exactly the control that a simply connected reconstructed source need not be A^2 (its H_2 is nonzero), which is why test 2 is indispensable. Nollet-Taylor-Xavier (arXiv 0705.0524) use the simply connected source plus the discriminant-complement covering. Orevkov 1990 ("An example in connection with the Jacobian conjecture") already invokes Ramanujam's theorem in exactly the present way: a complement homeomorphic to R^4 would be algebraically C^2 and would give a counterexample. So the terminal use of Ramanujam is not new; what may be new is only the assembly (D, H, R) -> X_(H,R) with the explicit retained/missing labels and the simultaneous three tests. Orevkov's 1988 fundamental-group paper carries a 2003 note that its proposed reduction to the Jacobian Conjecture was wrong: this exact region has produced plausible but false topological reductions before. Independent review of this note must therefore check, in order: (1) that X_(H,R) is the actual affine source and not a topological model (section 2(a) uses Zariski's main theorem and the definition of the missing divisors); (2) smoothness and etaleness after retained filling (purity of the branch locus, with the exact hypotheses of Nagata); (3) no omitted codimension-two points (the retained components' intersections with removed ones are removed, and the normalization may be singular only on removed components); (4) that pi_1 = 1 and H_2 = 0 give contractibility for this smooth affine surface (homotopy type of a 2-complex, Hurewicz, Whitehead); (5) the precise meaning of simply connected at infinity for the open surface and its match with Ramanujam's hypothesis; (6) Fujita's affineness theorem hypotheses. PDFs of Orevkov 1986, 1988, 1990 and Nollet-Taylor-Xavier are in literature/.
