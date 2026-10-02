Consumer: `W16_SCOPE_ASSEMBLY`; universal target: U2.
Assigned capsule: `W16_GLOBAL/boundary/budget-hostile-test`. Mode: FALSIFY.

# Budget-hostile test: scoped falsifier report

Scope: only the three prescribed controls for `W16_SCOPE_ASSEMBLY / U2`; no degree search. The claim requires a nonautomorphic actual polynomial-plane source with `R=C[P,Q] subset S=C[x,y]`, `J(P,Q)=kappa in C*`, and every actual missing affine prime (`r>=1`). Use the same determinant-one generic source frame for all missing primes and target-infinity places. Keep `A` the normalization of this literal `R` in `L=Frac(S)`, and `M_i` in `Y=Spec(A)`; `f_i` is residue degree (not a quotient stabilizer); normal ramification `e_M`, the chart exponent `s`, their product `e_chart=s*e_M`, and any quotient stabilizer remain distinct. For the target compactification normalized in `L`, include every `W_j` over `Linf`; `E_j` is ramification, `F_j` residue degree, and `m_j=-v_(W_j)(x)`; these are target-infinity places in `L`, separate from affine missing primes and chart or cover fields. The reviewed complete identity has all such `W_j`, not a selected branch:

```text
d = sum_i q_i f_i deg(Gamma_i) + sum_j F_j m_j,
m_j >= E_j+1,   sum_j E_j F_j = mu.
```

The controls do not falsify the quantified claim. `(P,Q)=(X,Y+X^2)` is an automorphism, so its actual missing boundary is empty (`r=0`); this rejects it at the nonempty-boundary premise even though its degree 2 violates the proposed bound with no missing-prime term. `(X^2,Y^2)` has `J=4XY`, not a nonzero constant, so it fails the exact-J premise. The finite singleton model `pi_d(a,t)=(a,t^d+a*t)` is etale on `U=Y_d\M` and tests local singleton counts only; its actual source `U` is not `Spec(C[x,y])`, so it fails the whole-polynomial-plane source hypothesis. These are scoped controls, not Keller counterexamples.

No control exposes an invalid inference in the submitted derivation. The candidate remains unproved: the first required source comparison is a global comparison for the actual whole-plane source that bounds `d` by `mu + sum_i q_i f_i deg(Gamma_i)` while retaining the complete affine and target-infinity divisor data in the same frame. The reviewed identity instead gives the strict reverse inequality by at least one. Supplying that proposed comparison on the stated domain would already exclude every `r>=1` source; it is not furnished by the controls or by the infinity identity. No profile search, proof promotion, or fresh independent theorem review was performed.

Frozen provenance: base `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`; tracked worktree patch digest `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty). Decisive input SHA-256: submitted all-prime candidate `876730cfe8f26878d3f78dde2daddbf3ef0541ba3710ddd0b4a0005b2a36f21a`; independently reviewed all-prime infinity identity packet `2b3bf5cfe768f1ed4e4917266372ceb0b3cbf8f22ebc30190577047520561a89`; assembly controls `9830e9b197dcf5cbac48eb528e576ad84e85ef0c443e53da2156f7658e8a5d10`.
