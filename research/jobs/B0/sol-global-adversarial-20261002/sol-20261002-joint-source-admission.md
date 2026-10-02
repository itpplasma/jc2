# Exact polynomial joint-character source admission

Author evidence, not a new producer or controller promotion. Base 1c31b4fefc97e258b4545d3ac71fca91ccdaab61; full tracked HEAD patch SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855. Inputs are the root's exact joint-field hypotheses and mathematical-contract; no untracked mathematical premise is used. The nearby exponential and cubic controls are independent falsifiers of a proposed inference to the premise, not premises here.

Let A,B be commuting polynomial vector fields on C^2, each divergence one, with D=det(A,B) nonzero. The following source-admission conditions are equivalent:

1. There exist nonzero polynomial P,Q satisfying A(P)=P, B(P)=0, A(Q)=0, B(Q)=Q.
2. There is a polynomial Keller pair P,Q with J(P,Q)=kappa nonzero and A=P D_P, B=Q D_Q, where D_P,D_Q are the polynomial commuting translation lifts.

No local-node or completeness assumption is needed for this equivalence.

For (1), evaluation on A,B gives J(P,Q)*D=P Q. Hence J is not zero. Pulling back dP wedge dQ and applying Lie derivative gives A(J)=(1-div A)J=0 and B(J)=(1-div B)J=0. Since A,B span the tangent space over C(x,y), these two equations force both partial derivatives of J to vanish. Thus J is a nonzero constant kappa. Solving the inverse Jacobian gives polynomial fields

    D_P=(Q_y partial_x-Q_x partial_y)/kappa,
    D_Q=(-P_y partial_x+P_x partial_y)/kappa.

Their values on P,Q are the coordinate Kronecker values, so they commute. The stated values of A,B on P,Q force A=P D_P and B=Q D_Q. Conversely a Keller pair has these joint-character identities and divergence-one scaling lifts.

The determinant/cofactor identities require no characters: A(D)=B(D)=D. If vol=dx wedge dy, then i_(A-B)vol=dD, hence A-B=(D_y,-D_x). Conversely any polynomial A with div A=1 and A(D)=D generates B=A-(D_y,-D_x), which has divergence one, commutes with A and has determinant D. This exact reduction retains every determinant component.

The criterion identifies the actual missing source row rather than solving it. General joint fields need not admit polynomial joint characters. In the independent exponential control, the necessary joint character equation reduces to h'=h, which has no nonzero rational solution. In the independent algebraic-flow control the weight-one characters have fractional powers along an extra determinant component. These separate controls cannot be combined into a synthetic Keller source.

The common-node uniqueness problem remains open for the full abstract joint class. Even if uniqueness were proved there, applying it to the original source would require only the already available Keller lifts; asking for polynomial characters as an extra hypothesis simply reconstructs that source. The equivalence does not establish properness, mu=1, completeness or an inverse.
