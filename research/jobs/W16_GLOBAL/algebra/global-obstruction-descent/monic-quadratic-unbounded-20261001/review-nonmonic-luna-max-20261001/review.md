# Independent proof audit: nonmonic quadratic extension

**VERDICT: REPAIR.** The extension’s global mechanism is sound on the stated sector, but one inference in the generalized Newton step needs its graph hypothesis stated. The exact repair below uses that existing hypothesis; it does not narrow the theorem.

**REVIEWED SCOPE.** For \(T=\mathbb C[u,c]\), \(A=\alpha(c)u^2+a(c)u+b(c)\), \(\alpha\ne0\), \(b\) nonconstant, \(B\in T\), and \(J_{u,c}(A,B)=ku^m\), \(k\ne0\), \(m\ge1\), the claim is that \(\deg D>\deg\alpha\), \(D=a^2-4\alpha b\), implies \(T\) finite over literal \(R=\mathbb C[A,B]\). No degree bound on \(B\), no localization, no universal source-chart selector, and no JC2 conclusion are claimed.

The requested review invocation was **gpt-6-luna, reasoning max**. I did not independently query serving identity. I reconstructed the universal arguments; the 21 finite checks are corroboration only.

## First unsupported bridge and exact repair

Section 3 expands \(C(v+z,c)=\sum d_i(c)z^i\) and immediately defines \(\rho=\min_i(-\operatorname{ord}d_i/i)\). It does not first establish that the indexing set of nonzero \(d_i\) with \(i\ge1\) is nonempty. Without that fact, the minimum and the subsequent truncation are not yet defined. The Jacobian identity alone does not provide the missing fact: \(A=u^2+b(c)\), \(C=c\) has \(J(A,C)=2u\) while every such \(d_i\) vanishes. This example is finite and is not a counterexample to the theorem; it shows why the active graph hypothesis is needed here.

The exact repair under the existing graph hypothesis is immediate. Here \(v(c)\) is a root branch with \(c\to\infty\) on the nonproper graph, and \(C(v(c),c)\) has strictly negative \(c\)-order. If every \(d_i\), \(i\ge1\), vanished, then \(C=F(c)\) for a polynomial \(F\), so \(F(c)=C(v(c),c)\) would have strictly negative order at infinity. A nonzero polynomial in \(c\) has nonnegative order there, hence \(F=0\). This would give \(J(A,C)=0\), contradicting \(ku^m\ne0\). Thus some \(d_i\ne0\), and the stated \(\rho\) is defined. This replacement uses the candidate’s existing graph hypothesis and leaves the Newton argument unchanged.

## Escape analysis and cited inputs

The map \((A,B):\mathbb A^2\to\mathbb A^2\) is dominant since its Jacobian is nonzero. Jelonek’s Theorem 15 (local 1993 paper, printed p.259) gives an empty or pure uniruled curve as the nonproper-value set. The generic branch extraction can be seen directly: close the graph in \(\mathbb P^2\times\mathbb A^2\); the image of its source-infinity boundary is exactly the set of escaping limits. For each nonproper curve component, a boundary curve dominates it. Normalize that boundary curve and take a local parameter at a generic point; Newton–Puiseux gives the required branch over the component function field. Its source coordinates fall into the candidate’s finite-\(c\) or \(c\)-infinity cases, which exhaust escape.

For a finite-\(c\) branch with a nonconstant \(A\)-coordinate on its image component, fixing the generic value \(A=t\) gives a Puiseux root \(c=c(t,u)\) bounded as \(u\to\infty\). Along this fixed-\(A\) branch,
\[
 \frac{dB}{du}=-\frac{J_{u,c}(A,B)}{A_c}
              =-\frac{k u^m}{A_c}.
\]
The coefficients of \(A_c=\alpha'(c)u^2+a'(c)u+b'(c)\) stay bounded on the branch, so if \(A_c\) is nonzero its \(u\)-order is at most \(2\). If it vanished identically, differentiating \(A(u,c(t,u))=t\) would also give \(A_u=0\), contrary to the nonzero Jacobian. Thus the displayed derivative is nonzero and has order at least \(m-2\ge-1\). A bounded Puiseux series has derivative of order strictly less than \(-1\); order exactly \(-1\) also has no Puiseux primitive. This excludes such a generic branch.

For a vertical component \(A=t_0\), the cited Chau result applies with \(x=u\), \(y=c\), \(P=B\), \(Q=A-t_0\): these lie in \(\mathbb C((u^{-1}))[c]\), since their \(u\)-coefficients are polynomials, and the local Section 6 explicitly extends Theorem 1.2 to such coefficient-field pairs without a generic source-coordinate assumption. Along a dicritical series for the vertical component, \(P\) has a nonconstant finite limit and \(Q\) tends to zero with negative order, so \(a_\phi=0,b_\phi<0\). The exact Jacobian \(J(P,Q)=-ku^m\) has a nonzero leading coefficient independent of the free series parameter after every substitution; hence \(\phi\) cannot be singular. Chau Theorem 1.2 (printed p.3), proved in Section 5 (pp.7–8), would then produce a horizontal series \(\psi\) of \(Q\) that is singular. But the same parameter-independent Jacobian coefficient makes every such \(\psi\) nonsingular, a contradiction. Equivalently, the Section 5 determinant identity makes the Jacobian leading coefficient proportional to \(p_\psi q'_\psi\); the predecessor specialization that yields the finite dicritical limit forces the required vanishing. Thus finite-\(c\) vertical escape is excluded, including at zeros of \(\alpha\) and common zeros of \(\alpha,a\).

For \(c\to\infty\), put \(d=\deg\alpha\), \(\delta=\deg D>d\), and \(\sigma=\delta/2\). The two roots of \(A=t\) are
\[
 u_\pm=\frac{-a\pm\sqrt{D+4\alpha t}}{2\alpha}.
\]
The discriminant square root has order \(\sigma\) and leading coefficient independent of bounded \(t\), because \(4\alpha t\) has strictly lower degree than \(D\). Both root expansions are Puiseux series with coefficients polynomial in \(t\). Their leading coefficients are nonzero and independent of \(t\): if the leading terms in the numerator cancel, use \(u_+u_-=(b-t)/\alpha\), whose leading term is independent of \(t\) because \(b\) is nonconstant. Also \(A_u(u_\pm,c)=\pm\sqrt{D+4\alpha t}\) has order \(\sigma\) and nonzero \(t\)-independent leading coefficient.

Consequently \(dB/dc|_{A=t}=ku^m/A_u\) has a nonzero leading term independent of \(t\). If its order is \(>-1\), integration forces a pole; if it is \(-1\), no Puiseux primitive exists; if it is \(<-1\), \(B\) has a finite limit \(f(t)\in\mathbb C[t]\). These expansions and conclusions are uniform for \(t\) in compact sets, including exceptional fixed target values. Every c-infinity nonproper component is therefore a polynomial graph \(B=f(A)\).

## Generalized graph precursor and finite suffix

Fix one graph, set \(C=B-f(A)\), and take a root \(v(c)\) of \(A=t_0\) realizing that graph. Then \(C(v,c)\) has strictly negative order, \(A_u(v,c)\) has order \(\sigma\), and \(\deg\alpha=d<2\sigma\). For \(z=\xi c^{-\sigma}\),
\[
 A(v+z,c)=t_0+A_u(v,c)z+\alpha(c)z^2
\]
stays bounded. The uniform graph estimate therefore makes \(C(v+\xi c^{-\sigma},c)\) strictly negative-order coefficientwise in \(\xi\), giving \(\operatorname{ord}d_i-i\sigma<0\). By the repair above at least one \(d_i\ne0\); hence \(\rho=\min_i(-\operatorname{ord}d_i/i)>-\sigma\).

Truncate \(v\) above order \(\rho\), insert \(\xi c^\rho\), and call the result \(\psi(c,\xi)\). The active \(d_i\) terms give \(C(\psi,c)=q(\xi)+\) strictly negative Puiseux orders with nonconstant \(q\). The exact quadratic Taylor identity for \(A\) gives \(A(\psi,c)=p(\xi)c^\gamma+\) lower terms, with
\[
 \gamma=\max(\sigma+\rho,d+2\rho)>0.
\]
The leading polynomial \(p\) is nonzero: the linear term has nonzero coefficient from \(A_u(v)\), and if the linear and quadratic orders tie, the nonzero leading coefficient of \(\alpha\) supplies a nonzero quadratic term. At the coefficient \(\xi_0\) matching \(v\), \(p(\xi_0)=q(\xi_0)=0\).

The same chain-rule determinant identity as in the frozen monic result, now with rational Puiseux orders, gives leading Jacobian coefficient proportional to \(-\gamma p q'\). Indeed the total \(c\)-derivative of \(C(\psi,c)\) has order strictly less than \(-1\), so it is lower than the \(A_c C_\xi\) term. Since \(p(\xi_0)=0\), this coefficient vanishes at \(\xi_0\). A fixed nonzero prefix term above \(\rho\) would make the leading coefficient of \(k\psi^m\) a nonzero constant in \(\xi\), impossible. Therefore \(\psi=\xi c^\rho\). Comparing leading coefficients gives \(\xi_0=0\), and \(C(0,c)\) is a polynomial with only negative-order terms, hence \(C(0,c)=0\).

For each graph this proves \(B(0,c)=f(b(c))\). If two graphs \(f_1,f_2\) occurred, \((f_1-f_2)(b(c))=0\); since \(b\) is nonconstant, \(f_1=f_2\). Thus a nonempty nonproper set is exactly one graph, and the critical image lies on it.

After the literal target shear, the cyclic-cover suffix from the frozen monic result does not use monicity. The map \(G=(A,C)\) is quasi-finite because any contracted curve must lie in \(u=0\), where \(G=(b(c),0)\) is nonconstant. Over \(W=\operatorname{Spec}\mathbb C[A,C,C^{-1}]\), absence of nonproper values makes \(G\) finite étale; its inverse image is a nonempty open in the irreducible source plane, hence connected. Milne Theorem 21.3 (v2.21, printed p.130) identifies this cover with \(C=w^n\), so the target normalization is \(\mathbb C[A,w]\). The normal source ring contains that normalization, inducing a birational quasi-finite map to the normalized plane; Zariski’s Main Theorem makes it an open immersion. Constant units exclude a missing divisor, and normal Hartogs extension excludes a codimension-two complement, so the immersion is an isomorphism. This contradicts the nonempty graph. If the nonproper set was empty from the start, the map is proper and hence finite by the affine properness criterion. Thus the repaired argument establishes the sector theorem.

## Source transfer, dependencies, and non-claims

For an admitted chart, keep \(R\subset S=\mathbb C[x,y]\) literal and the retained relation \(u^q=1/x\). Finiteness makes \(u^q\) integral over \(R\), hence over \(S\). Since \(u^q=1/x\) lies in the original \(\operatorname{Frac}(S)\), normality of \(S\) forces \(u^q\in S\), contradicting its pole on the retained line \(x=0\). This does not require \(u\in\operatorname{Frac}(S)\) when \(q>1\), nor equality of source and cover fields. The exponent remains the chart exponent; it is not promoted to an intrinsic source ramification index in a nonprimitive chart.

I checked the cited local primary inputs at the frozen versions: Jelonek Theorem 15; Chau Theorem 1.2 and Sections 5–6; Milne Theorem 21.3. Chau’s Section 6 is the needed formal-pair extension, not a claim that every actual Keller chart has this quadratic shape. The cyclic suffix depends on the earlier frozen result’s proof, whose review is included in this packet’s freeze. No finite verifier example supplies the universal statements.

The repaired conclusion is limited to \(\deg D>\deg\alpha\). The resonance \(\deg D\le\deg\alpha\), charts of primitive normal degrees both at least three, and any source selector into the producer remain open. This result is not a JC2 proof.
