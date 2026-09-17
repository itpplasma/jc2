# Two falsifiable proof targets after normalization audit

17 September 2026. Predictions before the new exact checker. Status: OPEN at registration; no novelty claim.

## Global primitive descent in the Kaliman frame

Candidate: let A=C[x,y], K=C(x,y), P nonconstant and P-c irreducible for every c in C. Put delta=J(P,-). Then

    {q in K: delta(q) in A}=A+C(P).

This is a rational-to-polynomial primitive theorem modulo fibre constants, not an inverse theorem and not a statement that every formal primitive is rational. Proposed proof: a denominator prime f of a rational q with polynomial delta(q) must satisfy f|delta(f); on f=0 this forces P constant. Thus f is one of the irreducible P-c. In the localization at such a fibre, its leading polar coefficient is a rational function on that curve annihilated by the nonzero induced derivation, hence a complex constant. Subtract that constant/(P-c)^m, reducing the finite pole order. Track all fibres separately. No normality or conductor-unit inference is needed.

Predicted corollary: A/delta(A) is torsion-free over C[P]. In particular a rational mate can be corrected to a polynomial mate in this frame. A general polynomial mate is NOT thereby shown invertible. The RNS-to-all-irreducible-fibres compatibility remains OPEN.

Falsifiers: a rational function with polynomial delta-image whose pole is on a nonvertical prime; a nonconstant residue-field constant under the induced nonzero curve derivation; an irreducible-fibre example for which scalar polar removal fails. Test P=x+y^d and a non-coordinate all-irreducible pencil, not just the identity. Test the reducible-fibre rational control P=x+x^(e+1)y, q=1/(e*x^e): its non-diagonal polar coefficients must prevent removal, displaying the essential hypothesis.

This differs from the old failed shape: all affine prime denominators are tracked in the original field, and irreducibility is a new explicit global premise. It must not be silently added to RNS.

## Recover the native staircase without a frozen approximate root

Candidate: if deg_x P=ru, deg_x Q=su, top coefficients a(y)^r and beta*a(y)^s, gcd(r,s)=1, r,s>1, and J(P,Q) is constant, then

    a^(r-i)|p_i (1<=i<r), a^(s-j)|q_j (1<=j<s).

Proposed proof at y=alpha of multiplicity m: take the largest native Newton slope theta=max((rm-ord p_i)/i,(sm-ord q_j)/j). If theta>m, the signed initial forms at weight (-theta,1) are both divisible by x. Their possible initial Jacobian weight has three cases: positive is incompatible with a nonzero constant; zero would require an x-divisible polynomial to be a nonzero constant; negative forces commuting initials, and Euler/UFD gives r,s powers. Every initial x exponent is greater than r(u-1) or s(u-1), so their common polynomial root must be divisible by x^u and is a monomial, contradicting the mixed face. For zero constant bracket, the same leading-form commutation applies directly. This retains both components and all native rows.

Falsifiers: noncoprime r,s, zero coefficients, theta at its boundary, and J=0 compositions. The sharp family P=(x^u*a+x^(u-1))^r,Q=(x^u*a+x^(u-1))^s should attain every staircase exponent. Its J=0 is retained, so the staircase is necessary but not a nonzero-endpoint contradiction.

The staircase does not assert h_i polynomial for h=p^(1/r). In particular the first coupled numerator, not independent valuations, still controls h_2. The checker must include a full polynomial J=0 composition with h_2 having a pole, not call the staircase a polynomial root construction.

OPEN
