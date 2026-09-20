# Independent Luna Max review: saturation dichotomy

Reviewed against main@9611b950f99d3728d0e0bca5bf9e9c6126aac55f.

Status: INDEPENDENT-PASS-WITH-SCOPE after encoding-only repair.

Pre-repair note SHA256:
42edfd4f7c717bf5cfdf517db9b8473f855de35894583116f932f73290019114

Post-repair note SHA256:
b622b7d2912266f0049d134ed5401e5d12adb5234c791bc19dbe579c8f7340da

The injective restriction-map argument proves
C[H,S][H^{-1}] intersect C[x,y] = C[H,S]. Failure of injectivity gives
H dividing p(S), and nonzero seed weight gives H dividing S^n; the squarefree
specialization and the weight-zero caveat are correctly stated. The repaired
file is free of control bytes.

First unsupported bridge: proving that the divisor-constant H|S^n branch, or
the separate weight-zero branch, eventually contradicts a Keller equation.
