# Independent review: M9 conductor/contact continuation

VERDICT: PASS

REVIEWED SCOPE: Frozen continuation `continuation-20260925.md`, based at `c4ad863afae3fafd483e8d34ec5c6bfae6e714dc`; conductor support, smooth-branch order, normalization/divisor identity, complete divisor and Riemann–Hurwitz accounting, and the two degree-three curve controls. Candidate SHA256 and patch SHA256 match the freeze manifest. All twelve listed input hashes match the files read from the pinned base.

FIRST BAD BRIDGE: none in the stated scope.

EVIDENCE:

- For (Y^2=X(X+1)^2) with normalization ((z^2,z^3+z)), the singular point has preimages (z=\pm i); the conductor pullback is ((z^2+1)). Direct substitution gives φ₀(±i)=49/16 and φ₁(±i)=50/16. The projective point at infinity is smooth. Thus no marked zero, nor infinity, lies in the conductor support.
- On a smooth branch, the nonzero gradient and primitive tangent give ((f_x,f_y)|_\gamma=\lambda(y',-x')) with a unit λ. The bracket is a unit times ((h\circ\gamma)'), so its order is (m-1). In particular, simple selected roots have (k=0). The continuation correctly leaves the general singular-branch formula conditional and unused.
- For finite normalization (R\subset S) and (Q=S/R), multiplication by a nonzerodivisor (h) on the one-dimensional local ring induces an endomorphism of the finite-length (Q). Its kernel and cokernel have equal length. The snake-lemma sequence for reduction modulo (h) then gives \(\ell(R/hR)=\ell(S/hS)\). Hence local Cartier intersection is exactly the sum of orders on all normalized branches; there is no extra conductor summand. Restricting the full resolved zero divisor to the noncontained curve (\widetilde B) gives the stated sum over every retained, missing, and exceptional component.
- Pullback of each finite root has order (e_bm_i(\alpha)); summing all points over all roots gives (\delta_Bd_i=4\delta_B\). The compactified divisor has pole divisor (4q_B^*[\infty]\), also of degree (4\delta_B\). Riemann–Hurwitz counts all source points, including nonroot fibers and infinity. Two distinct index-three marks on one prime use four units and leave (2g_B+2\delta_B-6\ge0\); separate marks each use two units on their respective prime. The continuation does not omit residual ramification or infer an upper bound on degree or \(\mu\).
- For \(q(u)=a+(b-a)u^3/(u^3+1)\), differentiation and local parameters show total ramification precisely at (0,\infty), each index three; the three poles are simple and unramified. For \(q_i(u)=a_i+u^3\), the selected finite mark and infinity each have index three, exhausting RH total four. All other finite roots are unramified. The maps preserve the full weighted fiber totals, including the double root of \(Z_0\). They are equation-compatible rational maps only, as stated.

REPLACEMENT ARGUMENT: none.

CONDITIONAL SUFFIX THAT SURVIVES: The complete local saturation statement (S_{i,B,b}=e_bm_i(\alpha)) and the displayed curve-level compatibility controls survive exactly as scoped. They do not determine actual source incidences.

UNNECESSARY DEPENDENCIES: The conditional general singular-branch formula and its unpinned citation are not used in this continuation. The local smooth-branch calculation suffices for its asserted polar order.

NON-CLAIMS: No actual source realization, identification of whether (B_0=B_1), complete actual incidence/fiber profile, (m=9) exclusion, or JC2 conclusion follows. The boundary-tree no-crossing result remains confined to distinct missing primes; it is not applied to retained primes.

REOPENING CONDITION: Supply actual source-side data identifying the retained primes, their maps and complete fibers, every component and coefficient in the rootwise divisor sums, and all remaining finite and infinity ramification and prime-degree contributions. No other bridge is needed for the claims reviewed here.
