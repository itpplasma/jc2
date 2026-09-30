# Final independent audit: repaired quadratic producer and odd trace reduction

**VERDICT: PASS WITH SCOPE.** The previously identified \(\rho\)-indexing gap is repaired in the frozen nonmonic text. The inserted argument uses the already assumed nonproper-graph branch and proves that the index set defining \(\rho\) is nonempty. I found no new unsupported bridge in the nonresonant quadratic producer or in the odd-exponent trace theorem.

**MODEL PROVENANCE.** This audit was requested as **gpt-6-luna, reasoning max**. Serving identity was not independently queried.

## 1. Repaired nonmonic producer

The theorem remains: for \(A=\alpha(c)u^2+a(c)u+b(c)\), \(\alpha\ne0\), \(b\) nonconstant, \(B\in\mathbb C[u,c]\), and \(J_{u,c}(A,B)=ku^m\), \(k\ne0,m\ge1\), \(\deg(a^2-4\alpha b)>\deg\alpha\) implies \(\mathbb C[u,c]\) finite over literal \(\mathbb C[A,B]\), without a bound on \(\deg_u B\) or localization.

The changed line in Section 3 closes the earlier omission. On the fixed nonproper graph, \(C(v(c),c)\) has strictly negative order as \(c\to\infty\). If every coefficient \(d_i(c)\), \(i\ge1\), in \(C(v+z,c)=\sum_i d_i(c)z^i\) vanished, then \(C=F(c)\) for a polynomial \(F\). The negative-order condition forces \(F=0\), contradicting \(J(A,C)=ku^m\ne0\). Thus a nonzero \(d_i\) exists, the finite minimum defining \(\rho\) exists, and the stated strict bound \(\rho>-\sigma\) follows from \(\operatorname{ord}d_i-i\sigma<0\). This is the exact repair previously requested; it introduces no stronger hypothesis.

I rechecked the downstream argument against that repair. Jelonek’s Theorem 15 supplies the empty-or-pure-curve nonproper set. Closing the graph in a projective source compactification and normalizing a boundary curve over a generic point gives the infinity Puiseux branches used to split finite-\(c\) and \(c\)-infinity escape. For finite \(c\), a nonvertical generic component is excluded by
\[
 \left.\frac{dB}{du}\right|_{A=t}=-\frac{ku^m}{A_c};
\]
\(A_c\) has order at most \(2\), and if it vanished identically on the fixed-\(A\) branch then differentiating \(A=t\) would force \(A_u=0\), contradicting the nonzero Jacobian. The bounded \(B\)-series cannot have a derivative of order at least \(-1\). For a vertical component, the Chau application has \(x=u,y=c,P=B,Q=A-t_0\) in \(\mathbb C((u^{-1}))[c]\). Section 6 of the cited paper expressly extends Theorem 1.2 to such formal coefficient pairs. Since \(J(P,Q)=-ku^m\), every substitution \(c=\psi(u,\xi)\) has parameter-independent leading Jacobian coefficient; Chau’s theorem would require a singular precursor, which is impossible. This handles finite-\(c\) branches at zeros of \(\alpha\) as well.

For \(c\to\infty\), \(\delta=\deg D>d=\deg\alpha\) makes \(4\alpha t\) lower degree than \(D\). Thus \(A_u=\pm\sqrt{D+4\alpha t}\) has order \(\sigma=\delta/2\) and a nonzero leading coefficient independent of bounded \(t\). Root leading coefficients are also \(t\)-independent; in a cancellation in the quadratic formula, use \(u_+u_-=(b-t)/\alpha\), whose leading coefficient is independent of \(t\) because \(b\) is nonconstant. Hence \(ku^m/A_u\) has a fixed nonzero leading coefficient. Integration yields either a pole, the impossible \(-1\) Puiseux derivative order, or a polynomial limit \(f(t)\). The expansions are uniform on compact \(t\)-sets, so exceptional bounded target values are included. Each escaping component is therefore a polynomial graph.

For each such graph, the repaired \(\rho\) step is otherwise valid with rational Puiseux exponents: perturbing \(v\) by \(\xi c^{-\sigma}\) keeps \(A\) bounded, so the sheared \(C\) remains negative-order; the active \(d_i\) give a nonconstant \(q(\xi)\), while the exact quadratic Taylor formula gives nonzero \(p(\xi)c^\gamma\), \(\gamma=\max(\sigma+\rho,d+2\rho)>0\). At the matching specialization \(\xi_0\), both \(p\) and \(q\) vanish. The chain-rule determinant has leading coefficient proportional to \(-\gamma p q'\); the total \(c\)-derivative of \(C(\psi,c)\) has order strictly less than \(-1\), including when the lower Puiseux exponents are fractional. A nonzero fixed prefix would make the leading coefficient of \(k\psi^m\) a nonzero constant in \(\xi\), contradicting its vanishing at \(\xi_0\). Thus \(\psi=\xi c^\rho\), comparison gives \(\xi_0=0\), and \(C(0,c)=0\). Consequently every graph is \(B=f(A)\) with \(B(0,c)=f(b(c))\); nonconstant \(b\) forces all graphs to coincide. The cyclic-cover suffix is independent of monicity: after the target shear the map is quasi-finite, finite étale over \(\mathbb A^1\times\mathbb G_m\), and the connected cover is \(C=w^n\). The normalizer/Zariski Main/Hartogs argument excludes a proper open source plane. If the nonproper set is empty, properness gives finiteness directly.

## 2. Odd-exponent trace root reduction

For \(J(A,B)=ku^{2r+1}\), put \(K=r+1\). Over independent \(t\), the roots \(u_\pm\) of \(A=t\) are generically distinct because the discriminant \(D+4\alpha t\) is nonzero in \(\mathbb C(c,t)\). The symmetric trace
\[
 F(t,c)=B(u_+,c)+B(u_-,c)
\]
belongs to \(\mathbb C(c)[t]\), regardless of the degree of \(B\) in \(u\): the sum is a symmetric polynomial in the roots, hence a polynomial in their sum \(-a/\alpha\) and product \((b-t)/\alpha\).

Differentiate at fixed \(t\). Since \(A_u(u_\pm,c)=\pm\alpha(u_+-u_-)\) with the corresponding signs,
\[
 F_c=\frac{k}{\alpha}\,
 \frac{u_+^{2r+1}-u_-^{2r+1}}{u_+-u_-}
 =\frac{k}{\alpha}H_{2r}.
\]
For \(H_n=(u_+^{n+1}-u_-^{n+1})/(u_+-u_-)\), the initial values are \(H_0=1,H_1=s\), \(s=-a/\alpha\), and
\[
 H_n=sH_{n-1}-pH_{n-2},\qquad p=(b-t)/\alpha.
\]
Induction gives \(\deg_t H_{2r}=r\) and its \(t^r\)-coefficient is \(\alpha^{-r}\): the \(sH_{2r-1}\) term has degree at most \(r-1\), while \(-p\) has \(t\)-coefficient \(1/\alpha\). Writing \(F=\sum_j f_j(c)t^j\), coefficient comparison therefore gives the rational primitive equation
\[
 f_r'(c)=k/\alpha(c)^{r+1}.
\]
Equivalently, f_r/k is a rational primitive of 1/alpha^(r+1). This extraction is valid even if \(F\) has higher \(t\)-degree: their derivatives are zero by the same identity and do not affect the \(t^r\) coefficient. No degree bound on \(B\) is used.

For completeness, let nonconstant \(\alpha\) have degree \(d\), \(n\) distinct roots \(z_i\) with multiplicities \(d_i\), and suppose a rational \(f\) satisfies \(f'=1/\alpha^K\). At \(z_i\), the derivative has pole order \(Kd_i\). If \(Kd_i=1\), it is a simple pole with nonzero residue, impossible for the derivative of a rational function. Otherwise \(f\) has a pole of order \(Kd_i-1\). It has no other finite poles. At infinity \(f'\) has order \(-Kd\), so the polynomial part of \(f\) is constant; after subtracting it, \(f\) vanishes at infinity to order \(Kd-1\) (the simple case \(Kd=1\) was already excluded). Its total finite pole order is \(\sum_i(Kd_i-1)=Kd-n\). The degree-zero divisor of a rational function then implies \(Kd-1\le Kd-n\), so \(n\le1\). Since \(\alpha\) is nonconstant, \(n=1\), and the excluded simple-pole case gives \(Kd\ge2\). Thus \(\alpha=C(c-c_0)^d\), \(d(r+1)\ge2\). Constant \(\alpha\) is the other case.

The exact verifier’s 18 residue and primitive controls are finite corroboration, not the universal argument.

## Source accounting and residual

For an admitted chart, finiteness over literal \(R\) makes \(u^q\) integral over \(R\subset S=\mathbb C[x,y]\). The relation \(u^q=1/x\) places \(u^q\) in the original \(\operatorname{Frac}(S)\); normality of \(S\) then forces \(1/x\in S\), contradicting its pole on the retained source line \(x=0\). This avoids requiring \(u\) itself to lie in the original field when \(q>1\), and does not identify the cover field with the source field. Here \(q\) is the reciprocal-cover exponent. When the chart identifies \(m=e_{\rm chart}-1\), \(m\) remains that chart exponent; in a nonprimitive chart it is not promoted to \(e_M-1\).

The trace theorem needs no noncollapse hypothesis and does not invoke a source-field trace. For an odd Jacobian-power exponent \(m=2r+1\) and quadratic output it excludes multiple distinct roots of \(\alpha\). The monic result handles constant \(\alpha\), and the nonmonic producer handles \(\deg D>\deg\alpha\). Thus the remaining quadratic sector is \(\alpha=C(c-c_0)^d\), \(d\ge1\), \(\deg D\le d\), and \(d(r+1)\ge2\); higher primitive normal degrees and all other chart-selector issues remain. Neither result supplies a universal selector or resolves JC2.
