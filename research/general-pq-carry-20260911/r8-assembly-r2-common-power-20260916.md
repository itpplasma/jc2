# R8-7: the common-power part of R2, without a GGV import

Hypotheses: K has characteristic zero; l is a positive integer; L_l = K[x^(1/l), x^(-1/l), y]; the Jacobian bracket is [A,B] = A_x B_y - A_y B_x, with the derivations extended to fractional powers. A direction (rho,sigma) has rho != 0. All supports in this note are finite. When roots are discussed, scalars are extended to an algebraic closure. Status: **AUTHOR PROOF**, not independently reviewed. Base: main 5d318ba7f4a2e9122596464bc1573449ae78a9a3. This note proves the common-power implication, not the existence or classification of the regular corner to which it is applied.

## Lemma 1: the leading bracket test

Let v be maximal (rho,sigma)-weight, and let P,Q in L_l satisfy [P,Q]=kappa in K^*. Put a=v(P), b=v(Q), A=ell(P), B=ell(Q). Then:

1. If a+b-rho-sigma < 0, no such P,Q exist.
2. If a+b-rho-sigma > 0, then [A,B]=0.
3. At equality, one must retain [A,B]=kappa; no common-power conclusion follows.

Proof. Every term of P_x Q_y or P_y Q_x has weight at most a+b-rho-sigma. Its homogeneous component at that weight is [A,B]. A nonzero constant has weight zero. The three assertions follow by comparing homogeneous components. This works with negative Laurent exponents and without any convexity, polynomial-support or nonvanishing assumption on individual coefficients. QED.

The equality case is essential: P=x, Q=y is a Keller pair with independent faces. It cannot be subjected to assertion 2.

## Lemma 2: common powers in the native ring

Let A,B be nonzero homogeneous elements of L_l, of weights a=m delta and b=n delta, where delta != 0, m,n are positive coprime integers. If [A,B]=0, then there are R in L_l and lambda,mu in K^* such that

    A=lambda R^m,       B=mu R^n,       v(R)=delta.

In particular no extra ramification of x is needed for this conclusion.

Proof. Weighted Euler identities give

    rho x [A,B] = a A B_y - b A_y B.

Consequently the y-derivative of B^m/A^n is zero. The constants of partial_y on K(x^(1/l),y) are K(x^(1/l)): this follows either from the coprime numerator/denominator derivative identity in one variable y, or from partial fractions over an algebraic closure. Thus B^m/A^n is a rational function of u=x^(1/l). Its weight is zero, so (rho/l) u d/du of this function is zero. Characteristic zero and rho != 0 imply that it is a constant c in K^*.

Now L_l=K[u,u^(-1),y] is a UFD. For every nonunit irreducible pi, the identity B^m=c A^n gives m ord_pi(B)=n ord_pi(A). Coprimality gives ord_pi(A)=m e_pi and ord_pi(B)=n e_pi, with e_pi nonnegative. After removing these factors write A=a0 u^h product(pi^(m e_pi)) and B=b0 u^k product(pi^(n e_pi)). The units satisfy m k=n h, hence h=m h0 and k=n h0 for an integer h0. Take R=u^h0 product(pi^e_pi). This proves the factorizations and native-lattice assertion. Applying Euler to A=lambda R^m gives v(R)=a/m=delta (equivalently Euler(R)=delta R). QED.

If A,B belong to K[x,y], the same UFD proof in K[x,y] yields R in K[x,y]. Neither field algebraic closure nor choices of leading roots are needed for the common-power factorization itself.

## Corollary 3: exactly the common-power arrow consumed by R2

Suppose an actual Keller pair has a selected direction satisfying

    v(P)=m delta, v(Q)=n delta,
    delta != 0, gcd(m,n)=1, m,n>0,
    (m+n)delta > rho+sigma, rho != 0.

Then ell(P)=lambda R^m and ell(Q)=mu R^n in the native Laurent ring. The hypotheses are to be proved by the corner-selection argument, not inferred from the conclusion. This discharges the elementary common-power use of GGV Proposition 2.1(2b)/Remark 3.1; it does not discharge GGV Proposition 6.1's selection assertions.

## Corollary 4: binary root multiplicities and exact root translation

For rho>0, write z=x^(-sigma/rho)y and R=x^(delta/rho) r(z) over a common ramification extension. If deg r=b and its leading monomial in native coordinates is x^a y^b, then delta=rho a+sigma b. Every root of r of multiplicity M has multiplicities mM and nM in the binary polynomials for A and B. Multiplicity statements are exact, including M=0 and a root at zero.

For any root nu of r, the substitution

    x -> x,       y -> y+nu x^(sigma/rho)

is an invertible triangular automorphism of a sufficiently ramified Laurent ring, with Jacobian one and inverse obtained by replacing nu with -nu. It changes r(z) to r(z+nu). If nu has multiplicity M, the lowest y exponent of the translated R is M, and its endpoint is

    (a + (b-M) sigma/rho, M).

Proof. Substitute directly. The coefficient of z^M in r(z+nu) is nonzero by the definition of multiplicity, and all smaller coefficients vanish. Its x exponent is (delta-sigma M)/rho = a+(b-M)sigma/rho. QED.

This substitution need not preserve K[x,y]. Subsequent arguments must retain the inverse-image marking of that polynomial subring, as in direct-h6-marked-laurent-atlas; treating the translated finite Laurent support as an arbitrary polynomial chart is invalid.

## Controls and scope

A common power alone is never a contradiction: P=R^m, Q=R^n has zero Jacobian. The completion f+alpha*w, polynomial automorphisms, and near-Keller pairs cannot be excluded by this lemma without checking its precise hypotheses and the full Jacobian. Finite-row vanishing is not used anywhere. This proof places no restriction on the coprime exponents beyond those stated, no upper bound on l, and no restriction alpha=1 on a later chart.

The numerical gamma bounds, the existence of an eigenform, standardization by translation, the unique II.b regular corner, and the exceptional (4,12) classification are separate obligations. They are not contained in Lemmas 1-2 and are not silently promoted to PROVED HERE.
