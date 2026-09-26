# Independent Luna review: source-cone projection

**Verdict: PASS WITH SCOPE.** Frozen base: `8c391c12f9221bfdaf265e1c7f85dc0159f0a2a4`. Result SHA-256: `5df81cd0502d1513185701b26e9bb1b2ff77193035df0bdeec768d2ae0a34ec1`. Verifier SHA-256: `ccf15a85c20091425f663e8537e426340c1e82d384d6b1e3d9f697748b79bf9c`.

With source exponents `(i,j)` and `(i',j')`, the transformed coefficient indices satisfy `I=i+i'=n+3(M+1)` and `J=j+j'=n+2(M+1)`. The transformed Jacobian multiplier is `-(ij'-ji')`. Nonnegative source exponents make every fixed `(I,J)` sum finite. The determinant sum vanishes when either index is zero; among positive indices the only nonzero right-hand-side coefficient is `(I,J)=(1,1)`, which is precisely the origin Jacobian scalar. Thus this projection gives no new factor invariant. The exact-support verifier passed all 561 indices in its stated box; the unbounded finite-support conclusion follows from the cone inequalities, not that bounded replay.

No invalid bridge was found. Scope remains the projection only; it does not establish an admitted m=9 source restriction or a global route conclusion.
