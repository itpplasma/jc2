# Negative-end reciprocal obstruction and prime-depth exclusion

Date: 2026-09-16. Status: AUTHOR-PROOF, independent review pending.
Scope: B_2, with arbitrary positive support, arbitrary finite negative support and unrestricted mate degree. This does NOT prove the requested positive-end JD or unrestricted JC2. No historical-priority claim is made.

Put T=w(w-1), B_2=C[q,w,r]/(q^2r-T), and {q,w}=q^2. In the faithful localization a homogeneous term is q^i f_i(w). It belongs to B_2 exactly when T^max(0,ceil(-i/2)) divides f_i. A hypothetical bracket-one pair has genuinely positive and negative weights in both coordinates, by X1 Theorem W (main, r15/x1-poisson-counterexample/05-unbounded-theorem-or-counterexample.md). We use the theorem with its actual regularity hypotheses.

## 1. The leading coefficient forces an exact algebraic differential

THEOREM N. Let F=sum_{i=-a}^b q^i f_i(w) in B_2, a>=1, D=f_{-a}!=0. If an actual G in B_2 satisfies {F,G}=kappa!=0, then the differential

    dw/zeta,  zeta^a=D(w),

is exact in the algebraic function field L=C(w,zeta), for any chosen root zeta. This is a necessary condition on the entire polynomial pair, not an assumption of rational or polynomial descent.

PROOF. Introduce an independent formal parameter t and solve F(q,w)=t^{-a} in the form

    q=t*zeta*h(t,w),  h(0,w)=1.

The cleared equation is

    h^{-a}+sum_{i>-a} t^{a+i} zeta^i h^i f_i=1.

It belongs to L[[t,h-1]], and its derivative with respect to h at (t,h)=(0,1) is -a. The formal implicit recursion therefore gives a unique h in L[[t]]. All divisions are in the specified algebraic field; no assertion that h is polynomial is made.

Because G is a finite Laurent polynomial in q with coefficients in C[w], its substitution is an actual element of L((t)), bounded below:

    Ghat(t,w)=sum_j c_j(w)t^j,  c_j in L.

Differentiate while holding t, equivalently F, fixed. The exact full bracket, not just an extreme row, gives

    partial_w Ghat = kappa/(q^2 F_q)
                   =-(kappa/(a*zeta))*t^{a-1}+O(t^a).       (N1)

Indeed F_q=-aD q^{-a-1}(1+O(q)), D=zeta^a, and q=t*zeta(1+O(t)). Thus c_j'=0 for j<a-1 and

    c_{a-1}'=-kappa/(a*zeta).

Multiplying c_{a-1} by -a/kappa gives the required primitive in L. This coefficient exists in L because it was extracted from the SAME global finite G. This proves N. QED.

## 2. Rational reciprocal lemma: both roots matter

LEMMA R. If a nonzero polynomial R in C[w] has at least two distinct roots, 1/R has no rational primitive in C(w).

PROOF. A simple root already gives a nonzero residue. Otherwise write the distinct roots with multiplicities m_1,...,m_s>=2, s>=2, and M=sum m_i. If H'=1/R, H has precisely a pole of order m_i-1 at each finite root, and no other finite pole. At infinity H has a finite limit H_inf and H-H_inf has a zero of order M-1, by integrating the nonzero leading term of w^{-M}. But the rational map H has degree equal to the total finite pole order M-s. A nonconstant rational function cannot have a zero of order greater than its degree. Since M-1>M-s, this is impossible. QED.

The two-root condition cannot be omitted: for R=w^m, m>=2, a rational primitive is w^{1-m}/(1-m).

COROLLARY N1. If the negative-leading coefficient of F is D=alpha*R^a, alpha!=0, then F has no polynomial Poisson mate. In fact the same formal obstruction excludes any mate in C[q,q^{-1},w].

Choose a complex a-th root of alpha. The field L is now C(w), zeta is a scalar multiple of R, and Theorem N contradicts Lemma R. B_2 regularity forces R(0)=R(1)=0 because T divides D. Arbitrary intervening and positive rows remain present in N1.

## 3. Coprime negative depths are impossible

THEOREM C. Let -a,-c be the actual minimum weights of a bracket-one pair. Then

    gcd(a,c)>1.                                             (C)

PROOF. The unique lowest possible bracket row has weight 1-a-c<0. Its vanishing says

    -a D E'+c D' E=0,

where D=f_{-a}, E=g_{-c}. If g=gcd(a,c), unique factorization gives

    D=alpha R^{a/g},  E=beta R^{c/g}.

These are statements about actual degrees; we do NOT divide a or c by g through a polynomial substitution. If g=1, N1 excludes F. QED.

## 4. An all-prime theorem by legal negative-end descent

THEOREM P. A coordinate F of a bracket-one pair cannot have negative depth a=1 or a prime. Consequently BOTH negative depths of every possible pair are composite integers >=4.

PROOF. For a=1, N1 applies directly. Let a=p be prime and suppose a mate exists. Its negative depth c is positive by Theorem W. Theorem C forces p|c. Write c=mp. The lowest common-power equation makes the lowest term of G a constant lambda times the lowest term of F^m. Therefore

    (F,G) -> (F,G-lambda F^m)

is a legal target polynomial automorphism and strictly raises minwt(G), equivalently strictly decreases the positive integer c. The bracket remains kappa. F is unchanged, including its depth p. If the new G has no negative weight, Theorem W gives a contradiction; otherwise C again forces its smaller depth to be divisible by p. Repetition is impossible in the positive integers. QED.

This result has NO bound on b=maxwt(F), maxwt(G), the degrees of the w-coefficients, or the mate's support. It is not a finite-support exclusion.

COROLLARY P1. There is no bracket-one pair whose two negative depths are both <=5. After removing equal bottom depths by a legal linear target subtraction, the first not-yet-excluded bottom depths are (4,6), up to exchanging coordinates. This is an obstruction, not an existence assertion.

## 5. Polynomial certificate for the remaining ramified case

The algebraic exactness in N has a useful fully polynomial necessary certificate. For the common-power notation of C, choose zeta^g=R. Any exact primitive of dw/zeta can be projected to its character under the cyclic group of L/C(w), giving A(w)/zeta with A in C(w). If the extension is smaller than g, use its actual cyclic group; zeta is still an eigenvector. If it is trivial no projection is needed. Differentiation gives

    g R A'-R' A=g R.                                      (N2)

A rational solution A is necessarily polynomial. A pole at a root of R of multiplicity m and with order k>0 would give a nonzero leading coefficient -gk-m in the left side, at an order strictly below the right side. A pole away from R is likewise impossible. Thus A has no finite poles.

Because R has the two roots 0,1, every solution of N2 satisfies:

1. Each root alpha of R, of multiplicity m, is a simple root of A.
2. No root of R has multiplicity m=g, and A'(alpha)=g/(g-m).
3. Any root of A not in R is simple with derivative A'=1.
4. If M=deg R and k=deg A, then k>=2 and M=gk.
5. At least one root of R has multiplicity >g.

For (1)-(2), compare the exact lowest power at alpha; m=g would cancel the required order and is impossible. Statement (3) follows by evaluating N2. Degree k=0 is impossible, and k=1 cannot accommodate both roots of R. With k>=2 the highest coefficient in N2 must cancel, forcing gk=M. If all root multiplicities were <g, M would be smaller than g times the number of distinct roots of R, which is at most gk, a contradiction. These are necessary restrictions, not JD.

## 6. Explicit surviving data: do NOT claim closure

For g=2, set

    R=T^3,  A=-2T(2w-1).

Then N2 holds exactly. Equivalently, with zeta^2=T^3, A/zeta is an algebraic primitive of dw/zeta. The root field is genuinely quadratic, so Lemma R does not apply.

The bottom terms

    F_{-4}=q^{-4}T^6,  G_{-6}=q^{-6}T^9

are regular elements of B_2, satisfy the common-power lowest row, and pass N2. Their mutual bracket is ZERO, not one. They are surviving endpoint data only; they do not solve the intervening rows or define a counterexample.

There is an even lower-degree asymmetric certificate R=w^3(w-1), A=2T, g=2, also satisfying N2. Thus endpoint regularity plus algebraic exactness alone cannot exclude even the first remaining (4,6) depths. The complete mixed-row obstruction is still needed.

## Evidence and status

verify_weighted_jung.py checks the ambient-surface Poisson formula against the faithful localization, the fixed-F sign, formal inversion coefficients and the leading differential, legal polynomial shears, rational one-root falsifiers, two-root residue controls, and surviving algebraic certificates. The symbolic arguments above, not finite parameter samples, prove the all-degree statements.

AUTHOR-PROOF only. No independent reviewer has promoted this packet. Positive-end JD remains OPEN, and the all-source terminal theorem remains OPEN.
