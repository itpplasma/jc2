# R10-10: forced connection and source-specific denominator rigidity

Decision: PIVOT from importing the unforced GGV connection to a source-specific connection; FOLLOW THROUGH on its exact root strata.
Status: AUTHOR PROOF of necessary identities and divisor restrictions for the complete actual source. Not source-fibre emptiness; not registry promotion. No checker or repository gate pass is claimed for this note yet.

Use p=2d-1, m=m0=q(0)!=0, b=A'(0)=xi^2!=0 and c=[y^2]A=-3b. All identities are over characteristic zero. E is the complete source polynomial in note 02.

Define

    F=4A-q^2,
    G=4A-q^2+2mq-4by,
    W=mq+2by,
    T=G/(8yA).                                           (1)

Both F and G have degree 2d: their leading coefficient 4lambda-1 is nonzero at both retained leading branches. Also A(0)=-m^2/4, F(0)=-2m^2, and

    G=4c*y^2+O(y^3)=-12b*y^2+O(y^3).                     (2)

## 1. The exact deformed connection

The identity already independently checked against the original square is

    8E=3FG-32yA(A'-b)-24by^2 W.                          (3)

For E=0, substitute G=8yAT and cancel in the rational function field:

    A'-b=3T(A-q^2/4)-3by W/(4A).                        (4)

This is EQUIVALENT to the full equation under the definition (1). Its last term is indispensable. Its numerator is not the zero polynomial, since W(0)=m^2!=0.

More generally, for the homogeneous equation E_h of note 03,

    8E_h=3FG-32yA(A'-b)+8c*y^2 W,
    A'-b=3T(A-q^2/4)+c*y W/(4A).                         (5)

Thus the unforced identity A'-b=3T(A-q^2/4) applies to the c=0 specialization in the present notation, NOT to the actual c=-3b source.

### Explicit origin falsifier of an unforced import

Equation (2) gives

    T=(6b/m^2)y+O(y^2).

The left side of (4) begins -6by. Its first right-hand term begins -9by and the forcing term contributes +3by. Deleting the forcing term is inconsistent already in the linear jet for every b!=0. This does not refute the sibling's scoped theorem; it refutes applying that theorem unchanged to this source.

Provenance: R9-08 `09-unified-connection-matrix-gpt-5-6-sol-20260915.md`, blob `84b7b97c30cdf27912c07032c309b4f556d44b35`, explicitly works in its c=0 scalar specialization. The needed comparison is the actual equations, not a shared letter or a miner-coordinate name. None of its unforced denominator divisibilities is imported here.

## 2. Coprimality forced by the actual source

Theorem 1. Every actual-source polynomial solution satisfies

    gcd(A,q)=gcd(F,q)=gcd(A,F)=1.                         (6)

Proof. A(0)!=0. At a common nonzero root alpha of A and q, the complete equation has E(alpha)=-6b^2*alpha^3!=0. Thus A and q are coprime. The other two statements follow from F=4A-q^2. QED.

There is also an integral version over the universal source algebra. Modulo (A,q), E_h reduces to 2bc*y^3. The constants m,b,c are units, and y is a unit modulo A because A(0)=-m^2/4. Thus (A,q) is the unit ideal in the univariate polynomial ring over that algebra. No assumption of reduced coefficients or simple roots is needed.

## 3. At most one pole cancellation

Theorem 2. Let H_A=gcd(A,G), made monic. Then

    H_A divides y+2m^2/b.                                (7)

In particular H_A is either 1 or that single linear polynomial; repeated common factors are impossible.

Proof. Work modulo H_A. Since A(0)!=0, y is a unit. Reducing (3) using A=G=0 gives W=mq+2by=0. Hence q=-2by/m. The equation G=0 then gives

    0=q^2-2mq+4by
      =4by*(by+2m^2)/m^2.

Because b,m,y are units in this quotient, (7) follows. This divisibility argument retains multiplicities, not just root sets. QED.

The cancellation stratum is EXACTLY

    alpha_*=-2m^2/b,
    A(alpha_*)=0,
    q(alpha_*)=4m.                                      (8)

It is retained, not excluded. The converse of (8) is immediate from G's definition. The common gcd has multiplicity exactly one on this stratum, even if A itself has higher multiplicity there.

## 4. Full denominator-degree rigidity

Corollary 3. Write T=N/P in reduced polynomial form, with P monic. Then

    P is the monic associate of A/H_A,
    deg P is either 2d or 2d-1.                          (9)

Proof. G is divisible by y^2 whereas gcd(A,y)=1. Cancelling G/(8yA) first removes the displayed y; all remaining common factors with A are exactly H_A. Apply Theorem 2. QED.

Thus the actual source has no arbitrary unknown denominator-degree stratum: every A factor remains a pole except the one possible simple cancellation (8). This includes repeated A roots and every discriminant-zero fibre.

At infinity,

    T=(4lambda-1)/(8lambda*y)+O(y^(-2)).                 (10)

With theta^2=d/3, the coefficient is -theta on (lambda_+,xi_+) and +theta on (lambda_-,xi_-). Both branches are retained.

These conclusions differ sharply from the unforced c=0 pole theory. In particular the unforced assertion P|q^2 would combine with (6) and (9) to give an immediate but INVALID contradiction here: its missing source term is exactly why it cannot be imported.

## 5. Common F,G roots and the repeated-root stratum

Let H=gcd(F,G), monic. Since F(0)=-2m^2,

    H(0)!=0,
    H divides mq-2by,
    deg H<=d.                                          (11)

Modulo H one has q=2by/m and A=b^2*y^2/m^2. Reducing (3) gives the further exact divisibility

    H divides A'-b+3m^2.                                (12)

Theorem 4. The polynomial H is squarefree except possibly for one double root, located at

    alpha_0=m^2*(b-3m^2)/(2b^2).                         (13)

Equivalently

    H/rad(H) divides b-3m^2-(2b^2/m^2)y.                 (14)

Proof. Let V=A-(b^2/m^2)y^2. By (11), H|V. Thus H/rad(H)|V'. By (12), H/rad(H) also divides A'-b+3m^2. Subtract these two derivative expressions to obtain (14). Its right side is a nonzero degree-one polynomial because b,m!=0. Therefore the total excess multiplicity of H is at most one, and any excess root is exactly (13). QED.

When b=3m^2, alpha_0=0, which is prohibited by H(0)!=0; hence H is fully squarefree on that parameter stratum. No other value of m is localized away. The possible double-root locus (13) remains a genuine case to analyze, not a contradiction.

## 6. Source-curve parametrization at the A roots

Expansion of the original square, not of an unforced substitute, gives

    E=6A^2-4yAA'+(-3q^2+3mq-2by)A+(3/8)D,

    D=q^4-2mq^3+4byq^2-8mby^2q-16b^2y^3.               (15)

Consequently

    D=(8/3)A*(4yA'-6A+3q^2-3mq+2by).                   (16)

Because q is a unit modulo A, define t=y/q in K[y]/(A), retaining nilpotents. Equations (15)-(16) give the denominator-free source allocation identities in that quotient

    q=Q_s(t),   y=t*Q_s(t),
    Q_s(t)=2m-4bt+8mbt^2+16b^2t^3.                      (17)

The first follows from D=q^3*(q-Q_s(y/q)); the second is the definition of t. Thus every A-root, with its full quotient-algebra multiplicity, is allocated on ONE fixed cubic/quartic source parametrization. This is more specific than a general quartic factorization, but no impossible allocation theorem is claimed.

## First gap / next decision

The target is now the complete tail ideal of notes 02–03, or equivalently the forced connection (4) with (9), the two explicit gcd exceptions, and the source allocation (17). Prove that no polynomial A,q of the required paired degrees satisfy it. Pole-degree rigidity and root allocation alone do not do this. FOLLOW THROUGH with a source-specific norm of (17), keeping both cancellation (8) and repeated common-root (13) strata.
