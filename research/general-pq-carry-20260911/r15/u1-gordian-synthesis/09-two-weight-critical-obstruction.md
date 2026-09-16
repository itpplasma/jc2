# Every two-sided TWO-weight first coordinate has a critical point

Status: AUTHOR-PROOF; independent review pending. This extends the HC2 mixed-binomial critical quotient to arbitrary angular coefficients. It is an all-mate-degree exclusion, not a finite support census or unrestricted no-pair theorem.

## 1. Exact theorem

Let n>=2, d,k>=1, T=w(w-1). Let H,K be nonzero complex polynomials with

    T^ceil(d/n) dividing H.

Then the actual regular element

    F=q^(-d)H(w)+q^k K(w)+constant in B_n            (W1)

has a Hamiltonian critical point on the open set q!=0. Consequently NO polynomial G in B_n can satisfy {F,G}=1. The powers of q in (W1) describe the exact signed-weight decomposition, not permission to leave the surface ring: the divisibility guard is precisely what makes its negative-weight term regular.

## 2. Unbounded proof

Set L(w)=H(w)^k K(w)^d. Since H is divisible by both w and w-1, L has at least two distinct roots. If a polynomial of degree D has r distinct roots, the total multiplicity of its derivative at those roots is D-r. Its derivative has degree D-1, so for r>=2 it has at least one root w0 which is NOT a root of the polynomial itself. Apply this to L. We obtain

    H(w0)K(w0)!=0,
    k K(w0)H'(w0)+d H(w0)K'(w0)=0.                 (W2)

Choose a nonzero complex q0 satisfying

    q0^(d+k)=d H(w0)/(k K(w0)).                     (W3)

This root exists and is nonzero. On the q-invertible chart the two derivative equations are

    q^(d+1) F_q=-d H+k q^(d+k)K,
    q^d F_w=H'+q^(d+k)K'.                          (W4)

Equations (W2)-(W3) make BOTH derivatives vanish at (q0,w0). Setting r0=T(w0)/q0^n gives an actual point of the original smooth surface. Its Poisson tensor is q0^n partial_q wedge partial_w, so X_F vanishes there. Every bracket {F,G} vanishes at that point, contradicting 1. QED.

This proof keeps arbitrary multiplicities of roots of H and K and every nonzero complex coefficient. The only excluded coefficient strata are H=0 or K=0; those are the one-sided cases already excluded by X1, not lost possible witnesses.

## 3. Exact critical-quotient formulation for computation

Put C(w)=k K H'+d H K'. The same argument proves that

    C[q,q^-1,w,(HK)^-1]/(C(w), k K(w) q^(d+k)-d H(w))   (W5)

is a nonzero finite-dimensional C-algebra. Indeed C has a root outside H*K=0 by the derivative argument, and the remaining q-equation is nonconstant with invertible leading and constant coefficients there. Both equations in (W4) vanish in this quotient. Evaluation, or any linear functional taking 1 to 1, annihilates {F,G} for EVERY G.

This is a critical-ideal quotient for the single Hamiltonian F. It is NOT asserted to be a Poisson quotient for arbitrary pairs. When H,K have algebraic coefficients, (W5) gives an exact finite algebra/number-field route to the obstruction without numerical root-finding.

The identity useful for independent replay is

    k K*(q^d F_w)-K'*(q^(d+1)F_q)=C(w).

It verifies the eliminant before any quotient is taken.

## 4. Extension with arbitrary pure-q polynomial

A related unbounded family is

    F=q^(-d)H(w)+c(q),

with the same negative-weight regularity and arbitrary nonconstant polynomial c. The polynomial H has at least two distinct roots, hence choose H'(w0)=0 with H(w0)!=0. The nonconstant polynomial equation

    q^(d+1)c'(q)=d H(w0)

has a nonzero complex root, producing a critical point by direct differentiation. For constant c, X1's halfspace theorem applies instead. Thus replacing the pure positive monomial by an arbitrary polynomial in q does not evade this family obstruction.

## 5. Composition with the actual live frontier

HC2's reviewed F=a r^m+q^k theorem (pin f7b393f6cf76200c42f9dbed875590cde15799cb, independently reviewed by C0 at 51e93e7afc81f0ff425fe56f6544ddeacbfe24f7) is the special case d=nm, H=a T^m, K=1. The two-endpoint divisibility is the source of the off-root critical point in the generalization; this is not extrapolation from its numerical duals.

Combining (W1) with X1's halfspace theorem gives a sharper necessary support condition: after subtracting scalar constants, EVERY coordinate of a possible bracket-one pair has at least THREE distinct signed weights. In addition, U1 note 05 already requires chart-variable degree at least three in both coordinates. Poisson automorphisms preserve these exclusions when the coordinate can be brought into an excluded family. No theorem says that every mixed coordinate can be so normalized.

## 6. A precise three-weight escape: critical-free does not mean a slice

Take the polynomial Poisson shear h(q)=1 of r:

    F*=r+(2w-1)+q^n.

It has the three weights -n,0,n and is nowhere Hamiltonian-critical. This follows from Poisson conjugacy with r, or directly: {F*,q}=-(2w-1)-2q^n. Its vanishing forces q!=0; the surface relation then gives w=1/2-q^n and r=q^n-1/(4q^n). At such a point

    {F*,w}=n/(4q)!=0.

Nevertheless F* has NO mate by the complete affine-r theorem of note 05 (also by X1's Poisson-shear halfspace exclusion). Thus the assertion 'every two-sided-weight coordinate has a critical point' is false. The middle weight can remove the critical point, while a different global polynomial-primitive obstruction remains.

This control is why (W1) is not silently extended to three or more weights. It identifies a real escape from ONE obstruction, not an actual counterexample.

## 7. Evidence

check_two_weight.py passes 153 exact assertions. It compares the derivatives with the eliminant, verifies exact critical quotient remainders and angular root counts at explicit calibrations, and checks the three-weight critical-free control without approximate roots. The universal proof is the root-multiplicity argument above, not the finite calibration range. No external computer-algebra solver, gate run or independent review is claimed.
