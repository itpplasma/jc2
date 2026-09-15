# R8 MR continuation: an all-even canonical socle cut and nine generators

**Hypotheses/status.** Characteristic zero; the COMPLETE corrected R5
normalized GGV residuals; d=2s, integer s>=2; BOTH leading roots and all
free-coefficient zero strata, including c=mu3=0 and c!=0. The section
sets q_i=0 for i!=s, retaining u=q_s and c. The relative statement below
retains ALL q_i. New statements are AUTHOR PROOF, not independently
reviewed. The inherited even-section CI and central free algebra are
AUTHOR PROOF on the CI worker branch, not claimed independently reviewed.
Uniform full MR_d and B16 are NOT concluded.

Branch: worker/r8-maximal-rank-gpt-6-astra-pro-20260916.
Continuation base: b302e4677cd2eb100f9a2e340cf70f2da4aaaf99.
Main checked: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
Sources on worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916:
`r8-ci-halfdegree-section-gpt-6-astra-pro-20260916.md`, Theorem 1,
and `r8-ci-central-free-cover-gpt-6-astra-pro-20260916.md`.
These sources own the length-ten prefix and its actual relative free
algebra; they are cited, not reclaimed. This note computes the next
canonical tail and its exact consequence. No geometric lane is duplicated.

    TERMINAL CLAIM: the full all-d canonical maximal-rank theorem.
    ESTABLISHED: R5 descending solver; the cited central CI/free algebra.
    CHECKPOINT: R_(3d) kills the top central socle, for EVERY even d>=4;
      exact length-nine full section and minimal nine-generator B-module.
    FIRST GAP: the remaining B-support is not known to be only the origin.
    FALSIFIER: gamma_s=0 at either root, or failure of a defining-square row.
    FORBIDDEN: section MR => full MR; finite over B => Artinian over K;
      absence of degree-two factors modulo p as a bare modular rank claim.
    CHECK: check_r8_even_socle.py, 43 PASS in about 1.3 s; no GB search.

## 1. The canonical row cuts exactly one socle dimension

Let R=K[q_1,...,q_(d-2),c], J=(R_(2d),...,R_(3d-2)),
I=(R_(2d),...,R_(4d-4)). Put theta^2=2s/3 and
lambda=1/(4(1-2theta)); both signs/factors are used.
The cited CI section theorem supplies scalar units f0,delta,beta and
scalars kappa,ell,rho such that, in z=c+kappa*u^2,

 F=bar(R_(4s))=f0*phi,    phi=z^2+ell*u^2*z+beta*u^4,
 G=bar(R_(5s))=rho*u*F+delta*u^3*z,
 bar(J)=(phi,u^3*z),     beta!=0.                         (1)

Here bar means the specified section. Its standard monomials are
1,u,...,u^6,z,uz,u^2z, its length is ten, and its socle is K*u^6.

**Theorem 1.** At every integer s>=2 and both roots, there is a scalar
unit gamma_s, computed below, for which

 bar(R_(6s)) = gamma_s*u^6 mod (phi,u^3*z),
 bar(I) = (phi,u^3*z,u^6).                                (2)

Consequently ALL canonical tail maps on this SECTION have maximal rank:
rows before R_(6s) vanish on zero source/target components, R_(6s) maps
weight zero isomorphically onto the old socle, and every later row is
already zero in its target component. The length sequence is 10 -> 9.
This is not the asserted full-system MR_d.

The full section Hilbert function, with T=t^s, is

 1+T+2T^2+2T^3+2T^4+T^5.                                (3)

Its full socle is K*u^5 + K*u^2z, in weights 5s and 4s. A minimal
weighted resolution has Betti shifts

 0 -> R0(-7s)+R0(-8s) -> R0(-4s)+R0(-5s)+R0(-6s)
   -> R0 -> R0/bar(I) -> 0,    R0=K[u,z].                (4)

Indeed the columns of the following matrix are syzygies, and its
signed maximal minors are phi,u^3z,u^6:

        [ u^3              0  ]
        [ -(z+ell*u^2)   -u^3 ] .                        (5)
        [ -beta*u          z  ]

Alternatively, equality and exactness in (4) follow by polynomial
reduction and the Hilbert numerator 1-T^4-T^5-T^6+T^7+T^8.

An explicit MINIMAL divided-power inverse system is

 Phi_5 = U^[5] - beta*U*Z^[2],
 Phi_4 = U^[2]*Z - ell*Z^[2].                            (6)

Direct contraction kills both by all three generators of (2). The six
successive u-contractions of Phi_5 and the three u-contractions of
Phi_4 are independent: in weights 2s,3s,4s the latter have respectively
Z,UZ,U^[2]Z terms absent from the leading terms of the former. They
span nine dimensions, hence the whole inverse system by (3). Minimality
follows in weight 4s since Phi_4 is not a multiple of u.Phi_5.

## 2. Derivation from the original equation, uniformly in s

Write Y=y^s, q=Y^2+uY+c and

 A=lambda*Y^4+a1*Y^3+a2*Y^2+a3*Y-c^2/4.

For s>=3 the ORIGINAL corrected equation on this section is exactly

 E=6(A-q^2/4+cq/4)^2-4s*Y*A*d_Y(A)-6(cq/4)^2.            (7)

The high Y^7,Y^6,Y^5 coefficients determine a1,a2,a3 by scalar units
(R5). The low-jet parameters b and [y^2]A both vanish on this section.
Compute F=[Y^4]E, G=[Y^3]E, H=[Y^2]E. Write

 F=f0*c^2+f1*u^2*c+f2*u^4,
 G=g0*u*c^2+g1*u^3*c+g2*u^5.

The cited change (1) is given explicitly by

 rho=g0/f0, delta=g1-rho*f1, epsilon=g2-rho*f2,
 kappa=epsilon/delta, ell=f1/f0-2*kappa,
 beta=kappa^2-(f1/f0)*kappa+f2/f0.                       (8)

In the CI (1), u^3z=0, z^2=-ell*u^2z-beta*u^4 and u^7=0.
Thus the weight-6s normal form of H is exactly gamma_s*u^6. Computing
H from (7), not from an assumed rank profile, gives the rational identity

 gamma(theta)=3theta^2(2theta-1) P(theta) /
  [16(5theta-4)(7theta-4)^6(9theta^3-8theta^2+1)D(theta)], (9)

where coefficient vectors are descending:

 P: [11508966,29044575,-658144842,2898610035,-6737586940,
     9834600178,-9552473444,6160641752,-2387743168,249749088,
     303360832,-209680848,70802240,-14239328,1637312,-83712],
 D: [11475,-49287,83005,-67960,23689,2784,-5286,1704,-192].

Every denominator is a product of construction pivots and the proved
f0/delta units in the CI source; no free-coordinate denominator occurs.
Equation (9) is checked as an identity in Q(theta). Its universality
comes from the three symbolic solves, not sampling degree values.

At s=2 the low coefficient [y^2]A=a3 does NOT vanish: the original
error has the ADDITIONAL term c*a3*Y*q. The high solves remain unchanged,
but G and H change. With this correction the exact reduced coefficient is

 gamma_2=-(656715107361800611*theta+795366648205013771)
                 /97660193008763991840, theta^2=4/3,
 Norm(gamma_2)=65303503175309941/10817744456355396019200 != 0. (10)

This separately covers both s=2 roots. Omitting that source term is a
checker failure; the s>=3 formula is not passed through this exception.

## 3. A finite certificate proving nonvanishing at EVERY quadratic root

**Lemma 2.** If P in Z[X] has leading coefficient prime to p and
 gcd(P mod p, X^(p^2)-X)=1, then P has no root of degree one or two over Q.

Proof. A degree-one/two minimal polynomial dividing P over Q gives a
primitive integer factor of that degree by Gauss' lemma. Because p does
not divide lc(P), its reduction retains its degree. Each irreducible
factor of that reduction has degree one or two over F_p. Such a factor
divides X^(p^2)-X: its quotient is a field of p or p^2 elements, whose
nonzero elements satisfy x^(p^2-1)=1 by the finite multiplicative group.
This contradicts the gcd hypothesis. QED.

For the P in (9) use p=5. Let r be the remainder of X^25-X modulo P
in F5[X]. The following descending coefficient vectors specify a,b:

 a=[-2,-2,-2,2,-1,2,-1,1,-1,0,0,-1,-1],
 b=[1,0,0,0,2,2,-2,-2,1,2,2,0,-2,-2].

Polynomial multiplication gives the EXACT certificate

           a*(P mod 5)+b*r=1 in F5[X].                  (11)

The leading coefficient of P is 1 modulo 5. Lemma 2 therefore proves
P(theta)!=0 for every theta of degree at most two over Q, in particular
BOTH theta^2=2s/3 roots for EVERY integer s>=3, including split rational
roots. The other numerator factors in (9) are plainly nonzero there.
This is an all-s algebraic argument, not a modular-rank extrapolation.

All later section rows have weights greater than 6s. The old CI has no
such components. Nonmultiples of s vanish identically by homogeneity.
As 6s lies in the tail interval 6s-1..8s-4 for every s>=2, (2) follows
with every residual retained. Relations (2) give (3) and the stated socle.

## 4. The actual full algebra needs exactly NINE generators over its base

Let B=K[q_i:1<=i<=2s-2, i!=s], without c. The cited central-free-cover
note proves that U=R/(R_(4s),R_(5s)) is an ACTUAL free B-algebra with
basis 1,u,...,u^6,z,uz,u^2z, all other q_i retained.

**Corollary 3.** The ACTUAL full residual algebra R/I is generated as
a B-module by 1,u,...,u^5,z,uz,u^2z. This list is minimal; its size is
exactly nine at every even d>=4 and both roots.

Proof. The normal form of R_(6s) in U has coefficient gamma_s on u^6.
Indeed this coefficient has natural weight 6s-6s=0, hence is a scalar;
setting B's positive-weight variables to zero identifies it with (9)
or (10). All other terms lie in the B-span of the other nine basis
vectors. Division by the scalar gamma_s eliminates u^6. This yields
the claimed generating set already for U/(R_(6s)), hence for R/I.
Modulo B_+ its quotient is exactly the length-nine section (2). Any
B-generating set maps to a spanning set of that nine-dimensional space,
so it has at least nine members. No assertion of B-freeness follows.

For an exact presentation, take the existing ten-row multiplication
presentation over B and the column R_(6s)*1. Pivot on its scalar u^6
entry gamma_s, clear its row in every other column, then delete the
pivot row and column. The resulting nine-row Schur presentation has
EXACTLY the same cokernel; it requires no generic division or added
commutator-closure claim. It is not a solution of its Fitting-support
problem. In particular the remaining base has d-3 variables.

## First gap and controls

The unresolved implication is elimination of non-origin support in B,
or the canonical full tail rank theorem. Neither follows from the
section, the inverse pair or the nine-generator presentation. These
results do not claim full CI/MR, uniform Res_j or B16.

Prediction length 9 for all even d matched the symbolic calculation.
The first direct-y regression used comparison of an algebraic-field zero
with Python integer zero and failed despite identical polynomials;
changing it to the domain's exact zero repaired the checker, not the
mathematics. Final replay: 43 PASS, zero failures, about 1.3 seconds.
Original-y oracles cover d=4,6,8,12 at both signs, including split d=12.
All identities and every section stratum are symbolic in u,c. The
s=2 omitted-source control is detected. No rational GB was computed.
The named upstream completion, finite-row, near-Keller and extreme-row
controls remain upstream: no new descent/coverage implication is made,
and ALL coefficients of E are retained. There is no perfect-power step
that could be refuted by Abhyankar; no automorphism or Jacobian-zero
composition is asserted to belong to a counterexample chart. The d=3
exception is outside the even d>=4 theorem. No independent referee or
repository-wide gate is claimed.
