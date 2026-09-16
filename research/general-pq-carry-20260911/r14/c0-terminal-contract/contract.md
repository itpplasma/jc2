# R14-C0 terminal contract: implications, not new axioms

Evidence cutoff: 2026-09-16; exact refs in source-pins.json.
ROOT means research/general-pq-carry-20260911/ literally.

## 1. Immutable target and classification

For every P,Q in C[x,y] with J(P,Q)=kappa in C*, produce g1,g2 in C[r,s] and prove separately

    g1(P,Q)=x, g2(P,Q)=y, P(g1,g2)=r, Q(g1,g2)=s.

Alternatively return explicit exact characteristic-zero polynomial coefficients and a verified collision or certified generic field degree greater than one. Neither target is established by the inspected packet.

REVIEWED-CANDIDATE means this independent referee reconstructed a supplied proof at its precise hypotheses. It does not mean controller freeze, Gate F, or kernel verification. AUTHOR-PROOF applies to new C0 arguments pending a different reviewer. CONDITIONAL means the named antecedent/interface is not supplied. MISSING means no constructor/proof was supplied in the bounded evidence, not a theorem of impossibility.

## 2. Separate arrows

| ID | Arrow | Checked status and exact first debt |
|---|---|---|
| A0 | existence of a Keller counterexample -> a degree-gcd-minimal counterexample | Elementary well-ordering selection; reported formal implementation in F03. No local kernel replay. This is not preparation, and not degree-sum minimality. |
| A1 | arbitrary/minimal counterexample -> admissible prepared source | MISSING at the actual scope. F03 names PreparesDegreeGcdMinimalCounterexamples. The cited specialized GGV interfaces do not construct general all-corner preparation. |
| A2 | prepared source -> faithful complete H6 record with translated endpoint marks | CONDITIONAL on the exact preparation and reviewed source theorems. The endpoint adapter retains literal nonzero pure highest-y rows. It cannot manufacture those rows. |
| A3 | faithful H6 -> every terminal U1 sector/record | MISSING universal identification/coverage. F03 separates LegacyU1IdentifiesPreparedSources: source initial forms are not whole-chart HasLeadingForm. Zero, rank-drop, endpoint and lower-weight cases remain required. |
| A4 | complete terminal record -> P1/X1 exact coefficient system | MISSING for an actual returned R14 reduced compiler. Native coefficient compilation below is exact, but identifying a reduced parametrization with all terminal records is an additional theorem. |
| A5 | search-system solution -> original P,Q | CONDITIONAL on explicit polynomial decoding, all inverse-image marks, exact field and units, and all native Jacobian coefficients. This is independent of A1--A4 coverage. A restricted ansatz can produce a valid counterexample. |
| A6 | no solutions in every reached complete record -> no Keller counterexample | Logically valid conditional consumer, BLOCKED on A1--A4 and universal exclusion. Empty finitely many ansatz sectors cannot instantiate it. |
| A7 | generic field degree one -> four polynomial inverse identities | REVIEWED-CANDIDATE for R13/05 section 2; reconstructed below. Degree one itself remains OPEN. |

Paper graph labels 'FRONTEND reviewed' and 'H6_U1 reviewed infrastructure' are not treated as proofs of A1 or A3. The bounded F03 status explicitly exposes these debts. It also reports pre-step CI failure and no local Lean/lake; declarations present in a file are not a successful kernel build.

## 3. Finite-type complex-point contract (checked scope correction)

Fix ONE finite discrete record sigma. Write an explicit finite presentation

    R = C[c_1,...,c_n,u_1,...,u_s]/(u_i*d_i(c)-1, presentation relations),

where every prescribed inequation is represented by one of the inverted d_i. Let I be the COMPLETE incidence ideal, with the same source variables in its linear and nonlinear rows. Set B=(R/I)[1/kappa]. Then

    B has no C-valued points <=> B=0 <=> exists N>=0, kappa^N in I.

Proof. B is a finite-type C-algebra (adjoin one generator v with v*kappa=1). If B were nonzero, a maximal ideal would exist; its residue field is finite over C by Hilbert Nullstellensatz, hence C. That gives a C-point, a contradiction. Conversely the zero algebra has no unital C-point. The localization is zero exactly when kappa^N*1=0 in R/I for some N. This proves the claimed equivalence, without replacing R/I by its reduction.

Foundation: Stacks Project, Theorem 10.34.1, tag 00FV, https://stacks.math.columbia.edu/tag/00FV (read 2026-09-16). This is an application of the finite-type residue-field theorem, not a generic-fibre argument.

N may depend on sigma. Quantifying over every sigma does not require one uniform N. An unbounded family of finite labels must nevertheless be covered by an actual theorem; a finite experiment is not that theorem. Infinite localizations or infinitely presented 'records' require a separate finite-type justification before this argument is used. If units are not already localized, the certificate in the original coefficient polynomial ring may require powers/products of those units as well as kappa.

This statement is about absence of points of the ENTIRE incidence algebra. It does not say that a cokernel element vanishing in every field fibre is zero over R. Example: T=[lambda^2], b=lambda over C[lambda]. The class of b is nonzero in coker T, but every complex specialization of Tg=b is soluble. Nor does nonzero universal cokernel class imply nonzero class on every fibre. Retain nilpotents for such integral/module/base-change assertions, without making them an artificial prerequisite for JC2 over C.

## 4. Exact native coefficient and chart interfaces

For finite supports write P=sum p_ij*x^i*y^j and Q=sum q_kl*x^k*y^l. EVERY native coefficient equation is

    sum_{i+k-1=a, j+l-1=b} (i*l-j*k)*p_ij*q_kl
        = kappa*[a=0 and b=0],  a,b>=0.

The finite index range is obtained from both complete supports, including the constant row even when absent from their Jacobian support. Zero coefficients are retained as variables/strata rather than divided out. This formula follows by multiplying the two differentiated sums; its converse is polynomial coefficient uniqueness. A source-coordinate response block is not a substitute for this list.

For a chart x=a(t)+z*t^R, y=t^(-H), H>0, a(t) a finite Laurent polynomial, define F=P(x,y), G=Q(x,y). Then

    J_(z,t)(F,G) = -H*t^(R-H-1) * J_(x,y)(P,Q)|chart.

The substitution is injective: highest z-degree of a nonzero polynomial in x has coefficient t^(R*d) times its nonzero leading polynomial in t^(-H); distinct powers of y give distinct t exponents. This proof works over any coefficient ring with these Laurent units and integer H>0. Thus source-Jacobian equivalence is valid WHEN F,G are in the original polynomial image.

The image test is exact. Inverse-substitute z=(x-a(t))*t^(-R). A finite Laurent F is in that image exactly when the resulting element of C[x,t,t^-1] has only t exponents -H*j, j>=0. Decode x^i*t^(-H*j) to x^i*y^j. All forbidden coefficient equations must be imposed on both F and G. Rational functions with nonmonomial denominators must first be proved Laurent; truncated expansions do not pass. The same decoder must transport caps, source, endpoint, deck and nonlinear marks before a reduced-system equivalence is asserted.

These algebraic interfaces are AUTHOR-PROOF C0 infrastructure, not a new universal preparation/completion theorem. Their executable regression is the next checkpoint. No returned P1/X1 compiler was available at the initial branch scan.

## 5. Darboux extractor prohibition

R13/00 and /05 report polynomials A,B with J(A,B)=c*A at the extractor's scope and two scoped no-go results. Neither report proves that A,B are the leading pair of the original P,Q. Neither proves that every terminal Keller pair belongs to C[A,B/A]. Accordingly no universal completion theorem may use that identification as an implicit premise. R13/07 and R12-10/012 are named dependencies to open for the direct review; their no-go conclusions will not be strengthened beyond their ring-membership hypotheses.

## 6. Independent review of degree one -> four identities

Assume C(x,y)=C(P,Q), J(P,Q)=kappa!=0. The nonzero Jacobian gives algebraic independence. Express x=f(P,Q)/g(P,Q) with f,g coprime in C[r,s]. If an irreducible b in C[x,y] divided g(P,Q), it would also divide f(P,Q). The image of the irreducible curve b=0 lies in the finite common zero set of coprime plane polynomials f,g, hence is one point (r0,s0). Thus b divides both P-r0 and Q-s0. Writing these as b*p and b*q and expanding their Jacobian shows b divides J(P,Q), impossible. Therefore g(P,Q) has no irreducible factor and is a nonzero unit. It follows that x belongs to C[P,Q]; likewise y.

Choose g1,g2 with g1(P,Q)=x and g2(P,Q)=y. Substitution C[r,s]->C[x,y] is injective by algebraic independence. Substituting into P(g1,g2)-r and Q(g1,g2)-s gives zero, so injectivity proves the other two identities. No properness, finite-etale assumption, or polynomial rational-inverse shortcut was used. This validates the R13 consumer, not its absent degree-one antecedent.

## 7. P2, X2, and witness acceptance

P2 must distinguish original L=C(x,y), target K=C(P,Q), auxiliary E=L(Yhat), and the residue-cover field. Algebraicity in E and an auxiliary ramification calculation do not give rationality in L. Sol can be composed only for the same generic translated pair, derivation, original field and normalized leading term supplied by its review.

X2 must supply a plane map directly. A three-dimensional construction, rational near-map or specialization slogan is not a witness. Acceptance requires exact coefficient lists; direct constant nonzero native Jacobian; and either two distinct exact source points with identical images or a certified generic degree >1. Two separately implemented evaluators must agree. Unsupported coefficient fields, degree assertions and nonpolynomial input are rejected as unverified, not accepted heuristically. A generic-degree certificate must be checked, not inferred from failure to find an inverse.

## 8. Delivery boundary

Write/push only the assigned C0 branch. Do not push main/max, rewrite history, or replace worker conclusions by an optimistic aggregate. No R14 producer result has yet been reviewed. No new result is Gate-F-promoted. Root graph/schema changes and exact test evidence follow in a substantive executable checkpoint. The terminal goal remains OPEN.
