# Trace-orthogonal channels, legal degree descent, and the normalization endgame

Status: AUTHOR-PROOF for the algebraic statements below, independent review required. The cited Formanek automorphism theorem is used only at its exact published implication. This note does not close the surviving nondivisible-degree case.

## 1. Exact trace orthogonality of the Faber basis

Retain the legal monic frame of note 03:

    P=y^d+a_(d-1)(x)y^(d-1)+...+a_0(x),
    S=P^(1/d),
    Phi_m=(S^m)_+.

Put `p=P`, `F=C(p,x)` and let the trace be from `L=C(x,y)` to F. Then for every m>=0,

    Tr(Phi_m) = d*p^(m/d)   if d divides m,
                0           otherwise.                 (1)

Proof. For `f(Y)=P(x,Y)-p`, the standard residue formula for a polynomial A of degree <infinity is

    Tr(A)=-Res_(y=infinity) A(y) f_y/f dy.

In the formal coordinate S at infinity, `P=S^d` and

    f_y/f dy = d*S^(d-1)/(S^d-p) dS
             = d*S^-1 sum_(k>=0) p^k S^(-dk) dS.      (2)

Write `Phi_m=S^m-T_m`, with `T_m=O(S^-1)`. The tail T_m times (2) has no `S^-1 dS` coefficient. The term S^m contributes exactly when m=dk, and its residue is `-d p^k`. The outside minus sign gives (1).

Thus the residue-class decomposition from note 03,

    C(T)=H_0(T^d)+sum_(r=1)^(d-1) T^r H_r(T^d),

has the canonical trace interpretation

    Tr(Q)=d H_0(p).                                    (3)

The `r=0` channel is therefore not an arbitrary normalization choice: it is exactly `(1/d)Tr(Q)`. The legal target shear

    Q <- Q-(1/d)Tr(Q)|_(p=P)

removes it and leaves

    Tr(Q)=0,
    C(T)=sum_(r=1)^(d-1) T^r H_r(T^d).                (4)

This agrees with U2's trace identity but now packages every p-row at once.

## 2. Generic linear direction and total-degree control

Choose the linear source direction generically so that it is simultaneously noncharacteristic for the top homogeneous parts of P and Q. After a nonzero constant scaling and the legal depression used in note 03,

    d=deg P=deg_y P,
    e=deg Q=deg_y Q,

and P is monic in y. Its coefficient of `y^(d-j)` has x-degree at most j. The recursive equation `S^d=P` then gives

    deg_x s_j <= j+1

for the coefficient `s_j(x)y^-j` of S. Hence every factor of S has total degree at most one in the induced filtration, and

    deg Phi_m = m.                                     (5)

In particular the largest exponent m occurring in C is exactly e.

If d divides e, say e=kd, then

    Phi_e=(S^e)_+=P^k.                                 (6)

The coefficient of Phi_e in Q is a complex scalar by note 03. Therefore the legal target shear

    Q <- Q-c_e P^k                                    (7)

strictly lowers the ordinary total degree of Q. The symmetric statement holds after exchanging P,Q when e divides d.

Consequently a counterexample minimal for the well-founded quantity `deg P+deg Q` under legal target shears must have

    d does not divide e,   e does not divide d.         (8)

This is a direct all-input composition of the Faber last-row theorem with legal ordinary degree descent. It does not prove that (8) is impossible.

At this point the independently reviewed U3/U5 reduction on main can be used as a secondary handoff: a degree-minimal nontriangular survivor satisfying (8) is driven to U5's exact rectangular residual RNS under its stated guards. No RNS normal form was assumed in deriving (1)-(8), and RNS remains OPEN.

## 3. The intermediate hypersurface attached to the whole last row

There is another exact way to state the remaining obstruction. Put

    A=C[x,y],       R0=C[x,p],       p=P,
    B=C[x,P,Q] subset A.                              (9)

Because P is monic in y, A is a free R0-module of rank d with basis `1,y,...,y^(d-1)`. The whole-mate theorem of note 01 proves

    Frac B=Frac A=C(x,y).                              (10)

Moreover Q is integral over R0 and is primitive over `C(p,x)`. Let

    mathcalR(X,U,V) in C[X,U,V]

be its monic degree-d minimal relation in V, chosen so

    mathcalR(x,P,Q)=0.                                (11)

Then

    B = C[X,U,V]/(mathcalR),                          (12)

and A is its finite birational normalization. The inclusion is represented over R0 by the transition matrix C of note 01; its determinant is the polynomial index I. Thus

    I in C[x,p],
    I is a unit  <=>  B=A.                            (13)

The implication to the terminal theorem is exact. If B=A, then

    C[P,Q,x]=C[x,y].                                  (14)

Formanek's automorphism theorem says that a Keller endomorphism for which adjoining one polynomial W to the target ring gives the full polynomial ring is already an automorphism. Applying it with W=x to (14) gives

    C[P,Q]=C[x,y].                                    (15)

Reference: E. Formanek, *Two notes on the Jacobian Conjecture*, Arch. Math. (Basel) 49 (1987), Theorem 1; the same statement is reproduced as Theorem 2.1 in V. Moskowicz, *A special case of the two-dimensional Jacobian Conjecture*.

Hence in this legal monic frame

    unrestricted JC2 for the given pair
      <=> I is a nonzero constant.                    (16)

The reverse implication in (16) is immediate for an automorphism because (13) has B=A.

## 4. The hypersurface Jacobian factor and the determinant identity

Differentiate (11) in the original source variables. With subscripts denoting the three independent variables X,U,V,

    mathcalR_X + mathcalR_U P_x + mathcalR_V Q_x =0,
    mathcalR_U P_y + mathcalR_V Q_y =0.               (17)

Solving by the Keller determinant `P_x Q_y-P_y Q_x=kappa` gives a single polynomial H in A:

    mathcalR_X(x,P,Q) = kappa H,
    mathcalR_U(x,P,Q) = -Q_y H,
    mathcalR_V(x,P,Q) =  P_y H.                       (18)

Since `(P_y,Q_y)=A`, the pullback to A of the complete hypersurface Jacobian ideal is exactly `(H)`.

The norm-index identity of note 01 now becomes, in the monic frame,

    Norm_(L/C(p,x))(H)=I^2.                            (19)

Indeed note 01 gives `Norm(mathcalR_X(x,p,Q))=kappa^d I^2`, and `mathcalR_X=kappa H`.

Equations (13),(18),(19) give equivalent terminal criteria:

    I unit
    <=> H unit
    <=> B is normal
    <=> B=A
    => Keller automorphism.                            (20)

Here is the only nontrivial direction in the middle. B is a two-dimensional hypersurface, hence S2. If H is a unit, (18) makes B smooth, hence normal. Conversely, if H is a nonunit, its zero set in the finite normalization Spec A has dimension one; by (18) its finite image lies in the singular locus of B. Thus B fails R1 and cannot be normal. Finally a normal B has to equal A because A is the finite birational normalization.

So the whole-row determinant has not merely produced another identity: its exact terminal missing statement is

    boxed: prove that the polynomial index I has no zero divisor.          (21)

Any proof of (21), in one legal generic monic direction, closes JC2 through (13)-(15).

## 5. Why unramified normalization alone does NOT prove (21)

The Keller equation does give a tempting extra fact:

    Omega_(A/B)=0.                                    (22)

Indeed in relative differentials `dx=dP=dQ=0`; hence `P_y dy=Q_y dy=0`, and `(P_y,Q_y)=A` forces `dy=0`.

But the inference

    finite birational + normalization + unramified => isomorphism

is false. A literal two-dimensional control is

    A0=C[s,t],
    u=s^2-1,
    v=s(s^2-1),
    B0=C[u,v,t]
      =C[U,V,T]/(V^2-U^2(U+1)).                       (23)

A0 is the normalization of B0, finite and birational. It is unramified over B0 because

    du=2s ds,
    dv=(3s^2-1)ds,

and `gcd(2s,3s^2-1)=1`; dt is already in B0. Nevertheless B0 is nonnormal along U=V=0. Over `C[u,t]`, the bases `(1,s)` and `(1,v)` have transition determinant

    I0=u,                                               (24)

which is not a unit. Geometrically the two divisors s=1 and s=-1 are glued along the same conductor curve. This is exactly the kind of multi-branch gluing that a proof of (21) must exclude using more than local unramifiedness.

Control (23) is not a Keller pair: its displayed target generators depend only on s in the nontrivial direction. It falsifies only the normalization shortcut, not (21) under the full polynomial Keller hypotheses.

## 6. Interface with U2 and the remaining target

The Faber theorem plus (1)-(4) removes arbitrary coefficient denominators and arbitrary p-row count in the monic frame. The survivor is finite but still coupled: at most d-1 nonzero residue channels `H_r`, equivalently a possibly nonunit index I / codimension-one gluing divisor H.

U2 BP can consume a survivor only after its literal signed-row divisibilities have been proved. Neither trace orthogonality nor I being nonconstant supplies those divisibilities. Likewise the abstract node control shows why a purely local inverse-different or unramified-normalization argument cannot remove I.

The next positive target is therefore sharper than the previous `arbitrary rank` wording:

1. prove that a nonconstant I forces an actual U2 one-unsaturated-row configuration or a U2 repeated-block configuration; or
2. prove directly that a conductor/gluing divisor `H=0` produces an actual forbidden nonproper graph / contracted attachment; or
3. show that every minimal nonconstant-I configuration admits a legal source or target move lowering `deg P+deg Q`.

Until one of these is supplied, the terminal verdict remains OPEN.
