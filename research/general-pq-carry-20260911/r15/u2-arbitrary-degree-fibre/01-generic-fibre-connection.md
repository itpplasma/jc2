# The arbitrary-degree original-fibre connection

Status: AUTHOR-PROOF, independent review pending. No terminal degree-one claim.

Let f(Y)=P(x,Y)-p=sum_{i=0}^d a_i(x)Y^i-p, a_d!=0, K=C(p), F=K(x), and L=F[y]/(f). P-p is irreducible over C[x,p,Y] (its quotient is C[x,Y]) and remains irreducible after localization, so [L:F]=d. Characteristic zero gives separability. All derivatives below fix p.

## 1. Companion formula without assuming a constant leading coefficient

Use column coordinates in the basis (1,y,...,y^(d-1)). Let T be multiplication by y:

    T e_j=e_(j+1) (0<=j<d-1),
    T e_(d-1)=(p-a_0)/a_d e_0-sum_{i=1}^{d-1}(a_i/a_d)e_i.

Let E e_0=0 and E e_j=j e_(j-1). E differentiates the unique degree<d representative; it is NOT asserted to be a derivation of the quotient algebra. Put

    M=f_Y(T), N=-f_x(T)E, eta=M^(-1)e_0.

For the unique representative Q=sum v_j(x,p)y^j, v in F^d, the literal generic-fibre derivative is

    nabla_x v=v'+M^(-1)N v,
    M v'+N v=-kappa e_0.                                  (1)

Proof: differentiating f(y)=0 gives y'=-f_x(y)/f_Y(y). Substituting into the derivative of the representative gives (1), which is exactly dQ=-kappa dx/P_y. This operation differentiates the actual original-field element, not an auxiliary radical. The unit source is retained.

Equivalently, the j-th columns of M and N are respectively the remainder vectors of f_Y Y^j and -j f_x Y^(j-1) modulo f. This is an independent direct-polynomial oracle for the companion formula.

All coefficients before inversion belong to C[p,x,a_d^(-1)]. No inverse discriminant or a_d is thereby licensed in the original polynomial source ring.

## 2. Original polynomial lattice

If a_d is a nonzero constant, divide f by it to obtain a monic relation. Division in C[p,x][Y] then gives v_j in C[p,x] for every actual Q in C[x,y]. Conversely such a vector evaluates to an actual polynomial after p=P. Thus this is an exact original-ring lattice, not merely a rational representation.

If a_d is nonconstant, the same calculation gives v_j in C[p,x,a_d^(-1)] only. Membership in that larger ring is necessary, not sufficient, for original polynomiality; cancellations after substituting p=P must be proved. One may not simply discard its a_d denominators.

A generic linear source change can make the leading coefficient constant at y-degree equal to the TOTAL degree of P: choose a direction where its top homogeneous part is nonzero. This does not preserve a previously minimal y-degree, nor preserve y-degree three for a polynomial with larger total degree.

## 3. Trace-dual basis and exact moments

For i=0,...,d-1 define

    b_i(y)=a_d y^(d-1-i)+a_(d-1)y^(d-2-i)+...+a_(i+1),
    theta_i=b_i(y)/f_Y(y).

Then Tr_{L/F}(y^j theta_i)=delta_ij for 0<=i,j<d. To prove this, use Lagrange interpolation on the separable roots y_l of f, or divide Y^j b_i by f and read the coefficient of Y^(d-1). In particular

    sum_l y_l^j/f_Y(y_l)=0 (0<=j<d-1),
    sum_l y_l^(d-1)/f_Y(y_l)=1/a_d.                        (2)

The trace-pairing is nondegenerate, so these are the full dual basis, including all lower coefficient terms.

Uniqueness of derivation extension in a separable algebraic field gives

    (Tr Q^m)'=-m*kappa Tr(Q^(m-1)/f_Y),   m>=1.            (3)

For d>1, Tr(Q)'=0. In the monic original lattice, Tr(Q) consequently belongs to C[p]. Higher moments retain Q^(m-1), and (2) only simplifies it AFTER its full reduction modulo f. Replacing every right side by zero is false.

## 4. Exact discriminant and inverse different

With Delta=disc_Y(f),

    det M=Norm(f_Y)=(-1)^(d(d-1)/2) a_d^(2-d) Delta,       (4)
    eta=adj(M)e_0/det M.

Indeed f_Y(y_l)=a_d product_{j!=l}(y_l-y_j); multiplying and comparing with the definition of Delta proves (4).

On the monic localized order B=K[x,a_d^(-1)][y], its trace-dual fractional module is (1/g_Y)B for g=f/a_d, equivalently (1/f_Y)B because a_d is a unit there. The displayed dual basis proves this directly. When B is the smooth affine generic-fibre ring on this open set, it is normal, and this is the inverse different of that finite extension. At omitted zeros of a_d no such monogenic-order identification has been asserted.

The different is the different of the x-PROJECTION. It is not the different of the Keller extension C(P,Q) subset C(x,y).

## 5. Calibration contract

Predicted patterns: companion and direct-remainder columns agree identically for d=3,4; the determinant equals (4); every theta_i has Kronecker trace pairing; original polynomial shears solve (1) in arbitrary rank. Any failed identity is a falsifier of the formulas. A finite run calibrates these symbolic proofs and cannot establish a universal polynomial-solution obstruction.
