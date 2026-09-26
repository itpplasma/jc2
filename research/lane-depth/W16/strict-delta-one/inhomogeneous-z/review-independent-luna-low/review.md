# Independent review: W16 delta-one forced ODE

**Verdict: PASS WITH SCOPE.** The forced ODE reduction and its stated polynomial and rational solvability criteria are valid under the frozen selected-chart coefficient hypotheses. The result is an ODE classification only; it neither excludes the delta-one carrier nor constructs a full pair.

## Freeze and scope

The frozen base is `d1e8edd9400b3640abbdb48851e6438710a6f21e`. The candidate patch SHA-256 is `38d3d1219774c0a1267c16f3359bed8cdc49a15155045f5d4592e34f5254e4ca`, and `result.md` SHA-256 is `0a3d5e988a40f5d8eeca7b6f467097855165b7cd6c42a97c37bb7d3fe924a560`; both match the dispatch freeze. Every frozen input hash in `freeze.json` was checked against its stated revision or frozen working-tree copy and matches. The current checkout is at `13e9475e0559624a7f0b8c7684cb8c14caa5e6a9`, so the base revision was used for committed predecessor proofs. The strict-residual result/reviews and terminal/exact-J predecessor material were read at the recorded hashes.

Scope is the conditional carrier `q_chart=1,n=3,beta=s`, `P,Q in I`, exact `J(P,Q)=kappa in C*`, the specified leading forms `A_0=alpha*r^h`, `B_0=beta*r^k`, and strict-residual notation/hypotheses. No actual chart admission, `q_chart>1` transfer, full strict-degree exclusion, or unrestricted JC2 conclusion follows.

## Reconstruction

The predecessor order-zero relation is `w A_0' G_0-p A_0 G_0'=0`, so `G_0^p/A_0^w` is constant. As `p=dh`, `w=dL+2`, and `A_0=alpha*r^h`, at each root of multiplicity `m_i` one gets `ord(G_0)=(w/d)m_i`; integrality implies `d | 2m_i`. Hence `S=prod (s-a_i)^(2m_i/d)` is polynomial, has degree `2 deg(r)/d<=6`, and the divisor and degree comparison gives `G_0=c r^L S`. If `deg(r)=0`, the order-zero relation directly makes `G_0` constant and the stated `S=1` convention works.

Substitution into the predecessor inhomogeneous equation gives `p Z'+h(r'/r)Z=-h*kappa*beta^(h-1)/(alpha*c*S)`. Multiplying by `2S/(dh)` yields `2SZ'+S'Z=eta` with the stated nonzero `eta`. The exponent cancellation uses `k(h-1)-h=L`; the forcing is nonzero because `kappa,alpha,beta,c,d` are nonzero.

For polynomial `Z`, the leading coefficient of the operator is `(2m+n) lc(S)lc(Z)`, so the listed `n=0`, `n=1`, and `n>=2` classification follows. The differential identity `d(YZ)=(eta/2)ds/Y` is correct. An exact primitive can be made anti-invariant by taking its anti-invariant part, which is `Y` times an element of `C(s)`.

At an odd-multiplicity finite root the local parameter `t` makes `ds/Y` contain only even powers, hence no residue. At multiplicity `2k`, the two residues are exactly the signed coefficient `[x^(k-1)]U_i(x)^(-1/2)`. The infinity expansions correctly give a nonzero residue pair only for degree two; for odd degree the exponents remain even. Zero residues are sufficient in genus zero and only necessary at positive genus, as stated.

For a finite pole of `Z` of order `e` at a root of multiplicity `nu`, the leading operator term is proportional to `(nu-2e)x^(nu-e-1)`. If `e>=nu`, it is a noncancellable pole, so the denominator divides `D_S`. For `deg(S)>=2`, any nonzero polynomial part gives an uncancellable positive-degree leading term; thus the proper-fraction representation is valid. Clearing denominators yields (8) exactly, and the normalization `U=eta V` is a finite linear system. This is necessary and sufficient, including positive-genus cases. The squarefree and degree-two corollaries follow.

## First gap and surviving scope

**First invalid implication: none found in the stated ODE result.** The derivations do not promote ODE solutions to coefficient pairs. In particular, the example `S=s^3(s-1)`, `Z=eta/s^2` satisfies the ODE and is properly only an ODE-level control. The actual unresolved bridge remains compatibility of any ODE solution with `B^h-lambda A^k`, all lower Jacobian coefficients, and every exact `I`-membership row for the same `P,Q`. There is no full strict-degree exclusion, source/chart admission, or W16/JC2 closure.
