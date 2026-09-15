# R8-5 handoff: all-normal rational-triangular contact exclusion

To: H9/contact/binomial workers; endpoint/bridge workers; independent controller referee.
Branch: worker/r8-h9-general-corner-gpt-6-astra-pro-20260916.
Base: main 5d318ba7f4a2e9122596464bc1573449ae78a9a3.
Status: AUTHOR PROOF, unreviewed. Universal H9 and unrestricted JC2 are NOT claimed proved.

## Reusable results

1. `r8-h9-general-corner-gpt-6-astra-pro-20260916.md`: exact descended row dimensions with deck orbits, both full residual windows, and the SHARP universal criterion sigma_inf < 1/rho+h*sum sigma_i. Equality is falsified by an explicit nonconstant descended polynomial residual. H5 source thresholds and the rho=4,h=1,p=2 specialization are literal. This is source constancy, not contact exclusion.

2. `r8-h9-general-corner-contact-cut-gpt-6-astra-pro-20260916.md`: separated rational contact lifts are excluded within their stated a<b scope; an explicit local-contact family works at EVERY p>=1, with gcd(W,E)=1, and admits exact-source constant-polar hostile shears. Neither the local family nor the polar control descends.

3. `r8-h9-general-corner-triangular-gpt-6-astra-pro-20260916.md`: stronger theorem at EVERY positive normal, including b=1 and a>=b. The all-normal R7 contact-index theorem implies Z=(p+1)E-W>E. For any negative Laurent angular shear B, at least one of H(B(T),T),K(B(T),T) has a positive T power. This includes the unit-normal resonance where one component vanishes identically.

Theorem 10 excludes every whole completion of the exact form

    Fbar=H(L(u,v),V(u)*v), Gbar=K(L(u,v),V(u)*v)

with L,V rational, correct top degrees, full polynomial-u/finite-Laurent-v regularity, the SAME nonzero constant-angular source Cbar*v^p, and H6 polynomial descent. Source preservation forces L=U(u)+B(Vv). Positive-row and top-row pole tests force V constant and U affine; original-origin descent then contradicts the evaluation lemma. All finite negative angular shears are included, not silently discarded.

## First gap; do not promote the missing producer

R7 termination does NOT yet show that every actual completion has this rational-triangular form. Mixed radial corrections, algebraic conjugacy, genuinely new lower rows, and changed angular source after a chart transition are not covered. A constant polar endpoint or two-window constancy does not construct that form. This missing global, mark-preserving producer (or an obstruction for its complement) is still required; no universal adapted-collapse claim is made.

Use the singular-name upstream `r7-h9-contact-index-gpt-6-astra-pro-20260915.md` for all normals. The plural-name note alone is not sufficient for b=1. Do not export Z>W from the a<b companion: the all-normal proof uses Z>E, and its a=10,b=1 control has Z=4<W=11.

## Replay

Run from repository root:

    python3 research/general-pq-carry-20260911/check_r8_h9_general_corner_triangular_gpt_6_astra_pro.py

It imports the other two delivered checkers from its directory. Result: 1393 exact audits, 5.047 seconds, no Groebner basis. Both R7 algebraic contact roots and both unit-normal component-zero strata are retained. Legacy completion/finite-row/(32,48)/extreme controls are differentiated from their defining inputs, not replayed as saved residuals; the base checker includes automorphisms, compositions and Abhyankar. This is not an independent referee PASS or a repository-wide integration gate.
