# R10-10: explicit source-preserving companion matrix without extra localization

Decision: FOLLOW THROUGH on Strategy B and the source-specific norm.
Status: AUTHOR PROOF. This strengthens note 05 from geometric fibres to the entire possibly nonreduced actual-source algebra. It is not an emptiness certificate.

Let S be the complete actual-source coefficient algebra from note 03, localized only at m=m0!=0; b=xi^2 and c=-3b are already nonzero constants. The construction remains valid over any commutative S-algebra. In particular no discriminant, resultant, coefficient, or minor is localized.

Use

    D=q^4-2mq^3+4byq^2-8mby^2q-16b^2y^3,
    B=4yA'-6A+3q^2-3mq+2by.

The complete residual is E=-A*B+(3/8)D=0.

## 1. Explicit polynomial inverses in S[y]/(A)

Since A(0)=-m^2/4, the following expression is a POLYNOMIAL:

    v(y)=4*(A+m^2/4)/(m^2*y).

It satisfies y*v=1+4A/m^2, so v is an inverse of y modulo A. Define

    V=q^3-2m*q^2+4byq-8mby^2,
    Qinv=V*v^3/(16b^2),
    W=B*v^3/(6b^2)+12/m^2+48A/m^4+64A^2/m^6.            (1)

Then the exact certificate is

    q*Qinv-1-A*W = E*v^3/(6b^2).                         (2)

Proof. One has qV=D+16b^2y^3 and

    (yv)^3-1=A*(12/m^2+48A/m^4+64A^2/m^6).

Substitute D=(8/3)(E+A*B) and collect. QED.

Thus q*Qinv-A*W=1 in the residual algebra. Formula (1) constructs q^(-1) modulo A using only powers of the actual units m and b. It does not hide a localization at Res(A,q).

## 2. The canonical matrix and quartic relation

The algebra

    L=S[y]/(A/lambda)

is finite FREE of rank N=2d over S, because A/lambda is monic. This is an explicit auxiliary univariate algebra; it does not assume S is free over K_d[chi]. Let Y be its companion multiplication matrix in the basis 1,y,...,y^(N-1). Define

    Z=2*xi*Y*Qinv(Y),
    u=m/xi,
    P_u(z)=z^4+u*z^3-z^2+u*z.

All entries of Z are explicitly given elements of S. Equations (1)–(2) and the source allocation identity prove

    P_u(Z)=Y,
    q(Y)=2*xi*(Z^3+u*Z^2-Z+u*I).                        (3)

Both Y and Z are invertible over S, with inverses obtained from v(Y) and q(Y)v(Y)/(2xi), respectively. There is no rank-drop case for these two invertibility assertions: they have actual polynomial inverse certificates.

## 3. A scheme-theoretic factor H retaining every nilpotent

Set

    H(z)=det(z*I-Z),  a monic polynomial of degree 2d.

Cayley–Hamilton gives a map S[z]/(H) -> L. It is surjective because y=P_u(z) and hence z generates L. Source and target are free S-modules of the same finite rank 2d. A surjection between two free modules of the same rank is an isomorphism: a splitting gives a right inverse matrix, whose determinant makes the original determinant a unit. Therefore

    S[z]/(H) is isomorphic to S[y]/(A/lambda).            (4)

This argument works over rings with nilpotents and at every coefficient-zero or discriminant-zero stratum.

Let R(z)=q(P_u(z))-2xi*(P_u(z)/z), which is polynomial and monic of degree 4d. Equation (3) makes its class zero in (4). Monic division therefore gives a UNIQUE monic polynomial K(z) of degree 2d with

    R=H*K                                                   (5)

as a literal identity in S[z], not just after passing to a field or to a radical.

## 4. Exact norm identities over S

All determinant and resultant identities commute with arbitrary base change. The source norm identities of note 05 therefore hold literally in S:

    Res(P_u,R)=-m^4,
    Res(H,P_u)=-m^2/(4lambda),
    Res(K,P_u)=4lambda*m^2,
    H(0)*K(0)=-m.                                         (6)

For the first identity, S[z]/(P_u) splits by the coprime factors z and C_u=P_u/z, because C_u(0)=u is a unit. R acts as -m on the first summand and as m on the rank-three second summand, including when C_u is nonreduced. For the second, multiplication by P_u(z) corresponds under (4) to multiplication by y, whose norm is A(0)/lambda. The third follows by multiplicativity and cancellation of that proved unit; the fourth follows from R(0)=-m.

This supplies an explicit source-preserving relation/norm matrix for every chi!=0, with no generic-chi assumption and no finite-free hypothesis for the target residual algebra.

## 5. What remains

The nonzero norms in (6) are proved consequences of a hypothetical source solution. They do not contradict each other. A terminal argument must use the FULL differential cofactor identity E=0 to force an incompatible norm or an impossible matrix relation; deriving a norm without that incompatibility is not closure.

The exact source algebra remains the tail presentation of note 03, equation (8). No m0=0 sibling theorem is consumed here. The next mathematical obligation is the uniform incompatibility of this companion-matrix source allocation with that tail ideal, not a missing chart or a discarded rank stratum.
