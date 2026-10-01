# Complete quadratic-W source equilibrium constraint

1 October 2026. Controller candidate, frozen for a fresh Luna MAX audit.
Consumer W16_SCOPE_ASSEMBLY / U3. Unrestricted JC2 remains OPEN.

## Quantified claim and first remaining gap

Let P,Q in the actual S=C[x,y] be monic in x, of x-degrees n,m>=3,
with J=P_x Q_y-P_y Q_x=kappa in C*. Suppose
W=n P Q_x-m P_x Q has x-degree two. There are actual polynomial source
coordinates, preserving both x-degrees, in which the full Euler field is

    E=(alpha(y)x+d(y)) partial_x-(x^2+c(y)) partial_y,
    alpha=c'+lambda, lambda=(n+m)kappa, K=n m kappa^2.

Here kappa denotes the original Jacobian constant: the field and its two
cofactors are transported by conjugacy, even if an affine change rescales
the source volume. Put H=d^2+c alpha^2. Then H is nonzero,

    H divides H'+K alpha,   deg H<=deg alpha+1,

and at every exceptional vertical fiber alpha(beta)=d(beta)=0,

    c(beta)!=0, d'(beta)=0, alpha'(beta)!=0,
    -2 c(beta) alpha'(beta)=K.

Moreover c has even degree s>=6, deg d=3s/2-1, and deg H<=s.
There is no bound on n,m, their gcd, or the remaining even degree s.
The original literal R=C[P,Q] and K_source=Frac(R) remain unchanged as
abstract embedded algebras under the indicated source isomorphisms;
L_source=Frac(S) is transported by the same isomorphisms. The symbol K
above is a scalar determinant, not K_source.

Before this result, every quadratic-W coefficient system was open.
Afterward only the stated complete even-degree systems can occur under
n,m>=3. This is a source-derived necessary condition, not a classification,
a selector forcing W to be quadratic, or a terminating reduction.
The first gap is a uniform obstruction for all s>=6 using both full
polynomial eigenfunctions, or a lawful reduction decreasing source data.
No claim deg_x W>=min(n,m), inverse, or JC2 completion is made.

## 1. Actual source normalization and both outputs

The coefficient of x^(n+m-2) in W is m A_1-n B_1, where A_1,B_1 are
the next coefficients of P,Q. It vanishes because n+m-2>=4>2.
The shear x_old=x-A_1(y)/n, y_old=y has polynomial inverse
x=x_old+A_1(y_old)/n and determinant one. It depresses both monic
outputs and preserves their x-degrees, W-degree and J=kappa.
In particular deg_x P_y<=n-2 and deg_x Q_y<=m-2.

Write W=a(y)x^2+b(y)x+c(y), a!=0, and V=n P Q_y-m P_y Q.
For the full polynomial pair, direct differentiation gives

    V_x-W_y=lambda,
    E=V partial_x-W partial_y,
    E(P)=n kappa P, E(Q)=m kappa Q.

Integration yields V=(a'/3)x^3+(b'/2)x^2+(c'+lambda)x+d(y).
The x^(n+2) coefficient of E(P)=n kappa P forces a'=0;
then its x^(n+1) coefficient forces b'=0. Terms W P_y have x-degree
at most n, and the depressed P has no x^(n-1) term. Thus a,b are
constants. Translate x by -b/(2a), then use X=sqrt(a)*x, Y=y.
The conjugated field has the displayed form with quadratic coefficient
one; alpha=c'+lambda and the two eigenfunction cofactors are unchanged.
All these maps have explicit polynomial inverses, and monicity can be
restored by nonzero target rescalings without changing the eigenfunctions.
We retain the transported original outputs, not a newly fabricated pair.

If a later y normalization is needed, set y_old=t y+u and x_old=sqrt(t)x,
with t!=0. Then c_new=c(t y+u)/t, d_new=d(t y+u)/sqrt(t), and
alpha_new=c_new'+lambda. Thus any nonconstant c of degree s>=2 can
be made leading-monic with sign -1 and its y^(s-1) coefficient zero:
choose t with c_lead*t^(s-1)=-1, and then the translation u.
This is an affine source map, and each inverse composition for an eventual
inverse would be transported back by these explicit source maps.

## 2. Every equilibrium: no omitted root or selected fiber

The exact source identity d(P,Q) E=diag(n kappa,m kappa)(P,Q) holds.
At any equilibrium E=0 it forces P=Q=0. Differentiation there gives

    d(P,Q) dE=diag(n kappa,m kappa) d(P,Q).

The actual source Jacobian is everywhere invertible, also after every
coordinate change. Hence dE is similar to this diagonal matrix, and
its determinant is K!=0. This does not assume target surjectivity:
a zero-free field will be treated rather than assigned a fictitious root.

Suppose alpha is not identically zero. If H were identically zero,
then on alpha!=0 the graph x=-d/alpha would consist of equilibria,
with a zero tangent eigenvalue. This contradicts determinant K.
So H!=0. For any root beta of H with alpha(beta)!=0 there is exactly
one equilibrium on that fiber, x=-d/alpha, and direct substitution gives

    det(dE)=-H'(beta)/alpha(beta)=K.

Thus beta is a simple root and H'(beta)=-K alpha(beta).
If alpha(beta)=0 at a root of H, then d(beta)=0. The entire fiber
condition is x^2+c(beta)=0. A double root x=0 would make det(dE)=0,
so c(beta)!=0 and there are two distinct equilibria x=+/-sqrt(-c(beta)).
Their determinants are 2x(alpha'(beta)x+d'(beta)). Both must equal K,
which gives exactly the exceptional conditions in the statement.
Consequently alpha has a simple zero there, d has order at least two,
and H has exactly a double zero with leading coefficient c(beta)alpha'(beta)^2.
No other roots of H are possible.

Put G=H'+K alpha. At regular roots G vanishes; at an exceptional root
G vanishes to order at least two, since G'(beta)=2c alpha'^2+K alpha'=0.
Hence H divides G. In particular, if N=deg H>deg alpha+1, then G has
nonzero degree N-1<N, impossible. Therefore deg H<=deg alpha+1.
This also treats constant nonzero H without requiring an equilibrium.

For completeness, alpha/H has only simple finite poles. Their residues
are -1/K at a regular root and -2/K at an exceptional root. If N>=1,
the total is -N/K; equivalently its residue at infinity is N/K.
It cannot vanish. This independently exposes why discarding the infinity
term or one of the two vertical equilibria would give a false argument.

## 3. Low-degree c, including zero-free fields

If alpha=0 identically, c=-lambda y+c_0. If d=0 the zero set is a
curve, impossible. If d is nonconstant, at any root of d the two roots
of x^2+c either coincide (zero determinant) or have opposite determinants
2x d', so cannot both have determinant K. Hence d must be a nonzero
constant d_0. A polynomial shear eta=y+h(x), with
 d_0 h'-lambda h=x^2+c_0, gives E=d_0 partial_x+lambda eta partial_eta.
For a polynomial eigenfunction of cofactor rho, its highest x coefficient
f(eta) satisfies lambda eta f'=rho f. This requires rho/lambda to be
an integer. The required ratios n/(n+m), m/(n+m) lie strictly between
zero and one, contradiction.

In the remaining alpha!=0 cases with deg c<=1, the bound deg H<=1
forces d to be constant: a nonconstant d would contribute its uncancelled
even degree at least two. If c is constant, alpha=lambda. After translating x, a quadratic
polynomial shear of y changes E to lambda X partial_X+k_0 partial_eta.
If k_0=0 there is a curve of equilibria, impossible. Otherwise the highest
eta coefficient of any eigenfunction again forces rho/lambda to be an
integer, contradicting the two required ratios.

If c=c_1 y+c_0 with c_1!=0 and alpha!=0, the field has a unique
equilibrium (x_0,y_0). Set X=x-x_0, Y=y-y_0, beta=-c_1. Its form is

    E=alpha X partial_X+(beta Y-X^2-2x_0 X) partial_Y,
    {alpha,beta}={n kappa,m kappa}.

If alpha=beta, similarity to a scalar matrix forces x_0=0, and the
shear eta=Y+X^2/alpha diagonalizes E. If alpha!=beta and beta!=2alpha,
use eta=Y+2x_0 X/(alpha-beta)+X^2/(2alpha-beta).
The smaller cofactor then has only linear eigenfunctions in X,eta
(or their linear span in the equal case), so the corresponding output
has x-degree at most two, contradicting n,m>=3. All prior source shears
preserved x-degree. If beta=2alpha, the linear shear instead gives
E=alpha X partial_X+(2alpha eta-X^2) partial_eta. The coefficient of
X^2 in (E-2alpha)f is minus the coefficient of eta in f; no other
monomial contributes. Thus an eigenfunction of cofactor 2alpha has no
linear eta term, contradicting invertibility of d(P,Q) at the equilibrium.
This finishes every degree<=1 and alpha=0 case.

## 4. Uniform degree cancellation and the first even degrees

Let s=deg c>=2. Then deg alpha=s-1 and deg H<=s. The term c alpha^2
has degree 3s-2. Since H=d^2+c alpha^2, cancellation requires s to be
even and deg d=3s/2-1. This excludes all odd degrees at once.

For s=2, translate y and write c=-r^2 y^2+t, r!=0, alpha=-2r^2 y+lambda.
Cancellation forces, up to the harmless x->-x sign, d=-2r^3 y^2+r lambda y+e.
The coefficients of H from degree two down are

    -4e r^3+4r^4 t,  2lambda e r-4lambda r^2 t,  lambda^2 t+e^2.

If deg H=2, divisibility forces G=0. The two coefficient equations give
 t=K/(4r^2), e=0. Now H=K r^2(y-lambda/(2r^2))^2 and its double root
has alpha=d=0, but d'=-lambda r!=0, violating the individual vertical
condition. This is a useful control: the log-derivative identity alone passes.
If deg H=1, e=r t and t!=0, and H=-2lambda r^2 t y+lambda^2 t+r^2 t^2.
Writing G=(K/(lambda t))H gives K=-2lambda^2, impossible because
K/lambda^2=nm/(n+m)^2 is real in (0,1/4]. Constant nonzero H is impossible:
the two high coefficients would force t=e=0 and H=0. Thus s=2 is excluded.

For s=4, normalize c=-y^4+A y^2+B y+C, alpha=-4y^3+2Ay+L,
L=B+lambda and Delta=A^2+4C. Cancellation forces, up to sign,

    d=4y^5-4Ay^3-(2B+L)y^2+(A^2/2-2C)y+A L/2.

The coefficients (h_4,h_3,h_2,h_1,h_0) of H are exactly

    (-4lambda B, (B-lambda)Delta, Delta^2/4+2AB L,
     L(A Delta+2B L)/2, L^2 Delta/4).

If B!=0 then deg H=4 and G=0. Its leading coefficient forces K=-4lambda B,
and its next forces (B-lambda)Delta=0. B=lambda gives K/lambda^2=-4,
impossible. Otherwise Delta=0; the y coefficient forces AB(B-lambda)=0,
so A=C=0. The constant coefficient gives B(B+lambda)(B-3lambda)=0.
Since B!=0 the two remaining ratios K/lambda^2 are 4 and -12, also impossible.
If B=0, Delta=0 would give H=0. For Delta!=0 we have deg H=3 and
G=(4K/(lambda Delta))H. Comparing the y^2 coefficients forces
K=-3lambda^2, again impossible. This covers all s=4 coefficients.
Therefore every quadratic-W actual source under n,m>=3 has even s>=6.

## Evidence and surviving scope

verify_quadratic.py independently expands both exact coefficient identities,
checks the full field on an actual Keller automorphism, and distinguishes
the false double-fiber scalar control from the true two determinants.
It verifies universal algebraic formulas; bounded controls are not the proof.
All even s>=6 and both full polynomial eigenfunctions remain in the residual.
A shear suggested by the leading square-root expansion is not yet a reduction:
swapping axes can destroy monicity. No source-degree decrease is claimed.
Next: seek an unbounded two-output eigenfunction obstruction or a lawful
reduction; do not build a chain of coefficient-degree experiments.
