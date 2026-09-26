# Independent audit: resonant constants for a pth-power leading term

**VERDICT: PASS, with scoped normalization clarification.** The formal homogeneous classification, exact zero-J control, power identity, and all literal membership rows check out. The packet correctly stops short of any nonzero-Jacobian conclusion. I found no load-bearing false implication within its stated scope.

## Freeze and provenance

The reviewed result SHA-256 is `6a8d7df0b395e4d349c4ddaad5c1b42148ee6c59561d7f6421c54a58ca8411b1`; the patch SHA-256 is `b8aaae391688a34fd9c1297464913f8b9fdc1c63f28d6f2005a5e355eba844d8`. Both match `freeze.json`. Its freeze-file SHA-256 is `c92eec2a51acca1a4111e3e1b524fe485472ef3a1fe8f62b98638e4038a76fe8`.

The stated base commit `7c5a216578e7f41fe57226079e6d3c55d95c809a` exists and is an ancestor of checkout `638e6689db33b17fec5a14e9947e5e32feec6b5d`. All four inherited mathematical source inputs in the freeze match their listed SHA-256 values. The task-definition input `docs/queue/w16.yaml` does not match: freeze records `a17fdd6e0831925a218f25a974edc7506577a2c26c514f32b9fe33ccf728b63d`, while the current working file hashes to `ba40b37d548dd0210046d90ffc98b3b2da43de24a6491f201cae0ee9d78d094f`. This is a provenance mismatch only; the reviewed result and patch are exactly frozen, and I did not use the mutable task file to establish the mathematics. The checkout has unrelated pre-existing changes; none were modified.

## Reconstruction

From the strict-residual source, the exact coefficient identity is

`A_s(wG-zG_z) - (pA-zA_z)G_s = h*kappa*z^delta*B^(h-1)`.

Set `ell=log(G)-(w/p)log(A)` and `xi=z*A^(-1/p)`. Dividing by `AG` gives the stated vector field relation `V(ell)=-h*kappa*z^delta*B^(h-1)/(AG)`. Direct differentiation gives `V(xi)=0` and `V=(p-zA_z/A) partial_s|xi`; its coefficient is a unit with constant term `p`. Thus below order `delta`, coefficient comparison inductively gives `d c_r/ds=0`: lower coefficients have already become constants, so their derivatives contribute nothing. In characteristic zero each `c_r` is in `C`. This is exactly the homogeneous recurrence conclusion and makes no assertion about the forced coefficient at order `delta`.

When `A_0=U^p` with nonzero `U`, the formal root `A^{-1/p}` exists over `C(s)[[z]]` with leading term `U^{-1}` (up to root choice). Hence `xi` and its formal inverse have coefficients in `C(s)`, and every constant tuple gives a rational-in-`s` z-prefix. Conversely the moving-coordinate coefficients uniquely recover the tuple from a homogeneous prefix. This classification presumes the usual normalization removing the s-independent constant term of `ell` (or regards that term as an additional free constant); the displayed positive-order prefix is correct under that normalization.

For the control, direct expansion gives

`Q^2-P^3 = t^6 -(3/4)eta^2*t^4 +(3/2)eta*t^2 +(1/4-eta^3)`,

which is the claimed full identity with the stated `G`. Here `A=1+eta*z^4`, so `xi=z+O(z^5)`; `log(G)-(3/2)log(A)` starts at `-(3/4)eta^2 z^2`, giving `c_1=0`, `c_2=-(3/4)eta^2`. Since every complex number is a square times `-3/4`, the second resonant constant is arbitrary. All coefficients are s-independent and `kappa=0`, so the complete coefficient identity (2) holds, not merely a finite truncation.

The membership expressions follow by substituting each term of `P,Q` into the literal `H_j` formula from the source. For P, the leading `t^4` term yields `(-1)^(4-j) binom(4,j)u^(8+j)` and the constant contributes only at `j=0`. For Q, the `t^6`, `t^2`, and constant terms give exactly the three displayed pieces; their exponents are `12+j`, `4+j`, and zero, respectively. Thus every row `0<=j<=deg_t(F)` lies in `C[u]` for the same pair. Finally P and Q have no s-dependence, so `J_(s,t)(P,Q)=0` identically.

## Scope and first remaining gap

The exact theorem is a classification of the positive-order formal homogeneous prefix for the selected strict coefficient system when `delta>=2` and `A_0` is a pth power. It establishes no finite polynomial extension for arbitrary tuples. Separately, one explicit zero-J pair satisfies the complete power identity and every literal source-membership row while realizing arbitrary `c_2`; this proves those constraints alone do not kill resonance.

The first remaining gap is same-pair compatibility at the forced order `delta` when `kappa!=0`, together with finite supports for `A,B,G`, the full power identity, and all membership rows (and ultimately the full Jacobian). The displayed control sets `kappa=0`, so it supplies no evidence either way for that compatibility. Passing a finite truncation or finding a surviving array would still not be a source pair without the full identities and Jacobian.
