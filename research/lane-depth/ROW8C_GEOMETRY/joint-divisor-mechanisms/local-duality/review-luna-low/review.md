# Independent review: trace-dual extension

**Verdict: PASS, with exact scope as stated.** The candidate's full-module no-go is correct under the frozen finite-projective normalizer assumptions. It does not establish a branch-normalization divisor comparison or a source exclusion. I found no defect in its claimed m=9 marked-point check or equalizer criterion.

## Freeze and scope

The candidate result and candidate patch match their recorded SHA-256 hashes. `HEAD` is the pinned base commit `3b455ae1cb7dda56aad4e6fce8a3cca7a5420094`. All recorded source hashes match, including the two inputs currently modified in the shared tree when read from that pinned base commit (`docs/proof-graph.yaml` and `docs/queue/row8c-geometry.yaml`). The current working copies of those two files differ; this review relies on the frozen base versions. The remaining listed input files match their recorded hashes directly.

The finite-flat review establishes A finite projective over R in the two stated carriers. Here R=C[P,Q] is a polynomial ring and is integrally closed; L/K is finite separable in characteristic zero. These are the exact hypotheses used below. The m=7 and m=9 carriers remain separate; this result does not identify them as one model.

## Trace pairing

For a,b in A, ab is integral over R. Its field trace lies in K and is integral over R (trace of an integral element in a finite field extension), hence lies in R by normality of R. Thus lambda_a(b)=Tr(ab) defines an R-linear map A→R. The A-module action on Hom_R(A,R) is (c·lambda)(b)=lambda(cb), and lambda_{ca}(b)=Tr(cab), so a↦lambda_a is A-linear.

If lambda_a=0, then Tr(ab)=0 for every b in A. Since A spans L over K, K-linearity implies Tr(aℓ)=0 for every ℓ in L. Nondegeneracy of the finite separable field trace pairing gives a=0. This proves injectivity; it does not claim surjectivity or invertibility of the dualizing module. Each g_i(P,Q) belongs to R⊂A, so lambda_gi are sections of the same Hom_R(A,R). Their difference identities follow by additivity and R-linearity of the trace map, including lambda_1 for the m=9 constant difference. On the étale source locus, finite étale trace pairing is perfect, so lambda_1 is a frame there and lambda_g=(g)lambda_1. Finite projectivity supplies the stated arbitrary-base-change Hom identity for the complete marked fiber, including nilpotents and all components.

## Local m=9 and equalizer checks

The retained-classification input places p_i on M_i⊂Y\X, while the unique component B_i of the Gamma_3 fiber through p_i is retained. Thus p_i is outside the original affine source X; applying the proposed étale local test on X at p_i would be invalid. The local chart supplies residue ramification index three (z=t^3 up to a unit), whose curve different exponent is 2 and whose codifferent is t^{-2}O_{\widetilde B_i,p_i}. The outputs have orders 3 and 0, respectively, so both belong to that codifferent. The surface coefficient two and the adjunction correction for the separate Gamma_i fiber cancel as (3−1)+1−3=0, as recorded. These are local curve and marked-chart facts; the candidate correctly disclaims a global componentwise identification.

For an invertible local dualizing module L_p and ideals I_0,I_1, compatible prescribed classes in L_p/I_0L_p and L_p/I_1L_p lift to L_p exactly when their images agree in L_p/(I_0+I_1)L_p. This follows from the standard fiber-product/equalizer sequence; it retains the scheme intersection, including tangency. The criterion is correctly presented only for an actual common point in X and independently specified restrictions. The actual polynomial pair already has the simultaneous trace lifts.

## Boundary / first missing bridge

No branch-level bound follows from the proof. The finite-projective base-change identity is for the whole fiber. The available component adjunction/conductor formula is restricted to its Gorenstein-Cartier good locus; non-Gorenstein or non-Cartier points, full conductor terms, and compactified infinity corrections remain uncontrolled. Accordingly, the candidate makes no unsupported branch comparison, complete-ledger bound, or source-exclusion claim.

**First missing bridge:** for every actual prime over Gamma_3 in each unchanged carrier, compare the restricted surface module with the normalized-prime dualizing module, including all closed-point, conductor, omitted-locus, and infinity corrections, and evaluate both trace sections there. This is exactly the open step stated by the candidate, not a defect in its narrower result.
