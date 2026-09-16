# C0 independent review: source image, all caps, and the extractor

Reviewer: GPT-6 Astra Pro (C0). Source pins: R13 a6cede08440a6866ac2bd4dc5ed11027ed151336; R12-10 77955a81d1269d752611007f0d39abe10940103c. These reviews are candidates for controller registration, not Gate-F promotion. No producer's exploratory work was duplicated.

## 1. Native compiler and the first exact forbidden equation

The coefficient convolution and chart theorem in contract.md were implemented independently of the worker source-response blocks. The proof is coefficient multiplication and injectivity, not the 58 regression checks. The chart-Jacobian equivalence is used over C or a Q-algebra, so the integer H is a unit. The injectivity argument alone works more generally.

Positive control: P=x+y^2, Q=y+P^3. With g2=v-u^3 and g1=u-(v-u^3)^2, all FOUR inverse identities were checked separately. Both native Jacobian evaluators agree. Three charts, including a deck degree H=2 and a negative R, decode both polynomials exactly. Perturbing Q in four different monomials tests that nonconstant Jacobian coefficients are not dropped.

R13/06 NC3c control: F=t^2(z^2+1), G=t^3(z^3+3z/2), x=t^8+z*t^6, y=t^-1. Directly J_zt(F,G)=-3t^4. On inverse substitution,

    w=x*y^5-y^-3,
    P_r=w^2+y^-2, Q_r=w^3+(3/2)w*y^-2,
    J_xy(P_r,Q_r)=3.

Despite that constant Jacobian, P_r is not polynomial. Its x^0*y^-6 coefficient is exactly 1. This is an actual missing polynomial-image equation, not a claim that the source-Jacobian equation fails. The C0 decoder rejects both native images. Any P1/X1 compiler that accepts this record without its inverse-image marks fails the contract.

The equality-boundary control F=t*z+z^2 with x=t^2+zt, y=t^-1 decodes to x^2*y^2-x: lower terms CAN cancel a leading forbidden coefficient. Thus a universal argument may not replace a strict angular-growth bound by a weak one. Rational non-Laurent inputs and wrong deck-exponent residues are separately rejected.

No actual R14 reduced compiler was returned at the executable checkpoint. The preceding is a validator/reference interface, not an audit claim about nonexistent producer code and not universal terminal-record coverage.

## 2. R12-10/005 Theorems 9 and 10: full quotient, not just a block

REVIEWED-CANDIDATE at the following exact supplied scope: a finite canonical consumer, explicit B'I+BJ=1, unit lc(B), the stated triangular recurrence and a justified stopping bound. Universal identification of that consumer with all original counterexamples is NOT supplied by this review.

For an arbitrary corrected row e, define u=rem_B(Ie), r=rem_B(B'u), q=(e-r)/B. The Bezout identity gives e=Bq+rem_B(B'u) and recovers u from e. This is a coefficient-coordinate isomorphism in a finite window, using only unit-leading division. If deg e<=K, impose every coefficient of Bq+rem_B(B'u) above K as an equation. Replacing those equations by a convenient uncoupled q/u cap is not authorized.

The formal-unit argument for g(z)=C0(1/z)^(theta/d) proves the finite Toeplitz identities by taking positive/nonnegative polynomial parts. Truncated multiplication with the negative exponent gives the inverse matrix. All entries are finite rational polynomials in the coefficient parameters; no eigenvalue or minor is inverted. Symbolic-theta regressions for d=2,...,6 check the implementation, not the universal proof.

After that coordinate change, the row is (k-theta_j)*a_jk+phi_jk=0. For each NONZERO RATIONAL k-theta_j, the elementary graph identity is

    A[W,a]/(c*a+phi(W), f_i(W,a))
       ~= A[W]/(f_i(W,-phi(W)/c)), c in Q*.

Both maps are explicit substitution; their composites are identity modulo the defining graph equation. Crucially phi is independent of the current response variables, by the supplied triangular recurrence. Apply the SAME substitution to ALL f_i: inverse-image, endpoint, deck, source, pair-tail, cap, coefficient-zero and every nonlinear later equation. This proves Theorem 10's quotient isomorphism at the finite-consumer interface, including base change and nilpotents. It does not construct that interface from an arbitrary P,Q and does not make the remaining quotient zero.

The resonant a, its scalar equation phi=0, each constant u_j(0), every high quotient mode q_j and every transformed mark remain. The number of resonance labels is not an incidence dimension/tractability bound.

### Explicit arithmetic guard for reuse

Solving theta_j=d(S-j)/M=k gives j=S-r*M/g, k=r*d/g, g=gcd(M,d). Retain BOTH 1<=k<=d-1 and 1<=j<=N_delta. Thus before the stopping intersection the safe bound is

    1<=r<=min(g-1, floor((S-1)/(M/g))).

In the actual contact range 1<m<n with coprime m,n, S<M, so the additional g-1 bound is automatic and the printed list is correct. Outside that range it is not: M=2,S=3,d=4 would otherwise include k=4. This is a repaired export signature, not a counterexample to the intended contact theorem. Likewise theta=k+epsilon is a valid control for the Toeplitz identity, but is outside Theorem 10's FIXED rational theta unit-elimination scope; it cannot be treated as rational resonance elimination.

## 3. R13/07 NC4 and NC5: scoped independent review

NC4 is REVIEWED-CANDIDATE over C. If J(A,B)=cA and J(B,R)=k!=0 with R rational, let delta=J(B,-)/k. Then delta(A)=-(c/k)A. Algebraic independence makes L=C(x,y) finite separable over C(B)(R). Uniqueness of derivation extension gives

    (d/dR)log Norm(A) = -[L:C(B)(R)]*c/k.

A nonzero rational function of R over C(B) has logarithmic derivative with zero constant term at infinity. The nonzero constant on the right is impossible. No polynomial mate for B can escape this rational-mate prohibition.

NC5 is REVIEWED-CANDIDATE at its stated repeated-factor hypothesis. At a generic smooth point of f=0, write A=a(s)t^k+..., B=b(s)t+..., k>=2. The leading coefficient of J(A,B)=cA makes a_s*b-k*a*b_s nonzero. Hence theta=b^k/a is nonconstant, and therefore transcendental over C in the divisor function field. Equal-valuation monomials in U=A,V=B/A differ by powers of U^(k-1)V^k, whose residue is theta. Their nonzero Laurent coefficient polynomial cannot cancel. Therefore valuation of F(U,V) is its minimum monomial weight k*i-(k-1)*j. Regular F cannot contain a pure positive power of V; F(0,V) is constant. For two regular F,G in C[U,V], the Jacobian in U,V vanishes on U=0, so it cannot be nonzero constant. Chain rule proves the claimed no-Keller-pair result IN C[x,y] intersect C[A,B/A].

The explicit j=2,d=1 involution from R13/07 was independently checked, including both rational inverse compositions and its nonpolynomial coordinate. This is a negative control, not a JC2 counterexample.

## 4. What the actual extractor supplies, and what it does not

R12-10/012 defines A=X^rY^s F(X^hY^rho) and B=XY f(X^hY^rho). Substitution and product differentiation reconstruct J(A,B)=(C/h)A at the displayed H6 ODE hypotheses. Its endpoint arithmetic supplies a smaller face scale at the supplied upstream arithmetic scope.

It does NOT supply P,Q in C[A,B/A], identify A,B as their leading pair, or construct a legal new complete Keller state. Its section 5 explicitly leaves that transformation open. Thus NC5 cannot be applied to arbitrary lower-term completions by assuming the very membership it obstructs. P1 must retain native lower coefficients; P2 must supply original-source global information. The no-go is not a fresh proof route.

## 5. Consequences and remaining work

Closed at scoped review level: full finite-consumer cap/mark transport; NC4/NC5; explicit rejection of the named rational contact; R13 degree-one inverse consumer (contract.md). Bounded checks: 58/58 only. No universal A1/A3/A4 coverage constructor, H9/H10 exclusion, original-field globalization or plane counterexample was produced.

Next producer interface: return the complete original-image coefficient list, exact surviving q/constant/resonance variables, all inequations, and the forward/backward maps. An empty restricted ansatz is not a theorem about omitted records; an exact reconstructed collision needs no universal ansatz coverage.
