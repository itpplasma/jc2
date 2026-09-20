# Luna review: D0 terminal pseudo-plane handoff

2026-09-20. **INDEPENDENT-PASS-WITH-SCOPE.** This reviews the exact decoder
and terminal equivalence in D0/21; it does not construct a bracket-one pair.

## Passed scope

For
\[
R_n=\mathbf C[u,q,r]/(q^n-u-u^2r),\qquad
\{u,q\}=u^2,\ \{u,r\}=nq^{n-1},\ \{q,r\}=1+2ur,
\]
the decoder \(u=x^n,\ q=x(1+x^ny),\ r=\sum_{j=1}^n
\binom njx^{n(j-1)}y^j\) satisfies
\[
J_{x,y}(F(\phi_n)/n,G(\phi_n))=\{F,G\}(\phi_n).
\]
The two explicit source points have the same \((u,q,r)=(1,1,0)\), so a
nonzero constant bracket would yield a characteristic-zero polynomial Keller
map with a collision.

The surface is smooth and is the pseudo-plane \(S(n,n,1)\). The Poisson
bivector is nowhere zero, so a bracket-one pair gives an étale dominant map
\(X_n\to\mathbf A^2\). The unit calculation \(R_n^\times=\mathbf C^\times\),
the pseudo-covering implication, nonproperness of any such map, and the
cyclic degree-\(n\) decoder field extension all pass at the stated scope.
If \(m=[\operatorname{Frac}(R_n):\mathbf C(F,G)]=1\), the Galois-function-field
case of the Jacobian conjecture forces the decoded plane map to be an
automorphism, contradicting the displayed collision; hence \(m\ge2\).

## Correction and first open task

The author wording that \(1+ur\) is a global unit is false. It is a unit only
in the local ring at the generic point of \(L=\{u=q=0\}\), which suffices for
the valuation computation. The author packet has been corrected accordingly.

After this correction the first remaining task is exactly:
\[
\boxed{\text{construct or exclude every nonproper étale }
X_n=S(n,n,1)\to\mathbf A^2
\text{ with both coordinates in }R_n.}
\]
The cited self-maps \(X_n\to X_n\) do not solve this target-map problem.
The result is not a JC2 proof or counterexample and does not justify family
exhaustion.
