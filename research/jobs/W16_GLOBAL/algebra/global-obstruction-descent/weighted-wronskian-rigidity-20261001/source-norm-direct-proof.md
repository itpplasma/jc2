# Direct residue transfer for the full-source norm equality

1 October 2026. Dependency-minimized supplement to source-norm-equality.md.
Fresh Luna MAX audit pending. Same actual-source theorem and nonclaims.

Let P,Q be monic in x, positive degrees n,m, J(P,Q)=kappa in C*.
More generally choose nonzero constant weights a,b and put

    W=a P Q_x-b P_x Q, V=a P Q_y-b P_y Q,
    r=deg_x W>=1, h=LC_x W in C*, Delta=ab kappa^2.

For the original weights a=n,b=m, V_x-W_y=(n+m)kappa and E(P)=n*kappa*P
prove h is constant: integration gives V the term h' x^(r+1)/(r+1), and
the x^(n+r) coefficient in E(P) is n*h'/(r+1), since deg_x P_y<=n-1.
Thus h'=0. No degree drop is handled
by specializing a generic-degree matrix: all arguments below use THIS W.
On C[y][x]/(W/h), let N=det M_V and
T=[x^(r-1)] adj(M_V)*1. Then

    N!=0, N'=Delta*T/h.                                (1)

Write f=P_x,g=P_y,u=Q_x,v=Q_y and R0=Res_x(P,Q).
The matrix identity

    (V,-W)=kappa*(DF)^(-1)*diag(a,b)*(P,Q)

has a polynomial multiplier with determinant ab*kappa in C*. Hence
(W,V)=(P,Q) as ideals. The two multiplication matrices, by Q modulo P
and by V modulo W/h, present the same finite C[y]-module S/(P,Q).
Their determinants R0,N are nonzero and differ only by a nonzero constant:
at every y=beta their valuations equal the length of this localized module
(Smith normal form). This includes the unit ideal, for which both norms
are nonzero constants. Thus

    N'/N=R0'/R0.                                      (2)

Now work over K=C(y). P is squarefree: a repeated factor over K would,
by monicity and Gauss's lemma, be a repeated source factor of P and make
both P_x,P_y vanish on a curve, contradicting the constant Jacobian.
Also gcd(P,Q)=1 since a shared source curve would make J vanish there.
Since W mod P=-b f Q, it follows that gcd(P,W)=1 in K[x].

Let L_P and L_W extract the top coefficient of a remainder modulo the
monic polynomials P and W/h, respectively. The exact source identity

    f V-g W=a*kappa*P

gives, in K[x]/(W), inverse(V)=f/(a*kappa*P).
All inverses here are in explicitly coprime finite algebras; the statement
also applies when W has persistent repeated factors.

The coprimeness of P,W gives the proper partial fraction decomposition

    f/(P W)=A/P+B/W,
    deg_x A<n, deg_x B<r,
    A=f/W mod P=-1/(b Q) mod P,
    B=f/P mod W.

The left side is O(x^(-r-1)), so has no x^-1 term. The right side has
x^-1 coefficient L_P(A)+L_W(B)/h. Therefore

    L_W(f/P)/h=L_P(1/Q)/b.                             (3)

The ordinary norm-differentiation identity, with D(P,Q)=kappa, gives
R0'/R0=kappa*L_P(1/Q). Combine (2)-(3) with the inverse of V:

    (Delta/h)*(T/N)
      =(b*kappa/h)*L_W(f/P)
      =kappa*L_P(1/Q)
      =R0'/R0=N'/N.

This proves (1). No generic squarefreeness of W, weight degeneration,
cofactor resonance, equilibrium enumeration, formal coordinate change,
or nonempty source zero-scheme is used. The old proof remains frozen
as a second derivation; none of its delicate steps are dependencies here.
The argument is rational over K only during the transfer; clearing N
gives the polynomial identity in C[y].

For the actual source scaling X=h^(1/r)x which makes the transported W
monic, V is transported with the factor h^(1/r). Its norm is h*N, and
the inverse's top remainder coefficient is (T/N)/h. Thus the transported
identity is N_new'=Delta*T_new, retaining the original cofactor determinant.

This removes the previously open polynomial norm quotient for ALL middle
coefficients. It provides no separated-frame selector, forbidden algebra
character, literal integrality, general bound r>=min(n,m), or JC2 inverse.
The already frozen exact verifier independently checks the norm identity,
generic and dropped degrees, repeated factors, mixed source coefficients,
and controls which deliberately fail the full-source hypotheses.
