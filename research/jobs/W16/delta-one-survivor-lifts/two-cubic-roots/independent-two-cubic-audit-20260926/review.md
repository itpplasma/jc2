# Independent review: two-cubic full-array exclusion

**Disposition: PASS WITH SCOPE.** Reviewer model: `gpt-6-luna`. This is a
fresh independent audit of the author-level full-array candidate, not a parent
promotion. I find no invalid bridge in the stated conditional exclusion for
`h=2,k=5`, `d=2n>=4`, `a!=b`, over `C`.

The claim assumes one unchanged polynomial pair `P,Q in I`, with exact
`J_(s,t)(P,Q)=kappa!=0`, the complete finite arrays and endpoints
`p=4n,q=10n,w=6n+2,D=14n-2`, and the displayed two-cubic leading terms. The
full power identity is used as a polynomial identity. Literal membership in
`I=C[s,t] intersect C[u,c]`, `u=1/s,c=s^3*t+s`, is used for this same pair.
No chart admission, source transfer, or global profile claim follows.

The decisive chain is valid. Exact division in
`Q(2P Q_t-5Q P_t)=P W_t-5P_t W` bounds the Euler coefficient by degree one
in `t`; comparison of its top coefficients with `R1,J1` forces
`R^(2n-1)|A1`, and the top P-membership cap then gives the quartic `T` and
its leading coefficient. The exact Euler divergence and eigenfunction
identities leave only the actual bottom endpoint polynomial `C(s)`.
Pullback through the unchanged chart, with denominator the exact chart
Jacobian `-kappa*u`, gives an `u^(-1)` pole bound. Its `s^4,s^3` coefficients
force precisely `C=-u_6*s+u_5/2-v_3`; this uses full membership and the
actual endpoint rather than an independently chosen integration constant.

If `V` vanished at a marked root, then `U` also vanishes there. Restricting
the same pair to that original source line, the Wronskian relation and exact
nonzero Jacobian force one output to vanish identically and the other to be
affine with nonzero slope. The cited injective-line theorem therefore applies
to the actual source map and contradicts `s in C[P,Q] subset C[u,c]`. Thus
both endpoint values are nonzero. The affine conjugacy is used only for the
polynomial derivation/eigenfunctions, after the chart argument. At every
finite equilibrium, the exact source Jacobian conjugates the linearization to
`diag(2,5)`, while direct differentiation gives determinant `-f'/v`.
Therefore `f | f'+10v`. Degree comparison removes degrees at least four;
the four remaining coefficient cases are excluded by the displayed exact
unit-ideal certificates. These arguments preserve the same pair, complete
arrays, nonzero Jacobian, and literal membership throughout.

## Frozen inputs and checks

The candidate freeze identifies base commit
`8d79d4c75b1371c08145689836c485408e20c8ab`. Frozen SHA-256 values:

| Input | SHA-256 |
|---|---|
| `freeze.json` | `ac92a071c04bc23adb241a8dd98a361b46460046dbacab13928d7a4857d7918f` |
| `result.md` | `901f4e0ac981eb10915c1a5b56ba741f82939ddd83089ce43afd4aa2461a7119` |
| `verify.py` | `40590260ff3af09ba6de9ccc51f6ae8689ee98136ce5b68cbaf736ba1e321e5c` |
| `equilibrium-certificate.sing` | `7ac437a3a920faa2ca7e9f2983528353af488d3c6ca46c05215599ba01046c9f` |

From the repository root, `timeout 120 python3 research/jobs/W16/delta-one-survivor-lifts/two-cubic-roots/astra-xhigh-20260926T013522Z/verify.py` passed all symbolic identity, chart-pole, conjugacy, determinant, coefficient-adapter, and certificate checks. `timeout 120 Singular -q research/jobs/W16/delta-one-survivor-lifts/two-cubic-roots/astra-xhigh-20260926T013522Z/equilibrium-certificate.sing` passed all four exact original-generator multiplier identities. Running `timeout 120 python3 verify.py` with the candidate directory as the working directory failed because that shell's Python lacked SymPy; the root invocation above passed with the repository's configured Python.

The proof is conditional on this precise profile and actual chart membership.
It does not establish that a source map enters the profile, cover other roots
or profiles, transfer to `q>1`, prove global literal integrality, settle W16,
or imply JC2. I found no failed identity or missing hypothesis within the
claim's stated scope.
