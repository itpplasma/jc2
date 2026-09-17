# Independent review: three-lower-term exclusion

Review date: 17 September 2026.
Reviewer: Ohm (independent bounded review agent `01a0ae0f-42b8-7453-a003-924704b2ff21`).
Author and reviewer are different agents. The reviewer was read-only and was
not asked to explore JC2 or construct additional proofs.

Frozen candidate SHA256:
`55e511d911a7d58b0db3987ab0c10eeae262e69b9483c30775ddf9e0d635b811`.
The candidate is `../05-three-lower-term-theorem.md`; its text is deliberately
unchanged after review. Its original "review pending" label records the
freeze-time state; the current review is recorded here and in PLAN/the graph.

Verdict: independent scoped PASS; repository status remains AUTHOR-PROOF.
No PROVED HERE promotion is performed on the worker branch. The reviewer
inspected but did not execute the checker. The separately sealed checker
reports 8961 exact assertions, and a clean Git archive replay passed.
The editorial suggestions below do not alter the frozen mathematics.

## Verbatim reviewer report

Scoped independent PASS. I found no mathematical gap in the claim: a polynomial with nonzero top monomial \(x^a y^b\), \(a,b\ge2\), and at most three nonconstant lower monomials inside the closed rectangle has no polynomial Keller mate of any degree.

Reviewed [note 05](/home/ert/proj/jc2/research/r17-rns-terminal-solver-20260917/05-three-lower-term-theorem.md), with verified SHA256:
```text
55e511d911a7d58b0db3987ab0c10eeae262e69b9483c30775ddf9e0d635b811
```

Dependency: the literal source-line lemma in [U2 §2](/home/ert/proj/jc2/research/general-pq-carry-20260911/r15/u2-arbitrary-degree-fibre/continuation/02-arbitrary-mixed-subring-classification.md). Its recorded status remains AUTHOR-PROOF. I independently checked that lemma’s argument; this review makes no PROVED HERE promotion.

The independent checks are:

- **Elimination and lifting.** Solving the native gradient equations gives
  \[
  X=\frac{id\,t-j}{D},\qquad Y=\frac{b-ad\,t}{cD}.
  \]
  The rectangle gives \(1\le M<N\), and
  \(h=(a-1)m-(i-1)n\). Reduced compatibility \(A^m=B^n\) is sufficient: if \(en+fm=1\), then \(Z=A^eB^f\) satisfies \(Z^n=A,\ Z^m=B\). Taking \(y^g=Z\) and \(x=y^d/t\) therefore produces an actual torus critical point. No extra root-of-unity component is admitted.

- **All eliminant strata.** For \(h<0\), clearing the negative power yields degree \(n-h>m\) and nonzero constant. For \(h=0\), degree is \(n\ge2\); if zero is a root, \(bm=jn\) gives
  \[
  F'(0)=ndb^{n-1}(a-i)\ne0,
  \]
  so another root remains. For \(h>0\), \(F(0)=-b^n\). In the equal-degree case, derivatives at \(0\) and \(t_1\) exclude constancy unless \(h=m=1,n=2\). Then
  \[
  F=(Cid-a^2d^2)t^2+(2abd-Cj)t-b^2.
  \]
  Together with \(i=a/2,\ j=(b+d)/2\), coefficient cancellation forces exactly \(d=j=b,\ C=2ab,\ c^2=4\). The forbidden nonzero roots \(t_1,t_2\) are excluded throughout because \(D\ne0\).

- **\(D=0\).** Independently,
  \[
  bxP_x-ayP_y=bx-ad\,y^d.
  \]
  Substitution \(x=(ad/b)y^d\) gives equation (8), whose constant is \(1\) and whose leading term cannot cancel because \(N>M\). Its nonzero root makes both derivatives vanish, including when \(c=0\).

- **Zero coefficients and axes.** For nonconstant \(G\), set
  \[
  H(y)=y^{a+b-1}G'(y)^{a-1}+\frac{b^{a-1}}{a^a}.
  \]
  On \(x=(a/b)yG'\), direct differentiation gives
  \[
  P_x=\frac{a^a}{b^{a-1}}H,\qquad P_y=G'P_x.
  \]
  Every root of \(H\) has \(yG'(y)\ne0\). This covers \(c=0\) and pure-\(y\) additions. Constant \(G\) is excluded directly by U2 at \(x=0\). Pure-\(x\) additions with \(d\ge2\) give the stated critical point on \(y=0\); \(d=1\) is covered after exchanging axes. Cancellation of the linear coefficient gives either the origin as a critical point or the exchanged U2 case. A nonzero combined linear coefficient is handled by normalization.

- **Normalization and support coverage.** The prescribed scalings satisfy
  \[
  \frac{\alpha\sigma}{\tau}
  =\frac{\beta\rho^d}{\tau}
  =\frac{\sigma^a\rho^b}{\tau}=1.
  \]
  They preserve existence of a polynomial mate with nonzero constant Jacobian. After combining coefficients and removing constants, absence of linear terms gives a critical origin. Otherwise choose an actual linear term; absence of a transverse pure-axis term invokes U2, and its presence leaves at most one additional monomial. The case split is exhaustive.

- **Actual U2 hypotheses and proof.** A constant restriction on \(x=\alpha\), positive \(y\)-degree, and a hypothetical polynomial Keller mate are exactly the needed hypotheses. After translation, the Jacobian restriction forces coefficient orders \(h_i\ge2\) and \(Q(0,y)=\lambda y+\mu\). Writing \(\min h_i/i=p/q\), weights \((q,-p)\) give least parts \(F_0(x^py^q)\) and \(H\), with \(\ell=\mathrm{wt}(H)\le-p\). Independently,
  \[
  J(F_0,H)=-\ell x^{p-1}y^{q-1}F_0'(x^py^q)H
  \]
  is nonzero of weight \(\ell+p-q\le-q<0\). Higher parts cannot cancel it. This contradicts a constant Jacobian. The repeated exception meets these hypotheses and is correctly identified as noncritical.

Three editorial issues: “constant vertical fibre” should mean “constant restriction to a vertical source line”; “nonunit linear coefficients” should say “normalization of nonzero coefficients”; and §5’s references to the fixed-\(P\) theorem of “note 02” can be replaced by the direct U2 applications above.

I inspected the checker without executing it. Its binomial grid is finite calibration only.

Arbitrary supports with **four or more lower terms**, and full RNS, remain **OPEN**.

