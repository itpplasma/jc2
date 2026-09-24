# Independent Luna Low review — special non-even (4,6) I2 carrier

Date: 2026-09-24.

## Freeze and replay

- Base commit: `0df867a136eb4ff95f2f330bd777eaf9b320e15d`.
- Candidate patch SHA-256: `3e4b33081f1da29b1e9cdba6c039d41462dbc0420196bc42f4f0643d5c623cbb`.
- Proof SHA-256: `1228a530394ecf991c8f1fc9da78ba9271f6da1ce26b83e1fbe77f5322f783d5`.
- All source hashes in `freeze.json` match. The frozen `family.sage` was rerun locally (exit 0; under 120 seconds), reproducing the displayed derivative factors, discriminant factor degrees/multiplicities, leading coefficient, anchor polynomial, squarefreeness, anchor braids and cyclic presentation. The exact generic trace determinant and independent degree-six projection / control runs are also frozen in the packet; I inspected their code and logs.
- Read and checked the cited Q4 marked quotient proof/review and the arbitrary-contact same-normalizer branch-separation source/review for the imported bridges.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE.** The stated two-parameter family members meeting conditions 1–3 are excluded as the complete irreducible nonproper divisor of a noninvertible original plane Keller map, conditional on the cited reviewed actual-source contracts. I found no invalid bridge in the discriminant/local-constancy argument, generic complement computation, smooth-contact quotient, or source consumer.

This is a proper new slice with `h != 0`, and the rational anchor `(1/2,1)` is outside the prior even-projection family. The scope includes every actual missing-prime index and residue degree covered by the imported source consumer. It is not an exclusion of all degree-(4,6) curves or all R6(c).

## Reconstructed argument and checks

The derivatives and their gcd are as stated: common critical parameters are `+/-1`; the cusp determinant factors are `-(32/3) A_-/A_+`, and the remaining critical parameter `h` is a smooth fold when `(h^2-1)B != 0`. The three listed critical values are distinct exactly away from `h in {0,+/-1,+/-3}`. The coefficient of `t^9` in `q^2-p^3` is `2K/27`, so `K != 0` gives the claimed degree-nine residual. The divisibility and coefficient normalization in the displayed family are consistent with the described special cancellation slice.

The exact resultant is monic of y-degree four. Its discriminant has the factors of degrees `(1,3),(1,3),(1,1),(4,2)` in the packet; the two cubic factors are the ordinary cusp fibres, the simple factor is the fold, and the degree-four square factor is the node locus. The trace-pairing determinant in the packet is structurally independent of the resultant discriminant calculation and confirms its generic identity; the mutation check is useful. At the anchor the reduced discriminant is squarefree. Thus the four remaining points are ordinary nodes on unramified p-sheets, and the parametrization is birational (the generic four y-values are distinct). The fixed degree and squarefree-root conditions define the stated open U. The cited monic discriminant local-constancy lemma then transports the full affine presentation on connected U, not just its abelianization.

At the anchor the saved braid word list simplifies to one generator with no relators. The independent Artin/GAP reconstruction also returns this presentation. The second projection computation's log contains several expected Sirocco abort messages before the successful cyclic result; it is corroborative rather than needed for the first projection proof. The listed smooth-parabola, cusp and node controls distinguish `Z`, the trefoil group, and `Z^2` in this implementation.

For a parameter outside U but satisfying 1–3, the four node-factor degree remains nonzero and the total discriminant degree is fixed. Thus no finite discriminant point escapes to infinity in a sufficiently small deformation. At each allowed multibranch point the two branches are smooth and p-unramified. Vertical disks isolate each contacting pair and its spectator sheets; with four sheets there are at most two disjoint pairs over one x-abscissa. Pair-pair and pair-spectator winding is excluded by this local product configuration, while a shared abscissa is retained as separate y-disks. An order-k contact splits into k simple nodes in the same pair disk. In a common connector, the node relations impose `[r,s]=1`, and this relation implies the fixed relations of `sigma^(2k)`. The external lassos and their based braids are held fixed throughout the deformation. Hence the nearby group is the original full presentation modulo the commutators for the original contacts, in the quotient direction claimed; it follows that the actual contact-specialized group need not itself be cyclic.

The cited same-normalizer branch-separation theorem applies to the two smooth branches at actual contacts and forces the corresponding actual source meridians to commute. The original source representation therefore factors through the marked cyclic quotient with its transitive image unchanged. The cited transfer consumer supplies a fixed sheet for a positive target meridian; in a transitive abelian image that forces the meridian to act trivially, and normal generation plus transitivity gives degree one. The argument keeps the actual Keller source and does not ascribe a Keller cover to a nearby curve.

## Scope caveat

The phrase “normal form” can be read too broadly. The derivation given here establishes this four-parameter-coefficient display as a normal form **within the special cancellation slice** where the `t^11` term of `q^2-p^3` is canceled. The hypotheses listed immediately before that derivation say “cancellation of the t^11 term,” so the proof itself makes that restriction. General monic degree-(4,6) parametrizations with two common critical parameters need not satisfy that cancellation. The theorem about the explicitly defined `C_hv` family remains valid; avoid implying that this family classifies every degree-(4,6), I=2 source. No repair is needed if “normal form” is consistently read with its stated special-cancellation hypothesis.

No first defect found in the stated theorem. Remaining boundaries include the explicitly listed critical coincidences, critical-fibre multibranch points, higher cusp types, `K=0`, and curves outside this special cancellation slice. No class-wide R6(c) or unrestricted JC2 conclusion follows.
