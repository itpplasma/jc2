# Approximate-root recurrence with all Magnus parameters

Status: independently derived algebraic identities and bounded exact checks; author proof, not independently reviewed. This is a coefficient eliminator, not an unrestricted JC2 theorem or a nilpotence certificate.

## Provenance and scope

Primary source: Valeria Ramírez and Christian Valqui, *The Groebner basis and solution set of a polynomial system related to the Jacobian Conjecture*, arXiv:2506.05697v1 (6 June 2025), https://arxiv.org/html/2506.05697v1. Section 1 displays the general system and attributes the counterexample equivalence to Guccione–Guccione–Valqui, arXiv:1406.0886, Theorem 1.9. The present note does not independently audit that upstream equivalence. Sections 1–2 explicitly specialize the computation to n=3, m>3 with 3 not dividing m, all nu_i=0 for i>0, D=C[y], and F_-2=y. The general counterexample statement also imposes total-degree conditions gr(C)=1 and gr(F)=2-n; a bare solution of the tail equations is not automatically a counterexample without those conditions.

The formulas and checker below were derived independently by differentiating a generating function and using a separate binomial-expansion oracle. No external code or prose was imported. The source's introductory expansion prints 4 C_-4 where direct cubing gives 3 C_-4; Section 2 prints the correct coefficient 3. Other introductory terms also differ from direct expansion. Use the derived recurrence rather than that introductory display.

## General recurrence

Let D be any commutative Q-algebra, allowing nilpotents. Given

    P=x^n + sum_(j=2)^n p_j x^(n-j),
    B(t)=1 + sum_(j=2)^n p_j t^j,

there is a unique formal root C=x B(x^-1)^(1/n) with leading term x and zero constant coefficient. For rational alpha define h_k(alpha)=[t^k]B(t)^alpha, with h_0=1 and h_k=0 for k<0. These coefficients are polynomials in the p_j over Q. The complete recurrence is

    k h_k(alpha) = sum_(j=2)^min(n,k) ((alpha+1)j-k) p_j h_(k-j)(alpha).

Proof: H=B^alpha satisfies BH'=alpha B'H. The coefficient of t^(k-1) on the left is k h_k + sum_j p_j(k-j)h_(k-j); on the right it is alpha sum_j j p_j h_(k-j). Rearranging proves the formula. Only the nonzero rational integer k is divided out. Formal binomial expansion proves existence, and coefficient induction proves uniqueness. Consequently C_-ell=h_(ell+1)(1/n). No root of a coefficient parameter or localization of D is used.

For integers m,n and constants nu_i with nu_0=1 set

    S = sum_(i=0)^(m+n-2) nu_i C^(m-i).

Its x^-k coefficient is

    T_k = sum_(i=0)^(m+n-2) nu_i h_(m-i+k)((m-i)/n).

Negative indices mean zero. This formula includes negative exponents m-i. It follows immediately from C^q=x^q B(x^-1)^(q/n).

The conditions that Q=S+F be polynomial, with F starting at x^(1-n) and coefficient f there, are exactly

    T_k=0 (1<=k<=n-2),     T_(n-1)+f=0.

Indeed these are the only negative coefficients where F is prescribed; once they hold, choose all remaining coefficients of F to cancel the remaining negative part of S, and let Q be the polynomial part of S. This equivalence concerns polynomiality and the prescribed leading tail, not any additional total-degree bounds. The source uses f=y.

For the source's finite system, the equations (C^n)_-k=0 for 1<=k<=m-1 successively eliminate C_-(n),...,C_-(m+n-2), each with coefficient n. The retained first n-1 Laurent coefficients determine p_2,...,p_n triangularly. Thus the displayed T_k are the exact remaining equations after that elimination.

## Cubic specialization and restriction

Write p_2=3a,p_3=3b. Then

    k h_k(alpha)=3a(2alpha+2-k)h_(k-2)+3b(3alpha+3-k)h_(k-3).

The first seven Laurent coefficients are

    a, b, -a^2, -2ab, 5a^3/3-b^2, 5a^2b, -10a^4/3+5ab^2.

When all lower nu_i vanish, the two tails are h_(m+1)(m/3)=0 and h_(m+2)(m/3)=-y. For m=4 they are 4ab and 2b^2-4a^3/3; for m=5 they are 5b^2-5a^3/3 and -5a^2b.

This restricted branch has no solutions a,b in C[y] when m>3 and 3 does not divide m. Here is a direct pointwise argument. The first tail is a nonzero polynomial weighted homogeneous of weight m+1 with weights 2,3: every monomial coefficient in the binomial formula is nonzero because m/3 is not integral, and m+1>=5 is representable as 2i+3j. Any such polynomial factors over C into coordinate factors and factors a^3-lambda b^2 with lambda nonzero. Since C[y] is a domain, a solution lies on one such component. On a noncoordinate component, unique factorization yields a=u H^2,b=v H^3 with nonzero constants u,v and H in C[y]. The second tail is then a constant times H^(m+2), which cannot equal -y. On a coordinate component, if a=0 the second tail is either zero or a constant times b^((m+2)/3); if b=0 it is zero or a constant times a^((m+2)/2). Any surviving exponent is greater than one, giving the same contradiction. This argument does not discard scheme nilpotents to assert ideal membership; it is only an exclusion of complex polynomial points in the stated branch.

Already at m=4, retaining all nu_i changes the equations to

    4ab + 2 nu_2 b + nu_3 a + nu_5 = 0,
    2b^2 - 4a^3/3 - nu_2 a^2 + nu_3 b + y = 0.

The first equation no longer imposes the original weighted cone in (a,b). Lower parameters cannot be silently set to zero.

The full universal parameter ring nevertheless retains an exact grading: assign weight j to p_j and weight i to nu_i (with nu_0=1). Then h_l(alpha) has weight l and each T_k has weight m+k. Assign f, or y in the final equation, weight m+n-1. Every tail equation is homogeneous. This follows directly by induction in the recurrence, or by scaling t. The grading can organize homogeneous coefficient-certificate searches while retaining every nu_i. It does not recover a fixed weighted cone in the two variables a,b after specializing nonzero nu_i to complex constants, and supplies no incompatibility theorem by itself.

## Adapter to the native representative and its first gap

The recurrence works over arbitrary Q-algebras once the monic depressed polynomial is supplied. Therefore it is suitable for tracked polynomial elimination in a coefficient presentation. It does not itself produce r_d^N in I_d.

For a pointwise route to r_d in radical(I_d), one needs an exhaustive passage from every relevant complex Keller map to approximate-root data, retaining all n,m,nu and the total-degree conditions, followed by an all-parameter incompatibility or polynomial degree-reduction theorem. The source's n=3 and nu_i=0 restriction does not provide such coverage. The exact next missing implication is that the surviving general tail equations, together with the necessary degree bounds, force the required polynomial descent or exclude counterexample data. The recurrence proves elimination, not that implication. A scheme-level cofactor compiler would additionally need tracked normalization and descent; generic coefficient localization is not silently permitted.

## Executed evidence

Run `sage -python check.py`. The checker compares the recurrence with an independent finite generalized-binomial expansion. Cubic coverage: coefficients 0..24 for alpha=1/3,2/3,-1/3 and alpha=m/3 for 4<=m<=20 (500 checks). General controls: n=4,5 with independent p_2,...,p_n, coefficients 0..18, and alpha=1/n,-1/n,(n+1)/n (114 checks). Evidence JSON records the checker digest and outcome. These are bounded identity controls, not an all-degree obstruction proof or an independent mathematical review.
