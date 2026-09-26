# Independent Luna Low review: square resonance full-array handoff

**Disposition: PASS.** Reviewed against base `833717f0135066a6b0e11a473b77b2f3be62327a` and the frozen candidate digest. No bad bridge found in the scoped claims. No candidate correction is recommended.

## Freeze and execution

The candidate result hash is `a89a27918ef6b9e576b020a7e1eba6ab4353903bb1853aadde8a426132b3e2cd`; the scoped worktree patch digest is `b6bee5acab732d6695c3e65ef2c85aea5aea3c29d75030e13bc7246a1c7e053c`. Both match `freeze.json`. The base commit resolves exactly. The reproduction script hash also matches, and `python3 reproduce.py` returned its recorded PASS/LIMIT lines.

All frozen source and child hashes match their content at the frozen base or the frozen candidate workspace. `docs/proof-graph.yaml` has changed on current main, but the recorded source digest matches its content at the frozen base. This is post-freeze state drift, not a candidate mismatch. The literature PDF is not tracked at the base; its digest is the one recorded by the reviewed source-filter packet.

## Mathematical audit

- The three ODE solutions are exact for `2S Z' + S' Z = nu`: for `e=0`, `S=c` gives `Z=nu*s/(2c)+C`; for `e=2,3`, the displayed particular terms give `nu` and the homogeneous terms are `C/s^e`. Nonzero forcing excludes `nu=0`.
- With `A0=alpha*x^(e*p)`, `G0=gamma*x^(e*w)`, the first Jacobian row reduces to `-p*A0*G0*(Z' + e*Z/x)`. The ODE makes this `-p*alpha*gamma*nu/(2*c_ode)` times `x^(e*(p+w-2))`. Since `p+w-2=q*(h-1)`, the exponent matches the right side; `p=dh` gives exactly the stated `nu=-2*c_ode*kappa*beta^(h-1)/(d*alpha*gamma)`. The first power row gives `B1=(k/h)B0*H`; the definition of `Z` gives the stated `A1,G1` formulas.
- Substitution gives (M1) identically. For `e=0`, `H=0` makes `U_P,U_Q` constant and `U_W=gamma*(s^2*Z-w)` of degree at most three. The bounds hold since `p,q>=6`, `w>=5`. For `e=2,3`, only the explicitly aligned root `a=0` is used: `H=p/s^2` gives `U_P=U_Q=0`; the powers of `s` in `U_W=G0*s^2*Z` are respectively `2w-1,2w` and `3w-3,3w-1`. These are polynomials with the claimed degree bounds. This is correctly described as a first-layer assignment, not a complete array. No assertion extends it to arbitrary `a`.
- The stated `R2,J2` equations have the correct `z^2` coefficients and share the same second coefficients. The full literal membership rows remain necessary and sufficient for membership in the selected carrier. The high endpoint support at `N=p+w-1=q(h-1)+1` is exactly `(p-1,w),(p,w-1)` in the Jacobian row, and the top common-power coefficient is `B_q^h-lambda*A_p^k=G_w`. The low ordinary-`t` Jacobian endpoint is `kappa=a_0'b_1-a_1b_0'`. These equations do not follow from the first-layer assignments.
- The terminal handoff is correctly conditional on a same-pair, all-row, nonzero-`kappa` solution or exclusion in the selected carrier and profiles. Since `I` is proper and `P,Q in I`, a Keller pair there cannot generate `C[s,t]`; thus such a pair is non-automorphic. This does not claim existence, a surviving `C`, source admission, another chart, or JC2.

## First bad bridge, conditional suffix, and nonclaims

First bad bridge: none found in scope. The suffix remains conditional on solving or excluding `R2`, `J2`, all later common-power and Jacobian rows, every literal membership row, and both endpoints on the same finite arrays. A finite prefix, including the aligned examples, is not a full-array witness. The zero-J family supplies no nonzero-J evidence.

Nonclaims are stated accurately: no all-row survivor/exclusion, no `kappa != 0` full array, no chart admission or `q_chart>1` transfer, no literal `C[P,Q]` integrality, no W16 closure, and no JC2 conclusion.

Reopen this review if the frozen candidate/source content changes, or if a same-pair all-row solution/exclusion or a specific counterexample to one of the audited formulas is produced.
