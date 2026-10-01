# Global leading cofactor constraint

Controller proof packet, 1 October 2026. JC2 remains open.
Base: 7fc49a03edc4e4929e04de5c09b5a60d519581a3.
Owner: W16_GLOBAL/algebra/global-obstruction-descent; consumer U3.

## Claim and mathematical limit

Put X_H=H_y partial_x-H_x partial_y and E=X_H+lambda x partial_x.
Assume lambda!=0, deg H=d>=3, and a nonconstant polynomial F satisfies
E F=rho F with rho/lambda in the real interval (0,1).
Write H_d=h^s, absorbing a nonzero scalar, where h is homogeneous
and the gcd of its linear-factor multiplicities is one; put D=deg h.
Then h has at most two distinct linear factors. If it has two, their
multiplicities are unequal.

This is a necessary condition, not a polynomial inverse theorem. The
one-line and unequal-two-line cases remain, and no lawful source or target
degree reduction has been constructed. No novelty claim is made.

## Homogeneous kernel

For nonzero rational homogeneous G of degree M, X_h G=0 forces its
gradient to be proportional to the gradient of h. Euler's equations give

    dG/G=(M/D) dh/h, hence d(G^D/h^M)=0.

Thus G^D=c h^M. At every factor L_i of multiplicity m_i,
D v_i(G)=M m_i. Since gcd(m_i)=1, D divides M, including negative M.
Therefore G=c' h^(M/D). The case M=0 gives a constant. For polynomial
G of positive degree, the exponent is a positive integer.

Let N=deg F. Its top equation is X_(h^s) F_N=0, so F_N=c h^a,
a>=1 and N=aD.

## Track all lower Hamiltonian terms

Use the degree completion consisting of sums of rational homogeneous
terms whose integer degrees are bounded above and tend downward. Set

    K=H^(1/s)=h(1+(H-h^s)/h^s)^(1/s).

The binomial series and all integer powers K^b are defined degreewise.
Their leading terms are h^b, and every coefficient has poles only on h.
They obey X_H K^b=0 and E K^b=lambda x partial_x K^b, of degree at
most bD. Formal changes here are identities, not source coordinates.

Subtract cK^a from F. Maintain R=F-L, where L is the finite sum of
the normalizers already subtracted. Crucially R is not an eigenfunction:

    E R=rho F-E L.

The right side has degree at most N. If R has top degree M>N-d+2,
its only term in degree M+d-2>N is X_(h^s) R_M. Hence this is zero,
and the homogeneous kernel lemma gives R_M=c_M h^b. Subtract c_M K^b
and decrease M. Every subsequent bD is strictly less than N.
After finitely many steps R has degree at most M0=N-d+2.

At degree N, only the original cK^a contributes from E L. Consequently

    X_(h^s) R_M0=c h^(a-1)(rho h-lambda a xh_x).

The zero component is allowed. Set U=R_M0/(c h^(a-s)); its degree
is two and its poles are only on h. The equation becomes

    s X_h U=rho h-lambda a xh_x.                 (1)

## Rational quadratic cohomology

Suppose X_h U=A h+B xh_x with U rational homogeneous of degree two,
poles only on h. Since X_h(xy)=D h-2xh_x, set T=U+(B/2)xy. Then

    X_h T=C h, C=A+BD/2.                       (2)

T has no pole on any factor of h. To check this, take linear coordinates
(z,v) with that factor z and multiplicity m. Locally the leading terms
are h=c z^m v^(D-m), T=t z^(-k) v^(2+k), k>0. Up to the nonzero
coordinate determinant, the lowest z term of X_h T has coefficient
-ct(Dk+2m) and order m-k-1. This is nonzero and cannot match C h of
order m. Thus T is a polynomial quadratic.

X_T is a trace-zero linear vector field, and X_T h=-C h. Each distinct
factor line of h is therefore invariant. Three invariant lines force
its matrix to be scalar; trace zero forces zero and C=0.

For two lines, use their linear coordinates. The matrix is diagonal
with entries alpha,-alpha, and on h=L1^p L2^q its eigenvalue is
alpha(p-q). Equal multiplicities imply C=0. Primitivity then implies
p=q=1, D=2. Unequal multiplicities permit arbitrary C.

In (1), C=(rho-lambda aD/2)/s. Three lines imply D>=3 and C=0,
so rho/lambda=aD/2>=3/2, impossible. Equal two lines imply D=2,
so rho/lambda=a>=1, also impossible.

## Actual source and unresolved repair

For an unchanged Keller pair J(P,Q)=kappa!=0, let n=deg_x P,
m=deg_x Q, W=nP Q_x-mP_x Q, V=nP Q_y-mP_y Q. The exact identities

    E=V partial_x-W partial_y,
    div E=(n+m)kappa=lambda,
    E P=nkappa P, E Q=mkappa Q,
    H_x=W, H_y=V-lambda x

put both outputs under the claim whenever deg H>=3. In generic affine
source coordinates n=deg P and m=deg Q; if P_N=c h^a and Q_M=c' h^b,
then n=aD, m=bD. The two equations at the first cofactor row are dependent:

    s X_h U_P=a(D kappa h-lambda xh_x),
    s X_h U_Q=b(D kappa h-lambda xh_x).

Thus repeating that row with both outputs adds no restriction. There is
an exact nonconstant rational first integral I=Q^a/P^b, with
J(P,I)=a kappa Q^(a-1)P^(-b)!=0. Its lower terms, and the full source
Jacobian, must supply any further obstruction.

If a divides b, Q-cP^(b/a) is a lawful degree-lowering target shear;
the symmetric case is analogous. In general Q^a-cP^b is not a target
automorphism. No degree-divisibility proof or reduction is supplied.

An exact survivor of the abstract hypotheses is

    H=x^2 y-3xy, lambda=2,
    E=(x^2-x) partial_x+(3-2x)y partial_y,
    F=x^2 y, E F=F.

It has h=x^2y and two unequal lines. It is not an actual Keller pair.
Any next claim must use two independent outputs and the complete
constant-J identity to overcome this survivor; repeating (1) cannot.

## Affine field gives an explicit inverse

If deg H<=2, E=Az+b is affine and tr A=lambda!=0. If det A=0,
A has distinct eigenvalues 0,lambda. After an affine source change,
E=delta partial_u+lambda v partial_v. A polynomial eigenfunction of
cofactor rho has coefficients f_j(u) satisfying

    delta f_j'+(j lambda-rho)f_j=0.

The highest u coefficient of a nonzero f_j forces rho=j lambda,
contradicting 0<rho/lambda<1. Thus A is invertible.

At its unique zero z0, P=Q=0. Differentiating the eigen-equations and
using J!=0 shows A is similar to diag(rho,sigma). Choose affine source
coordinates u,v in which E=rho u partial_u+sigma v partial_v, and
order the two outputs so rho<=sigma. Their ratio is positive rational.

If rho<sigma, all monomials in the smaller-cofactor output force
P=A0 u. The other output is Q=B0 v+C0 u^j when j=sigma/rho is an
integer; otherwise the C0 term is absent. J!=0 forces A0 B0!=0.
The inverse is

    u=P/A0, v=(Q-C0(P/A0)^j)/B0.

Both compositions are identities by substitution, followed by the
inverse affine source map and any output swap. If rho=sigma, P,Q are
linear in u,v with nonsingular coefficient matrix, so the linear inverse
has both compositions. No generic-fibre or properness premise is used.

Consequently every hypothetical noninverse Keller pair has deg H>=3;
its common primitive leading form is one line or two unequal lines.
This is a complete residual partition, not an inverse on its complement.

## Exact first integral and reduced cancellation

In a generic affine frame write P_top=p h^a, Q_top=q h^b, with p,q!=0.
Let g=gcd(a,b), alpha=a/g, beta=b/g, L=lcm(a,b). The minimal-power
first integral I=Q^alpha/P^beta is nonconstant, with

    E=Dg P^(beta+1)Q^(1-alpha) X_I,
    J(P,I)=alpha kappa Q^(alpha-1)P^(-beta)!=0.

Its degree-zero leading term is c0=q^alpha/p^beta. Let G be the first
nonconstant homogeneous term of I-c0, in the same completion. The
multiplier above has degree (a+b)D and top coefficient
Dg p^(beta+1)q^(1-alpha). Comparing its nonzero Hamiltonian gradient
against E_top=X_(h^s) gives

    k=a+b-s>0,
    G=C h^(-k),
    C=-s/[k Dg p^(beta+1)q^(1-alpha)].

Indeed degree(X_G)=deg G-1 fixes deg G=-kD, and the gradient identity
integrates to the displayed power; the integration constant is absent
because this degree is negative.

F=Q^alpha-c0 P^beta is a nonconstant polynomial and satisfies

    F_top=p^beta C h^(L-k),
    E F=LD kappa F, J(P,F)=alpha kappa Q^(alpha-1),
    1<=k<=L-1, gcd(F,PQ)=1.

Nonconstancy follows from its nonzero Jacobian with P. Coprimeness
follows from gcd(P,Q)=1, itself forced by J!=0. These are exact identities
of the complete pair, not a polynomial target-coordinate construction.
For alpha,beta>=2, the cofactor ratio L/(a+b)=g alpha beta/(alpha+beta)
is greater than one (the smallest coprime pair is 2,3). Therefore the
abstract theorem's interval (0,1) cannot be applied to F in precisely
the nondivisibility cases. Neither k nor L is proved to decrease under
a lawful transformation. The uniform degree-reduction bridge remains open.
