VERDICT: PASS WITH SCOPE

REVIEWED SCOPE:
For P,Q in C[x,y] with constant nonzero Jacobian, and q,e>=1, n=q+e, beta in w*C[w], suppose the complete pullbacks under x=u^(-q), y=u^n(c-beta(1/u)) are A,B in T=C[u,c]. Then after every polynomial target automorphism both normal degrees are at least 2n and the maximum is at least 3n. Under the stated complete monomial descent A=Abar(u^h,c), B=Bbar(u^h,c), h|e, this gives the displayed bounds in U=u^h for every m=e/h-1>=0. No source selector, upper degree bound, or JC2 closure is asserted.

FIRST BAD BRIDGE: none in this scope.

EVIDENCE:
For each r>=1, holding w fixed in the chart identity gives the exact derivative relation
  partial_y^r P(w^q,y) = w^(nr) (partial_c^r A)(w^(-1), w^n y+beta(w)).
Indeed, after substituting c=w^n y+beta(w), the chart's second source coordinate is y and partial_y=w^n partial_c. The identity is in the Laurent polynomial/rational-function ring and its left side is polynomial. Since beta is divisible by w, c(w,y) is regular at w=0. If D=deg_u A, every term of partial_c^r A has u-degree at most D and coefficient regular after c=c(w,y); the right side has w-order at least nr-D. If D<nr, its constant coefficient vanishes, so partial_y^r P(0,y)=0. In characteristic zero this yields deg_y P(0,y)<=floor(D/n), with the zero restriction included; conversely, a nonzero line restriction of degree r forces D>=nr. The same proof applies to Q. This uses every r exactly, not a finite-jet approximation.

If P(0,y) is affine with nonzero slope, (P,Q) is injective on the actual source line x=0. If P(0,y) is constant, the source Jacobian restricted to that line is P_x(0,y)Q_y(0,y)=kappa. Since both factors lie in C[y] and multiply to a nonzero constant, both are nonzero constants; Q(0,y) is affine with nonzero slope, again giving injectivity. Gwozdziewicz Theorem 1.1 applies over C and makes (P,Q) an automorphism. This contradicts the chart pullback: automorphy gives x=F(P,Q), so u^(-q)=F(A,B) would belong to C[u,c], which it does not. Thus no component can have line restriction degree at most one. Swapping P and Q gives the same conclusion for the other component. Therefore both line restrictions have degree at least two and the r=2 jet bound gives deg_u A,deg_u B>=2n.

If both line restrictions had degree exactly two, a constant linear combination Q-lambda P cancels their leading quadratic coefficients. The corresponding triangular target automorphism keeps the source Jacobian nonzero constant and both chart outputs polynomial, while one transformed line restriction has degree at most one. The preceding contradiction rules this out. Hence for every target coordinate system at least one line restriction has degree at least three, and the r=3 jet bound gives max(deg_u A,deg_u B)>=3n. For any initially chosen target automorphism, all arguments apply to that transformed pair; its chart outputs are polynomial functions of A,B and its source Jacobian is still a nonzero constant. No source coordinate change or line replacement occurs.

For the descent, deg_u A=h deg_U Abar and likewise for B. The lower bounds imply
  deg_U Abar,deg_U Bbar >= ceil(2(q+e)/h)
  max(deg_U Abar,deg_U Bbar) >= ceil(3(q+e)/h).
Using h|e and m=e/h-1, these equal 2(m+1)+ceil(2q/h) and 3(m+1)+ceil(3q/h), respectively. Since q/h>0, the ceilings are at least one, yielding 2m+3 and 3m+4. This does not require h|q or identify the cover field with the source field; only u^q=1/x lies in the source field. The chart exponent e remains distinct from any e_chart=s*e_M notation.

The primary PDF was checked locally: Gwozdziewicz, *Injectivity on one line*, arXiv:alg-geom/9305008v1, Theorem 1.1 printed p.1 and proof pp.1-2. It assumes an algebraically closed characteristic-zero field, a polynomial plane map with constant nonzero Jacobian, and injectivity on an actual affine source line; the application above meets those assumptions. The theorem is used as a cited premise, not inferred from the chart calculation.

SCOPED PRIOR-EVIDENCE CHECK:
The earlier W16 one-bottom-zero exclusion uses the same one-line theorem only on a selected q=1,n=3,beta=s profile. The Moskowicz filter concerns q=1 terminal source profiles and selected partial-degree criteria; the q_i source-degree terminal adapter supplies q_i*R<=n_i*d under common-leading-form hypotheses. Those results do not state this all-q per-output jet bound. The previous degree-n adapter is strictly weaker: the exact r=2 and r=3 implications add the source-line degree information. No duplicate universal chart bound was found in the scoped evidence inspected.

CONDITIONAL SUFFIX THAT SURVIVES:
All conclusions after the jet identity follow under the stated actual-source and complete-pullback assumptions. The target shear used to cancel quadratic restrictions is an automorphism and preserves the literal generated ring.

UNNECESSARY DEPENDENCIES:
No power-Jacobian classification, parity assumption, discriminant condition, or finite experiment is used. The Gwozdziewicz theorem is the only external mathematical premise.

NON-CLAIMS:
The theorem does not select a chart on every Keller source, bound the degrees above, or prove the unrestricted high-degree class empty. It does not imply u is an original-source element and does not close JC2. The arithmetic applies only to a lawful complete descent with h|e; it does not replace e_chart by an original ramification index.

REOPENING CONDITION:
Any extension must retain complete same-source chart pullbacks and the actual x=0 source line, or supply a new source-side argument. The present result leaves high-degree outputs to be handled by a separate universal mechanism.

Provenance: reviewed at the requested gpt-6-luna / max setting; no independent serving-identity query was made. The proof-audit skill and project mathematical-contract were consulted, and the cited primary PDF was checked locally.
