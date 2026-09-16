# R9-04 H5 repair — frozen source manifest and pre-computation predictions

Status: OPEN at this checkpoint. No H5 closure is promoted here.

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-04-h5-repair-20260915`.

## Frozen exact sources

The following files were fetched through the GitHub connector and are the exact evidence versions used by this lane.

- `research/general-pq-carry-20260911/r9-h5-mobius-cubic-audit-gpt-6-astra-pro-20260915.md` on `worker/r9-adversarial-prompts-gpt-6-astra-pro-20260915`, blob `386cc2013b630a03148d2c7c67211707d0214095`.
- `research/general-pq-carry-20260911/check_r9_h5_mobius_audit.py` on that branch, blob `586a00ae9f0cd2dd16afc973c1d71a9cbe775ffb`.
- `r8-h10-six-overlap-transfer-gpt-6-astra-pro-20260916.md`, blob `670c28a3915522060612b028594e0206c988afa5`.
- `r8-h10-two-endpoint-source-primitives-gpt-6-astra-pro-20260916.md`, blob `4ec080891dea2ac5247b7eef033c66b2d8af6f06`.
- `r7-h10-critical-six-overlap-resonance-gpt-5-6-sol-20260915.md`, blob `2e94175bd51820ce5206a16665e45246f33f974c`.
- `r8-terminal-first-source-mismatch-gpt-5-6-sol-20260915.md`, blob `a8a6515cab8d581e5ffe1e9969a66e29a7be2ea9`.
- `r8-terminal-ellminus3-source-cokernel-gpt-5-6-sol-20260915.md`, blob `96afb36babbedc81eb0b7900654e0acdeef5ab64` (known disputed normalization; not accepted as proof).
- `r8-terminal-first-inhomogeneous-coefficient-lemma-gpt-5-6-sol-20260915.md`, blob `c34a1be2fd225eb0ab4f63b71cdb6fa6fb2439d8`.
- `r8-terminal-one-order-lag-criterion-gpt-5-6-sol-20260915.md`, blob `e51b15a6c41c336e5ff0bfe04af6006a75ef831b`.
- `r6-h10-two-endpoints-gpt-5-6-sol-20260915.md`, blob `3d7f8bae8d1317777310d71ddcc629321d15f0ef`.
- independent R6 review `controller-uniform/reviews/r6-h10-two-endpoints-astra-opus.md`, blob `4c9348fc2ccd316dd9b8894b1162309f76dde999`.
- original H5 reduction `h5-laurent-d6-gpt-6-astra-pro-20260914.md`, blob `944802838d762696f68003f09496a84f21e23b6f`.
- `r7-h10-formal-source-termination-gpt-6-astra-pro-20260915.md`, blob `08081dc1e1000ad82aee196c37f364d8b6bbe253` (hostile control: local fractional normal forms need not terminate globally).
- `r7-h10-full-marked-contact-lifts-gpt-6-astra-pro-20260915.md`, blob `75062b1a9ca665f012bc319231f65b7d5f7e8517` (hostile control: full marked contacts alone do not imply Keller compatibility).
- reviewed family-C exclusion `controller-uniform/reviews/r7-h10-family-c-three-notes-opus.md`, blob `1e71bb516b58eb7aa5f8c0694073349dcbfc36f0`, verdict CONDITIONAL-PASS at its stated H5 hypotheses.

## Inputs reconstructed rather than accepted

This worker will independently rederive:

1. the finite/polar row transfer directly from original plane monomials `x^i y^j`, not from either disputed coefficient rule;
2. the fixed-total-order collapse of every nonlinear product of earlier polar homogeneous modes;
3. the parity obstruction excluding odd polar homogeneous orders;
4. the critical-row equality fixing the aggregate primary scalar to the SAME finite `r4` from the global pair;
5. the full deficit-three primary reversal, including the `f1^3` term;
6. the strict one-degree bound on the next even resonance and the later direct polar source;
7. the first finite inhomogeneous coefficient `-kappa/9` directly from the source ODE.

No formal fractional power will be called a global polynomial. It will be used only in the completed local coefficient field; its effect on the selected global row coefficient will be tracked explicitly.

## Predictions recorded before computation

P1. Expanding the row basis into original plane monomials and substituting the two charts will reproduce

`F(delta)=(1+delta)^q A(delta)` and
`B(eps)=(1-eps)^v sum_r a_r eps^(D-r)(1-eps)^r`,

and the exact reversal
`(1+x)^(v+D) B(x/(1+x))=sum_r a_r x^(D-r)`.

P2. At `ell3=6K+1`, after removing `x^(2E)`, the three primary deficit-three summands will have residual degrees 4,4,4, the third because the raw degree-three `P1^3` gains one outer factor `(1+x)`. Hence

`a_E(primary)=r4*(varrho*A3+varrho*(varrho-1)*A2*A1+binom(varrho,3)*A1^3)
             =r4*[z^ell3]H^(K+2/3)`.

P3. The next even aggregate source-free forcing occurs at total polar order `2E+2`; in row `ell3` it has spectral deficit one and transformed degree at most `2E+3=I-2`, so it contributes zero to `a_E`, which is the `x^(2E+4)=x^(I-1)` coefficient.

P4. Every nonlinear product of arbitrarily early homogeneous modes contributing at a fixed total polar order `r` is a scalar multiple of the single complete power `Fbar^(n-r/(6m))`; thus early modes cannot create an additional independent direction at orders `2E` or `2E+2`.

P5. The critical row `ell0=6K+4` fixes the aggregate order-`2E` scalar to the SAME `r4` appearing in the finite source primitive. This is the global-parameter link; no endpoint scalar is chosen independently.

P6. The finite source ODE gives

`[z^ell3]H^K R = r4*[z^ell3]H^(K+2/3)-kappa/9`.

With P2-P5 and the direct polar source starting at `I=2E+5`, exact same-row compatibility will force `-kappa/9=0`. Since H5 saturates `kappa!=0`, this should exclude both family A and family B without using the disputed `Omega_A/Omega_B` formulas and without dividing by `r4`, `A1`, beta, or either A-root expression.

P7. If P1-P6 survive the independent original-monomial checker and the all-mode audit, the A/B proof will be family-independent inside the exact H5 A/B hypotheses. The result will be stated only for the permitted A/B families in this lane; any broader H10 generalization will be extracted separately as a scoped positive-lag theorem with explicit hypotheses.

## Falsifiers

- any original-plane replay changing the row normalization or eliminating the cubic `x^(2E+4)` coefficient;
- an odd rational polar mode;
- a second independent direction at fixed total order `2E` or `2E+2`;
- any legitimate secondary or direct-source term reaching `x^(I-1)`;
- failure of the critical row to identify the primary aggregate scalar with the finite `r4`;
- an additional source-free term in the finite ODE whose contribution is not homogeneous and survives the selected functional.

## Persistence decision

FOLLOW THROUGH. The previous Omega formula is rejected, but the corrected one-order-lag route has a sharper predicted discrepancy `-kappa/9` and a concrete falsification test.
