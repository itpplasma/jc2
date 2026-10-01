# Full-source norm equality in every Wronskian degree

1 October 2026. Controller candidate; fresh independent Luna MAX review pending.
Consumer W16_SCOPE_ASSEMBLY / U3. Unrestricted JC2 remains OPEN.

## Claim and exact gain

Let P,Q in the ACTUAL S=C[x,y] be monic in x of positive degrees n,m,
with J=P_x Q_y-P_y Q_x=kappa in C*. Put
W=n P Q_x-m P_x Q and V=n P Q_y-m P_y Q. Assume r=deg_x W>=1.
Its leading coefficient h is a nonzero constant: V_x-W_y=(n+m)kappa
and E(P)=n*kappa*P make the x^(n+r) coefficient n*h'/(r+1), whereas
W*P_y has degree at most n+r-1; hence h'=0. This is the reviewed
source leading-coefficient argument, also valid when an output degree is one.
Let M_V act on C[y][x]/(W/h), and set

    N=det M_V,
    T=[x^(r-1)] adj(M_V)*1,
    Delta=nm kappa^2.

Then the stronger exact identity is

    N!=0, N'=Delta*T/h.                                (A)

This uses W/h as an auxiliary finite-algebra polynomial, WITHOUT rescaling
the field. Its equilibrium determinant is Delta/h for (V,-W/h).
For the actually conjugated monic-W field of the preceding packet, (A)
reads N'=Delta*T with its retained original cofactor determinant.
Consequently nonconstant N has deg T=deg N-1; constant N forces T=0.
All middle coefficients, repeated components, zero-free cases and Laurent
tails are retained. There is no bound on n,m,r,gcd or coefficient degrees.

Before: only N divides N'-Delta*T/h was proved for general W; a polynomial
quotient remained. After: the COMPLETE joint polynomial source annihilates
that quotient. This is not an integrality or forbidden-character producer,
and supplies neither a general low-W bound nor a separated-frame selector.

The sole actual source change used in the proof is the target linear shear
(P,Q)->(P,Q+tP), t in C; it has inverse (r,s)->(r,s-tr) and preserves literal
R=C[P,Q], S, and both fraction fields. The Euler weight degeneration below
is an auxiliary algebraic family on this SAME source, not a new Keller map
or a transport of outputs through a singular coordinate change.

## 1. A weight-independent obstruction

Allow arbitrary nonzero scalar weights a,b, and define

    W_ab=a P Q_x-b P_x Q, V_ab=a P Q_y-b P_y Q,
    E_ab=(V_ab,-W_ab), Delta_ab=ab kappa^2.

Write f=P_x, g=P_y, u=Q_x, v=Q_y. The source differential DF has
constant determinant kappa, and

    E_ab=kappa*(DF)^(-1)*diag(a,b)*(P,Q).

The multiplier matrix has determinant ab*kappa, a unit. Hence
(W_ab,V_ab)=(P,Q) as ideals. This ideal is reduced and zero-dimensional
(or the unit ideal), since the source Jacobian is invertible at every zero.
Sections 1-3 need only a nonzero constant x-leading coefficient of Q;
they therefore apply to the intermediate Q+tP even without scalar monic normalization.

Put D_ab=W_ab,x V_ab,y-W_ab,y V_ab,x. A direct matrix calculation gives

    D_ab-Delta_ab=V_ab*phi_ab mod W_ab,
    phi_ab=(a-b)(f_x v-g_x u)+(V_ab/kappa)(f_x u_y-g_x u_x).       (1)

For clarity: differentiate DF*E_ab=kappa*diag(a,b)*(P,Q), put
C_i=(DF)^(-1)*partial_i DF, and use tr C_i=0. Modulo W_ab,
dE_ab=A-V_ab C_x, with A=(DF)^(-1)*kappa*diag(a,b)*DF.
The two-by-two determinant gives (1), because
tr(A C_x)=(a-b)(f_x v-g_x u) and det C_x=(f_x u_y-g_x u_x)/kappa.

Whenever W_ab has positive x-degree and constant leading coefficient h_ab,
the universal norm differentiation lemma gives

    Theta_ab=N_ab'/N_ab-(Delta_ab/h_ab)*T_ab/N_ab
            =[x^-1] phi_ab/W_ab.                       (2)

Indeed the x^(r_ab-1) remainder functional modulo W_ab/h_ab satisfies
L(F)/h_ab=[x^-1] F/W_ab for every polynomial F. The identity specializes
to persistent repeated W_ab factors; no simple-root assumption is made.

Let H=f_x/f, z=g/f, S0=u/f. These are rational functions on the SAME source.
Jacobian differentiation, f_y=g_x, and fv-gu=kappa imply

    V_ab=z W_ab+a*kappa*P/f,
    W_ab,x=H W_ab+f^2[(a-b)S0+(a P/f)S0,x],
    f_x v-g_x u=kappa H-f^2 S0 z_x,
    f_x u_y-g_x u_x=-kappa H^2-f^2 z_x S0,x.

Substitute these four identities into (1). Exactly,

    phi_ab/W_ab = kappa[(a-b)H-(a P/f)H^2]/W_ab
                  -z H^2-z_x W_ab,x/W_ab+H z_x
                  -(z/kappa) f^2 z_x S0,x.              (3)

At x=infinity, P/f=O(x), H=O(x^-1), z=O(1), z_x=O(x^-2).
For every positive degree W_ab the first four terms of (3) have NO
x^-1 coefficient. Therefore

    Theta_ab=Omega(P,Q):=-(1/kappa)[x^-1](z f^2 z_x S0,x).       (4)

This holds separately for each admissible degree, including a degree drop
at a*m=b*n; it is NOT a specialization of a generic-degree trace there.
It also shows Omega(P,Q+tP)=Omega(P,Q): S0 changes only by the constant t.

## 2. The norm is the source zero-scheme determinant

Let R0=Res_x(P,Q), a nonzero polynomial in y. For every admissible nonzero
weight pair, N_ab is a nonzero constant multiple of R0. Both multiplication
matrices present the SAME finite C[y]-module S/(P,Q), by the ideal equality.
More explicitly, at every y=beta the valuation of either determinant equals
the length of that localized module (Smith normal form over C[y]_(y-beta)).
All valuations agree; therefore the two polynomials differ by a nonzero
constant. Empty zero-schemes give two nonzero constants, not fictitious roots.
The statement holds over C(a) as well, treating a as independent of y. Thus

    N_ab'/N_ab=R0'/R0.                                  (5)

## 3. Degenerate one weight, keeping every algebra block

P is squarefree over K=C(y): a repeated factor would make both its partial
derivatives vanish on a source curve, contradicting J=kappa. Monicity excludes
vertical factors. Hence gcd(P,f)=1 over K. Choose a constant t so that
Q0=Q+tP has nonzero constant x-leading coefficient and gcd(Q0,f)=1 over K.
Only finitely many constants are forbidden, by evaluation at the finitely
many distinct roots of f. If f is constant there is no restriction from f.
Q0 is also squarefree over K and gcd(P,Q0)=1, by the same source Jacobian.
This shear preserves R0 exactly and Omega by (4).

Use b=1 and let a be a formal parameter tending to zero, with this fixed Q0.
For generic a, W_a has degree n+deg_x Q0-1 and constant leading coefficient;
the limit W_0=-f Q0 has that SAME degree and nonzero leading coefficient.
The coprime factors f,Q0 split the finite algebra over K[[a]] into two
blocks by Hensel lifting. The f-block may be nonreduced. On it
V_0=-g Q0 is a unit, since -g Q0,x=kappa modulo f. Its inverse and its
residue functional remain regular in a, so multiplication by a*kappa^2
makes the entire block contribution tend to zero.

Every root alpha of Q0 is simple, with f(alpha) and P(alpha) nonzero.
The corresponding root of W_a is

    x_alpha(a)=alpha+a P(alpha)/f(alpha)+O(a^2).

At that root,

    W_a,x=-f(alpha) Q0,x(alpha)+O(a),
    V_a=a*kappa*P(alpha)/f(alpha)+O(a^2).

Consequently its contribution to a*kappa^2 times the unnormalized residue
functional tends to -kappa/(P(alpha) Q0,x(alpha)). Summing ALL blocks gives

    lim_(a->0) (a*kappa^2/h_a)*T_a/N_a
      =-kappa*sum_(Q0(alpha)=0) 1/(P(alpha) Q0,x(alpha))
      =R0'/R0.                                         (6)

The last equality is the ordinary universal norm derivative for multiplication
by P modulo the monic scalar normalization of Q0: J(Q0,P)=-kappa. Its norm
differs from Res(P,Q0)=R0 only by a nonzero constant. This is over K, without
a claim that those generic roots are polynomial coordinates or boundary primes.

By (2), (4), (5), Theta_a=Omega(P,Q0) is independent of a. Equation (6)
forces Omega(P,Q0)=0, hence Omega(P,Q)=0. Apply (2) separately to the
original weights n,m and original degree r to prove (A).

## Scope, falsifier and next obligation

The limit includes a persistent repeated f-block and a possibly empty source
zero-scheme. The finite-algebra functional, not individual Puiseux roots of
that repeated block, supplies regularity. The cofactor family stays on the
full original polynomial pair throughout. No surjectivity is used.

An exact Keller pair with constant leading coefficients and positive W-degree
violating (A) refutes the theorem. Non-Keller vector fields with the same
divergence or a unit Jacobian ideal are not such falsifiers.
For example W=x^2(x-1), V=x+1 has constant divergence one, no equilibria,
N=2,T=1, and a nonzero quotient for every nonzero chosen Delta. It lacks
the complete polynomial source pair and shows why divergence and equilibrium
data alone do not prove (A).

The next JC2 obligation is still a source-global contradiction or lawful
terminating reduction for general mixed coefficients. Exact trace coherence
does not by itself construct a forbidden character or the four inverse identities.
