# Luna review: RNS repair rigidity

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.** Reviewed against
`origin/main@c4515e65`; no files were changed by the reviewers.

The two independent reviews agree on the following scope:

1. For primitive \(B=x^a y^b\), positive \(a,b\), the kernel
   \(\ker J(B,-)=\mathbf C[B]\) gives \(J(B,P)\ne0\) in the proper-power
   RNS Keller sector. Since \(dB(0)=0\), this Jacobian is a nonunit.
2. The identity
   \[
   J(P,W^\circ)=r+[c\delta B^{\delta-1}P-f'(B)]J(B,P)
   \]
   is correct, including its sign and its dependence on the full Keller
   equation.
3. For \(Z=\lambda W^\circ+\Phi(P,B)\), constancy of \(J(P,Z)\) forces
   \(\Phi=\lambda(cB^\delta P-f(B))+\psi(P)\), so \(Z=\lambda rQ+\psi(P)\).
4. Under the already reviewed positive-weight face relation and literal
   rectangles, the target-legal repair \(Q+\psi(P)\) cannot alter the
   exposed noncentral \(V^\circ\)-face in the proper coprime sector.

The conclusion is not an RNS exclusion. The first missing implication is
that the original residual equation must admit a legal rectangle-preserving
generator change lowering the next residual. Signed/zero/axis weights,
changes of the first generator, nonprimitive or nonmonomial sectors, and
localization are outside the lemma. The controls do not constitute
counterexamples to the scoped identities.
