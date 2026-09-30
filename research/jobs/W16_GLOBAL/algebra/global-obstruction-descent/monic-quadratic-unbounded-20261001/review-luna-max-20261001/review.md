# Independent proof audit: monic-quadratic unbounded sector

**Verdict: PASS WITH SCOPE.** I found no unsupported bridge in the stated theorem. The proof supports finiteness of the whole polynomial ring \(T=\mathbb C[u,c]\) over the literal \(R=\mathbb C[A,B]\) when
\[
 A=u^2+a(c)u+b(c),\qquad J_{u,c}(A,B)=k u^m,\quad k\ne0,\ m\ge1,
\]
and \(c\mapsto(b(c),B(0,c))\) is nonconstant. There is no bound on the \(u\)-degree of \(B\) or on coefficient degrees. This is a sector theorem only: it gives no selector showing every admissible source chart enters this monic-quadratic class, and no JC2 conclusion.

The review reconstructs the proof rather than treating the finite verifier examples as proof. The invocation requested for this independent review was **gpt-6-luna, reasoning max**; I did not independently query serving identity.

## Proof reconstruction

For bounded \(A=t\), the monic equation \(u^2+a(c)u+b(c)=t\) prevents escape with bounded \(c\). On either root branch at infinity, differentiating \(A=t\) gives
\[
 \left.\frac{dB}{dc}\right|_{A=t}=\frac{k u^m}{2u+a}.
\]
The constant-\(b\) split is sound: if \(a\ne0\), evaluation of \(J\) at \(u=0\) forces \(B(0,c)\) constant, violating the hypothesis. If \(a=0\), integration gives \(B=(k/2)u^{m-1}c+f(u)\); noncollapse forces \(m=1\), and \(u^2=A-b\), \(c=(2/k)(B-f(u))\) make \(T/R\) finite.

For nonconstant \(b\), write \(h=\deg a\) (with \(h=-\infty\) for \(a=0\)), \(l=\deg b\ge1\), and \(D=a^2-4b\). If \(D\) is constant and \(a\) nonconstant, both partial derivatives of \(A=(u+a/2)^2-D/4\) have factor \(u+a/2\). This would make that factor divide \(ku^m\), impossible unless \(a=0\); so the excluded coalescent case is correctly removed.

The remaining root regimes exhaust all bounded-target escapes. If \(l\ge2h\), both roots grow, with leading coefficients independent of bounded \(t\); the denominator \(2u+a\) has order at most the root order, so \(ku^m/(2u+a)\) has nonnegative order and a nonzero leading coefficient. This includes cancellation of the top terms of \(a^2\) and \(4b\): then the square-root denominator has lower order, not a \(t\)-dependent leading term. The only possible constant-discriminant exception has already been excluded (and with constant \(a\), nonconstant \(b\) makes \(D\) nonconstant). Integrating the Puiseux expansion gives a pole uniformly for bounded \(t\).

If \(l<2h\), the large root has order \(h\), and its derivative has order \((m-1)h\ge0\) with nonzero leading coefficient, again forcing a pole. The small root has
\[
 u_s=-b_l/a_h\,c^{l-h}+\text{lower terms},
\]
and its convergent expansion has coefficients polynomial in \(t\), uniformly for \(t\) in compact sets. The derivative’s leading order is \(d=m(l-h)-h\), with nonzero constant coefficient. For \(d\ge0\), integration gives a pole. For \(d=-1\), a nonzero \(c^{-1}\) term cannot be a derivative of a Laurent series with integral exponents. For \(d\le-2\), \(B(u_s(t,c),c)\) has no positive powers and tends to a polynomial \(f(t)\). Thus the nonproper-value set is exactly \(B=f(A)\): the small root realizes every point of this graph, and all other escaping branches were excluded. The target shear \(C=B-f(A)\) preserves the literal target ring and Jacobian, and \(C\) has strictly negative order on the small branch uniformly on compact target sets. These arguments include special bounded \(t\); \(t\) enters only lower terms once \(D\) is nonconstant.

The horizontal-precursor step is valid as written. Fix \(t_0\), set \(v=u_s(t_0,c)\), and expand \(C(v+z,c)=\sum d_i(c)z^i\). For \(z=\xi c^{-h}\), the new \(A\)-value remains bounded and tends to \(t_0+a_h\xi\); hence the small-branch estimate implies negative \(c\)-order coefficientwise in \(\xi\), so \(\operatorname{ord}d_i-ih<0\). Some \(d_i\) with \(i\ge1\) is nonzero, since otherwise \(C\) is independent of \(u\), incompatible with \(J(A,C)=ku^m\). With
\[
 \rho=\min_{i\ge1}(-\operatorname{ord}d_i/i)>-h,
\]
the finite truncation \(\psi(c,\xi)\) above order \(\rho\), completed by \(\xi c^\rho\), has expansions \(A(\psi,c)=p(\xi)c^\alpha+\cdots\), \(C(\psi,c)=q(\xi)+\cdots\), with \(\alpha>0\), nonconstant \(q\), and \(p(\xi_0)=q(\xi_0)=0\) at the coefficient \(\xi_0\) matching \(v\). Differentiating in \(c,\xi\) gives
\[
 J_{u,c}(A,C)(\psi,c)
 =c^{-\rho}(A_\xi C_c-A_c C_\xi)
 =-\alpha p q'\,c^{\alpha-1-\rho}+\text{lower order}.
\]
Here $C_c$ is the total $c$-derivative after substitution. The expansion of $C(\psi,c)$ is $q$ plus terms of strictly negative Puiseux order, so its total $c$-derivative has order strictly less than $-1$ and the displayed term is leading. The identity with $k\psi^m$ makes its leading coefficient vanish at $\xi_0$. Any fixed nonzero term above order $\rho$ would make the leading coefficient of $\psi^m$ a nonzero constant in $\xi$, a contradiction. Thus $\psi=\xi c^\rho$, the leading coefficient is $k\xi^m$, and $\xi_0=0$. Substitution $\xi=0$ yields $C(0,c)$ polynomial with only negative-order terms, hence $C(0,c)=0$.

## Cyclic-cover contradiction

For \(G=(A,C)\), a contracted curve must lie in the critical line \(u=0\), where \(G=(b(c),0)\) is nonconstant; hence \(G\) is quasi-finite. Over \(W=\operatorname{Spec}\mathbb C[A,C,C^{-1}]\), there is no nonproper value by the complete escape analysis, so the map is proper and therefore finite there. Its Jacobian does not vanish on this inverse image, making it finite étale. The inverse image is a nonempty open subset of the irreducible affine plane, hence connected.

Milne, *Lectures on Étale Cohomology*, version 2.21, Theorem 21.3 (printed p.130), states the finite-étale/algebraic-topological equivalence for nonsingular complex varieties. It applies to the smooth \(W\), whose analytic fundamental group is \(\mathbb Z\). Its connected degree-\(n\) cover is the standard one \(C=w^n\) over \(W\). Therefore the source function field is \(\mathbb C(A,w)\), \(w^n=C\).

The normalization of the whole target in this field is \(Y=\operatorname{Spec}\mathbb C[A,w]\): \(w\) is integral over \(\mathbb C[A,C]\), and this polynomial ring is normal. The same field is \(\operatorname{Frac}(T)\). Every element of the target normalization is integral over \(R\subset T\), hence integral over the normal ring \(T\), and so lies in \(T\). This gives a birational map \(X=\operatorname{Spec}T\to Y\), quasi-finite because its fibers lie in fibers of \(G\). Zariski's Main Theorem for a birational quasi-finite map to the normal \(Y\) gives an open immersion. A missing divisor in \(Y\simeq\mathbb A^2\) would have an irreducible polynomial equation restricting to a unit in \(T\), whose only units are constants; dominance rules this out. The complement has codimension at least two, so normality/Hartogs gives \(\mathcal O(X)=\mathcal O(Y)\), and the affine open immersion is an isomorphism. This makes \(G\) finite, contradicting its nonempty nonproper-value graph. Thus the graph case is impossible, completing the sector theorem.

## Source transfer and exact limitation

The source adapter uses only the admitted chart’s literal $R\subset S=\mathbb C[x,y]$ and retained reciprocal relation $u^q=1/x$. If $T/R$ is finite, $u^q$ is integral over $R$ and therefore over $S$. Since $u^q=1/x$ lies in the original field $\operatorname{Frac}(S)$, normality of $S$ forces $u^q\in S$, contradicting the pole on the retained source line $x=0$. This argument does not require $u$ itself to lie in the original field when $q>1$. No equality of source and cover fields is needed. The monomial exponent here is the chart exponent (when its hypotheses identify $m=e_{\rm chart}-1$); it cannot silently be relabeled $e_M$ in a nonprimitive chart. There is also no claim that all admitted outputs have constant leading coefficient or degree two. Higher-degree or nonconstant-leading-coefficient residuals remain open, so this result does not close U3 or JC2.

The finite example checks in checks.json are corroboration only; they are not used for any universal inference. The candidate's citation and use of Theorem 21.3 are appropriately restricted to the smooth target \(W\).
