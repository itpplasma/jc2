# Nilpotent separators give exact kappa-saturated certificates

Status: AUTHOR PROOF, independent review pending. The algebraic theorem below is universal in its stated hypotheses. A producer of those hypotheses for EVERY actual H9/H10 record is still OPEN; this note does not relabel that producer as proved.

## 1. Why annihilator, section and order ideal must remain distinct

For a section r=(r_1,...,r_q) of a finite free module over R, its exact zero scheme is defined by the ORDER ideal (r_1,...,r_q), not by Ann(r) or by the Fitting ideals of the ambient free module. For example r=epsilon in R=Q[epsilon]/(epsilon^2) is nonzero but is killed by the nonzero base change R -> R/(epsilon). Nonzero in the universal ring is not universal nonvanishing.

For a complete linear marked map T:R^a -> R^b, nonzero [b_source] in coker(T) does not imply a unit-valued scalar separator. Take

    R=Q[epsilon]/(epsilon^2), T=[epsilon], b_source=1.

There is no exact R-linear separator lambda with lambda*T=0 and lambda*b_source a unit: the first equality forces lambda in (epsilon). Nevertheless the complete incidence equation epsilon*u-1 has an explicit unit certificate

    -(1+epsilon*u)*(epsilon*u-1)=1.                  (1)

Thus exact nonreduced exclusion can require a NONLINEAR certificate multiplier even for a linear coefficient map. It is not legitimate to demand a unit-valued exact dual witness on every nilpotent fibre and declare exclusion impossible when that witness fails.

The ambient row cokernel in 001 is free; the issue here is the complete marked incidence algebra after constraints. Fitt_0(R/I)=I retains nonreduced equations, but merely computing Fitting ideals does not show I=(1). These elementary Fitting facts agree with Stacks Project tags 07Z6/07ZA; they do not replace a certificate.

## 2. Exact nilpotent-separator theorem

Let R be any commutative ring, H=(h_1,...,h_s) its complete mark ideal, T an r by a matrix over R, b in R^r, and u_1,...,u_a the finite coefficient unknowns. Set

    I=H*R[u]+( (T*u-b)_1,...,(T*u-b)_r ).             (2)

Let kappa in R and let c in R^* be a prescribed unit. Suppose a row lambda in R^(1 by r) is given such that, modulo H,

    lambda*b=c*kappa.                                (3)

Write a_i=(lambda*T)_i. Suppose EXPLICIT witnesses are given for

    a_i^(e_i) in H, e_i>=1, 1<=i<=a.                 (4)

Set e=1+sum_i(e_i-1). If there are no columns, take e=1. These are exact ideal-membership hypotheses, not statements at points or about tangent spaces.

**Theorem 7 (nilpotent separator -> literal saturation).** Under (3)-(4),

    kappa^e in I,
    (I:kappa^infinity)=(1).                          (5)

An explicit certificate can be constructed using only multiplication, addition, the supplied witnesses and powers of the prescribed unit c. No matrix minor, radical, closed point, fraction field or inverse of kappa is needed.

Proof. Work temporarily in (R/H)[u], keeping its full nonreduced structure. Put A(u)=sum_i a_i*u_i=lambda*T*u. Every monomial in A(u)^e has some a_i to power at least e_i, by the definition of e. Hence A(u)^e=0 exactly in this quotient. Let

    S_e=sum_(q=0)^(e-1) (c*kappa)^(e-1-q)*A(u)^q.

The difference-of-powers identity gives

    (c*kappa)^e
      =(c*kappa-A(u))*S_e+A(u)^e
      =-lambda*(T*u-b)*S_e                          (6)

modulo H. Divide only by the unit c^e to obtain (5). This proof is valid even when kappa is a zero divisor or nilpotent before localization.

For an explicit lift of (6) back to R[u], write lambda*b-c*kappa as its given H-combination. In the multinomial expansion of A(u)^e, assign each monomial to the first i for which its exponent is >=e_i, factor out a_i^(e_i), and substitute its supplied H-combination. This produces a finite H-combination for A(u)^e and for the error in (3). Formula (6) with these errors restored is the required literal polynomial certificate. QED.

A smaller e is permitted whenever a direct certificate for A(u)^e in H*R[u] is available. The displayed bound is sufficient, not asserted optimal. Neither the number of source rows nor the dimension d-1 bounds the required exponents; see 002 Theorem 5.

## 3. Nonlinear source-class version

Let g_1,...,g_N be the COMPLETE finite canonical source, tail and original mark remainders in the literal coefficient algebra of 001. Suppose explicit polynomials v_i and n are found such that

    c*kappa=sum_i v_i*g_i+n,
    n^e in (g_1,...,g_N), c in R^*.                 (7)

Then the same difference-of-powers identity gives the explicit conclusion

    kappa^e in (g_1,...,g_N).                        (8)

One may replace n^e membership by specified power witnesses for finitely many generators of an error ideal, with the same pigeonhole exponent. This is a finite nonlinear certificate, not a test of whether a linearized source class is nonzero.

If a genuine unit identity has already been proved modulo an explicitly nilpotent ideal, this construction lifts it. An arbitrary nonzero remainder modulo that ideal is insufficient. This distinction prevents a disguised radical or tangent-space proof.

## 4. Base-change-exact finite source complex

After kappa is inverted, (5) or (8) produces 1=sum_i A_i*g_i in the FULL literal ring. Let K be the Koszul complex on precisely these finitely many retained equations. Put v=sum_i A_i*e_i in its degree-one free module and define h(w)=v wedge w. The Leibniz rule gives

    d*h+h*d=id.                                      (9)

This is a specified chain contraction, not the claim that homology alone commutes with a nonflat base change. Tensoring (9) with any algebra preserves the identity term by term, including on nonreduced algebras. The Koszul differential used here is the standard one, as in Stacks Project tag 0621; equation (9) is checked directly from the supplied unit certificate.

The finite source SUPPORT is retained by the chosen original coefficient variables u and complete g_i. A polynomial certificate multiplier may have higher degree in u without adding any new source coefficient or discarding a source row. These are different notions of degree.

This small certificate complex is not an assertion that the whole marked deformation complex has been constructed or proved exact. Without (5)/(8), its H_0 is simply R/(g_i), whose vanishing is still the problem.

## 5. Exact consumers and missing producers

H10 consumer: take T to be the COMPLETE literal raw U1 matrix at the actual record, b=b_source, and H to retain all remaining source/corner/endpoint/normalization equations. A producer of lambda,c and (4) for every admissible record yields literal incidence emptiness with kappa invertible by Theorem 7. This permits nilpotent errors in lambda*T, instead of the stronger requirement lambda*T=0. It cannot omit a column, an endpoint or a moment mark. A coordinate-degree overestimate must already have been proved finite.

H9 consumer: use (7) for the complete canonical source/tail/image remainder ideal. The exact ideal equality in 001 transports (8) to the full original source incidence ideal. With correct radial coverage, a certificate for every actual record would supply H9_FULL_SOURCE.

Neither universal producer has been constructed in this packet. The explicit a_L^2 certificate in 002 applies only to its stated angular-growth/source-chart scope. General source fibres may have nonnilpotent error terms, or may lack a separator with unit source pairing. Replacing these missing hypotheses by an opaque 'nilpotent lifting principle' would hide the original gap, not solve it.

## Predictions frozen before execution

P8. For T=[epsilon], b=kappa and H=(epsilon^e), formula (6) will reproduce kappa^e exactly after H-reduction for several e, although at e=2 no exact dual row annihilating T can pair to a unit with b=1.
P9. With two defect coefficients a,b satisfying a^2=b^3=0, the exponent 4 kills (a*u+b*v)^4. Its cube remains 3*a*b^2*u*v^2, so exponent 3 does not suffice. The explicit difference-of-powers identity will give kappa^4 in (a^2,b^3,a*u+b*v-kappa).
P10. The unit-lift/geometric-series calculation will be verified as an exact polynomial identity modulo the specified power ideal, not by numerical evaluation or tangent approximation.
