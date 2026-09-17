# R16-X3 minimal exact Poisson producer

Date: 16 September 2026. Branch: worker/r16-x3-minimal-poisson-counterexample-20260916.

Terminal verdict: **OPEN**. No actual bracket-one pair, no polynomial-plane counterexample, and no universal positive-coprime-weight obstruction was produced.

## Mathematical output

- Note 01 proves that the two negative extremal depths of any actual B2 pair cannot be coprime. Its first source coefficient also forces the polynomial Kummer equation d*h*v'-h'*v=d*h at every gcd. All intervening rows and angular degrees are unrestricted.
- Note 02 uses actual escaping points of the native decoder and Chau's affine-line-component theorem to force degree at least two for both coordinates on both q=0 lines. It excludes all negative depths below four, then determines h=T(2w-1)^4 as the first possible degree-six common root at minima (-4,-6), and forces an additional middle-coefficient divisibility.
- Note 03 and first-root-system.json contain the complete eight remaining equations for this first root with arbitrary polynomial coefficient functions. They have NOT been solved. The positive (2,3) maxima were never confused with negative (-2,-3) minima.

Evidence labels: AUTHOR-PROOF, independent review pending, for notes 01/02; EXACT-SYSTEM-UNSOLVED for note 03. Local symbolic replay is not a repository gate, Lean proof, or independent mathematical review.

## Replay

    python verify_x3.py --output-dir results

Tested with Python and SymPy 1.14.0. The committed summary records 201 passing exact assertions and the SHA256 of the generated, fully expanded eight-row system. The compact JSON commits the same system by explicit coefficient arrays, all index pairs, and derivative operations. No floating-point or modular evidence is used.

The replay compares native plane Jacobians, the quotient Poisson bracket, and the faithful Laurent chart; verifies actual-pair Pluecker identities; checks the symbolic first source row at (-2,-3); verifies the Kummer/minimal-root identities; checks every built-in top/bottom row and every regularity divisor; and exports ALL unsolved intervening equations.

## Construction attempts and limits

The initial minimum-angular-degree Kummer data h=w^3(w-1) satisfied the first source obstruction. An exploratory restricted all-row system had a unit Groebner basis, but the later endpoint-image theorem excludes that h for minima (-4,-6) without any coefficient-degree cap. The finite result is therefore not used as the proof.

The next restricted trial fixed R=1,A=0,C=2w-1 and h=T(2w-1)^4, with small polynomial degrees for the remaining coefficients. It generated 103 exact equations in 17 variables. The Groebner computation did not finish in its run limit; no conclusion is drawn from it. The committed unbounded-function system does not inherit those exploratory restrictions. Neither failure has been promoted to an exclusion of the full producer.

## Provenance / concurrent update

Startup refs: main 9da00616268507be84b6c548bdf1ef222c43dde5, X1 777467962092a1060b9a8e94de28f9f89c12368c, HC2 5f3e63293b7c8fababd4f3609978ca9780dfba6b, U1 522ed2acfebb32e5758d2e306d1b3defc82b6b78, one-shot 7574fda5ad0636b89e988bd2ee53bc2959aa42d2. R14-X2 was read from its worker branch because its native-producer file was missing from the integrated main directory.

The branch advanced concurrently to e33a98e911388201b06b9063654925d5f96c85c7, which supplied an independent elementary bottom-(-2,-3) proof under research/general-pq-carry-20260911/r16/x3-minimal-poisson-counterexample/independent-bottom23/. That commit was preserved in the merge 25d2004943666a0119e1b07016f20d12f9845b46; no force-push was used. Its result overlaps a special case of note 01 but is not a review of the general coprime or endpoint-image arguments.

No changes to the global terminal dashboard or proof graph promote these results to JC2.
