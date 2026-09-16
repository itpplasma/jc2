# Explicit unbounded duals for genuinely mixed Hamiltonians

Status: AUTHOR-PROOF with exact replay. This is a family exclusion and a symbolic certificate producer, not a universal obstruction for all of B_n.

## Formula

Let n>=2, m,k>=1 be integers, and a in C be nonzero. Set

    F=a*r^m+q^k,
    D=k+n*m,
    rho=a*m*n*(-1/4)^m/k.

For every normal-form monomial define

    L(q^i*r^j*w^e)
      = [D divides i-n*j] * (-1/4)^j * 2^(-e)
        * rho^((i-n*j)/D).

All exponents of rho in this formula are integers. Negative exponents are legitimate SCALAR coefficients because rho!=0; no rational element outside B_n is accepted as F or G.

Then L(1)=1 and

    L({F,G})=0 for EVERY G in B_n.

There is no mate-degree cap, coefficient-support cap, finite sampling assumption, or generic-stratum qualification. Thus no such F has a bracket-one mate. Both strictly positive and strictly negative weights occur in F. The m=1 exclusion agrees with X1's affine-r theorem; m>=2 and the uniform functional are additional explicit certificate data.

## Exact quotient certificate

Use the finite-dimensional algebra

    A=C[z,z^-1]/(z^D-rho)

and the homomorphism

    q |-> z, w |-> 1/2, r |-> -1/(4*z^n).

It respects q^n*r=w(w-1). The Hamiltonian derivatives of F all vanish in A: {F,q} and {F,r} contain 2w-1, while

    {F,w}=q^(n-1)*(k*q^k-a*m*n*r^m)

vanishes by z^D=rho. Therefore the image of {F,G} is zero for every polynomial G, simply by the derivation rule. Take the constant coefficient in the unique representative of degree <D in z. This linear functional sends 1 to 1 and gives exactly the displayed monomial formula. This proves the all-support assertion without constructing approximate complex roots.

## Polynomial Poisson shear transport

For any h(q) in C[q], let

    sigma_h(q)=q,
    sigma_h(w)=w+q^n*h,
    sigma_h(r)=r+(2*w-1)*h+q^n*h^2.

Direct substitution preserves the relation and bracket; sigma_-h is the inverse. If F_h=sigma_h(F), then

    L_h(H)=L(sigma_-h(H))

is an explicit dual with L_h(1)=1 and L_h({F_h,G})=0 for all G. The substitution and normal-form reduction are finite polynomial operations for every input. This transports the mixed-family certificate to arbitrary polynomial h, not merely to the finitely tested shears.

## Executed calibration

The script `scripts/mixed_duals.py` checks 144 exact parameter tuples: n=2,4,6,8; m=1,2,3; k=1,2,3,4; a=1,-1,2. On every tuple it checks all 56 normal monomials with i+j<=6, giving 8,064 exact dual-column identities. It additionally checks 144 transported identities for F=r^2+q and h=1,q,1+q^2 across the four n values. The quotient proof above, not these finite tests, establishes the unbounded result.

## Integration with newly published X1 material

After this HC2 run began, X1 published head `af0f0c9ab63836ebe7fc5320d4df21618c7962b8`. All four files in its R15 output directory were read. The alternate X1-ert head `0d1710fc28315c7bf0959ca332c6a606ada4bd9c` has the identical output tree `c60f102a063426f1ef4b547b135eb1ba6f52599d`.

HC2's fixed-q recurrence, all-finite-q-adic control and first complete-support Pluecker obstruction overlap X1 and are independent confirmations, not additional terminal progress. X1's halfspace theorem is stronger than HC2's homogeneous exclusion and should be used for pruning. HC2 additionally exports the r-moment dual and r-lift recurrence, exact dual-tail identities, this mixed-binomial quotient producer, 512 fixed-F certificates and the enlarged complete finite support census. None supplies a normalization theorem for arbitrary two-sided F,G.
