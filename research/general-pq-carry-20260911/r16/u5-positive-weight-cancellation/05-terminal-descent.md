# Conditional terminating descent and all four inverse identities

Date: 2026-09-16. Status: CONDITIONAL. Universal positive cancellation and the rectangular exclusion are NOT proved in this packet. The algebraic inverse construction below must not be reported as an unconditional solution of JC2.

## 1. Target-only induction, conditional on the assigned theorem

Assume every non-affine polynomial Keller pair has a positive-weight power cancellation. U3 PW transports that exact operation to ordinary leading degree. At each step choose either

    E(U,V)=(U,V-cU^m), inverse (U,V+cU^m),

or

    E(U,V)=(U-cV^m,V), inverse (U+cV^m,V),

where m>=1 and c!=0. These are actual polynomial target automorphisms with determinant one. The nonzero constant Jacobian is preserved and deg P+deg Q strictly decreases.

The degree sum is an integer at least two, so after finitely many steps the pair is affine. A pair with one affine component and one nonlinear component is not an overlooked terminal case: degree divisibility by one and the top homogeneous Jacobian provide another ordinary cancellation until both degrees equal one.

STOP at an affine pair. It is not correct to demand that an affine terminal pair have no positive-weight relation whatsoever: for example (x+y,y) has a linear cancellation at weight (1,2), but no ordinary degree decrease below one. The non-affine guard in PW is essential.

## 2. Explicit inverse with the correct composition order

Let F=(P,Q) and let the recorded target composition be

    T=E_N o ... o E_1.

Suppose the terminal map is

    L=T o F, L(x,y)=M*(x,y)^t+b,
    M=[[m11,m12],[m21,m22]], Delta=det M!=0,
    b=(b1,b2)^t.

Then the original inverse is L^(-1) o T, NOT L^(-1) o T^(-1). Writing T=(T1,T2), define actual polynomials

    A(U,V)=[m22*(T1-b1)-m12*(T2-b2)]/Delta,
    B(U,V)=[-m21*(T1-b1)+m11*(T2-b2)]/Delta.          (1)

Only a nonzero complex constant is divided out. The four identities hold individually:

    A(P,Q)=x, B(P,Q)=y,

because (A,B) o F=L^(-1) o T o F=L^(-1) o L=id; and

    P(A,B)=U, Q(A,B)=V,

because F=T^(-1) o L, so F o (A,B)=T^(-1) o L o L^(-1) o T=id.

This is constructive given the finite legal move list. Without a theorem supplying that list for arbitrary inputs, it remains conditional.

## 3. Explicit source matrices and their degree effects

For the linear alignment used in note 09, let L1=a1*x+b1*y and L2=a2*x+b2*y be independent linear forms, with D=a1*b2-a2*b1!=0. The exact source map is

    S(X,Y)=((b2*X-b1*Y)/D,(-a2*X+a1*Y)/D),
    S^(-1)(x,y)=(L1(x,y),L2(x,y)).

It aligns L1,L2 with X,Y, preserves each nonzero ordinary polynomial degree, and multiplies the Jacobian by 1/D, still a nonzero constant. In the one-line case choose any independent linear complement and use the same formula. This supplies the explicitly written source automorphism behind the alignment, rather than silently treating a common factor as a coordinate.

The other source map from note 09 is

    S(x,y)=(x,y+c*x^b), inverse (x,y-c*x^b), b>1,

or its exchanged version. Its determinant is one. It is used ONLY when the proved positive-face shape holds. Note 09 proves, by the whole weighted support bound and cancellation of the pure-axis ordinary leading term, that both component degrees strictly decrease. No unrestricted degree claim is made for arbitrary source maps.

## 4. Inverse assembly when those guarded source steps are included

If the sequence also includes explicitly recorded source maps, source and target operations commute as operations on F. Write

    F_N=T o F o Sigma=L,

where Sigma is the recorded source composition in its actual order. For steps F_i=E_i o F_(i-1) o S_i, one has T=E_N o ... o E_1 and Sigma=S_1 o ... o S_N. Identity moves may be inserted when a step acts on only one side.

The inverse is then

    (A,B)=Sigma o L^(-1) o T.                         (2)

All maps in (2) are explicitly polynomial. Direct composition gives

    (A,B) o F=Sigma o L^(-1) o L o Sigma^(-1)=id,
    F o (A,B)=T^(-1) o L o L^(-1) o T=id.

These are again all four component identities. In this mixed scheme an unbalanced rectangular terminal non-affine pair is still possible unless RNS is proved. The packet does NOT claim that every input reaches an affine L.

## Executed exact regressions

check_u5.py actually performs ordinary target cancellation to an affine map for ten explicit automorphisms, constructs (1), and separately verifies all 40 inverse identities by exact substitution. The fan tests find 84 positive initial power relations across 78 exact representatives of full positive fans; each has the same coefficient and exponent at total weight and lowers ordinary degree. These are regressions, not evidence that every Keller pair has such a move.

check_weighted_faces.py verifies six guarded source-shear controls, including the inverse substitutions and exact Jacobian. Their degree changes include (12,24)->(3,6). They validate the stated formulas on those controls; the symbolic support argument is the unbounded degree proof.
