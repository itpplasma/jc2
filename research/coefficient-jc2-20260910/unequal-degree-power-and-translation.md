# Unequal-degree power certificates and the translated-top obstruction

10 September 2026. Native follow-through after the user-directed HC4-to-JC2 transfer. Source input: the equal-degree binary Wronskian theorem pinned at hc4@a6e5159ca69d3de8ee281bf4c29314b38abfd845. New deductions below are author proofs, with supporting symbolic replay; independent review pending. No arbitrary-degree inverse-residual certificate is claimed.

## 1. A universal unequal-degree certificate theorem

Let A=sum_(i=0)^m a_i x^i y^(m-i) and B=sum_(j=0)^n b_j x^j y^(n-j) be universal binary forms over Q, m,n>=1. Put

    g=gcd(m,n), r=n/g, s=m/g, ell=lcm(m,n)=mr=ns,
    U=A^r, V=B^s.

Assume ell>=2. In the ORIGINAL ring R=Q[a_0,...,a_m,b_0,...,b_n], let J_(m,n) be the ideal of every coefficient of {A,B}, and let N_(m,n) be the ideal of all two-by-two coefficient minors of the equal-degree pair U,V. Then

    N_(m,n)^(ell-1) is contained in J_(m,n).              (1.1)

There is no parameter localization, restriction on coefficient strata, or passage to the reduced quotient. In particular this is valid after specialization to any Q-algebra, including rings with nilpotents.

Proof. The derivation rule gives the exact polynomial identity

    {A^r,B^s}=rs A^(r-1)B^(s-1){A,B}.                   (1.2)

Thus every coefficient of the left side is a polynomial combination of the coefficients of {A,B}. Apply the imported equal-degree Wronskian theorem, of degree ell, to two universal forms U,V and then substitute their coefficient polynomials from A^r,B^s. Its minor ideal power lies in the coefficient ideal of {U,V}, which by (1.2) lies in J_(m,n). This proves (1.1).

The original-generator certificate is explicit. If C=sum c_nu x^nu is rs A^(r-1)B^(s-1), then [x^alpha]{U,V}=sum_beta c_(alpha-beta)[x^beta]{A,B}. Substitute this convolution into each rational equal-degree certificate. The source theorem gives a terminating homogeneous rational linear-algebra procedure for those certificates; no successful ideal-membership search is assumed here. The exponent ell-1 is sufficient, not asserted minimal.

If m=n=d, this is exactly the imported theorem. If ell=1, both forms are linear and their only coefficient minor is their constant bracket, so the separate inclusion is N_(1,1)=J_(1,1); a zeroth ideal power is not used.

## 2. What it says on actual leading forms

For an actual plane Keller pair with component degrees m,n and m+n>2, the highest homogeneous Jacobian equation is {P_m,Q_n}=0. Consequently the powered coefficient rows P_m^(n/g), Q_n^(m/g) are proportional at complex points.

This common-power conclusion can also be checked directly: Euler's formula and {A,B}=0 imply d(A^n/B^m)=0 in C(x,y), hence A^n=c B^m. Unique factorization then gives A=a H^(m/g), B=b H^(n/g), with H homogeneous of degree g. If H is itself a proper power, extract that power to obtain a primitive H; the resulting exponents need not remain coprime. No polynomial inverse has been used.

If n divides m, then P_m is a scalar power of Q_n. The ACTUAL polynomial target shear

    (P,Q) -> (P-alpha Q^(m/n),Q)

lowers the degree of P and preserves the Jacobian and polynomial inverse transport. If neither degree divides the other, proportionality of powers does not supply a polynomial shear. Taking a root of Q or dividing by it is not an allowed polynomial coordinate operation. Section 1 does not establish degree divisibility or a well-founded reduction for this branch.

## 3. Translation of highest layers is not mixed-layer propagation

This correction was already recorded on the pinned HC4 main; it is not presented as a new discovery of this note. Let d=max(deg P,deg Q), det DF=c in C*, and

    F_z(X)=DF(z)^(-1)(F(z+X)-F(z)).

Its degree-d homogeneous part is exactly

    (F_z)_d(X)=DF(z)^(-1)F_d(X).                         (3.1)

Translation leaves a polynomial's highest homogeneous part unchanged. The left matrix is constant in X. If v_i,v_j are two coefficient columns of F_d, then

    det(DF(z)^(-1)v_i,DF(z)^(-1)v_j)=c^(-1)det(v_i,v_j). (3.2)

Likewise the bracket of the two degree-d components scales by c^(-1). For c=1 every such minor and bracket is literally independent of z. Coefficient extraction from translated top-power identities therefore yields only consequences of the original top ideal; it does not manufacture the mixed homogeneous equations.

After unequal-degree normalization, a general target matrix may make both apparent degrees equal to the maximum again. One must retain the actual chosen unequal-degree pair rather than assign its two old degree labels to two new components.

The single-representative translation theorem remains valid: it translates the FULL map and the inverse jet, not just the highest layer. Those are distinct constructions. The earlier suggested bridge between them was missing a mathematical step.

Nor can the equal-degree theorem be applied independently to lower layers as though their bracket vanished. The actual automorphism

    P=x+y^2, Q=y+(x+y^2)^2

has {P_2,Q_2}={y^2,x^2}=-4xy, despite {P,Q}=1. The other degree-two Jacobian contributions cancel it. Discarding them would reject an invertible map.

## 4. Exact all-degree control against a top-only radical argument

For each d>=4 consider the normalized POLYNOMIAL pair

    F_d=(x+y^(d-1), y+y^2+y^d).                          (4.1)

Its highest forms are y^(d-1),y^d. Their bracket and all powered coefficient minors vanish exactly. Nevertheless the first-tail representative is

    r_d=-[(-1)^d Catalan_d+d+2] != 0.                    (4.2)

To verify this for every d, the second component of the formal inverse is the inverse of q(t)=t+t^2+t^d. Formal Lagrange coefficient extraction gives

    [Y^(d+1)]q^(-1)(Y)
      =[t^d](1+t+t^(d-1))^(-(d+1))/(d+1)
      =(-1)^d binom(2d,d)/(d+1)+(d+2).

Only zero or one occurrence of t^(d-1) contributes for d>=4. The first omitted cutoff residual has the negative of this inverse coefficient, proving (4.2). Catalan_d>d+2 for d>=4, by its elementary positive recurrence, so the coefficient is nonzero. At d=4 it is -20.

Crucial scope: (4.1) is NOT a Keller pair. Its Jacobian is 1+2y+d y^(d-1). It proves only that no consequence of the tested highest-layer ideal, even its full radical or all the powers from (1.1), can imply the desired residual nilpotence. The remaining lower Jacobian equations are indispensable. It does not refute nilpotence in the FULL ideal I_d.

## 5. Continuation and evidence

The next note, mixed-layers-and-rational-slice.md, uses the actual next homogeneous Jacobian equations and follows their fractional-power recurrence to its rational homogeneous endpoint. It does not repeat the false translation inference.

The accompanying check_mixed_degree.py checks the full Pluecker power cutoff for d=2,3,4, the sign convention for every Wronskian coefficient at those degrees, (1.2) on specified unequal-degree examples, (3.1)-(3.2), the actual automorphism control, and (4.2) for d=4,...,8. These finite tests support identities; Sections 1-4 are the all-degree arguments. They are not independent verification of the imported Grassmannian theorem or a proof of JC2.

Provenance. The equal-degree input is the transferred HC4 theorem; its Grassmannian/Hilbert-series input is Yasuo Teranishi, The Hilbert series of rings of matrix concomitants, Nagoya Math. J. 111 (1988), 143-156, Section 6, DOI 10.1017/S0027763000001057. This run inspected the publisher PDF's parsed text; attempted PDF screenshots were not returned successfully. The bracket chain rule and power substitution are independently derived here. Highest-layer proportionality and fractional powers belong to the existing Jacobian/approximate-root tradition; no novelty claim is made. All copying within this same-owner transfer is explicitly user-authorized; no external code or proof prose is copied.
