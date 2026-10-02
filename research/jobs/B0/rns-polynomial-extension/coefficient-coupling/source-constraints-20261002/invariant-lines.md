# An actual invariant affine line forces a Keller inverse

Controller proof candidate; fresh independent Luna review pending.
Base: 065cb2dc10d97ac64b7f9104847d14a547de97df.
Observed tracked patch is empty, SHA256
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.

## Quantified source statement

Let P,Q in S=C[x,y] satisfy J(P,Q)=kappa!=0, and let d,e be positive
integers. Define the actual polynomial pullback of weighted Euler:

    E=(d P Q_y-e Q P_y) partial_x
        -(d P Q_x-e Q P_x) partial_y.

Thus EP=d*kappa*P, EQ=e*kappa*Q. If E preserves one actual affine
source line, then (P,Q) is a polynomial automorphism. This statement
does not assume the literal rectangle, primitive Hamiltonian, finite
normalizer, or any bound on the Keller extension degree.

The terminal theorem used is Gwozdziewicz, Injectivity on one line,
arXiv:alg-geom/9305008v1, Theorem 1.1, p.1; its proof on pp.1-2 was read.
Local primary PDF: literature/gwozdziewicz-1993-injectivity-one-line-v1.pdf,
SHA256 4cce6a7334640ea47036b1fb8c676e28da7946dbd15d0a48868b30d94c68585a.
Source: https://arxiv.org/abs/alg-geom/9305008 .
The cited theorem requires a characteristic-zero polynomial plane Keller
map injective on an actual affine line. Every hypothesis is checked below.

## Restriction of the actual vector field

A determinant-one affine source change puts the preserved line at x=0.
Its Jacobian stays kappa, and the cofactor identities are transported.
Write E|_(x=0)=g(t) partial_t, with t=y and g in C[t]. Put
p(t)=P(0,t), q(t)=Q(0,t). Then

    g p'=d*kappa*p, g q'=e*kappa*q.                 (1)

If g=0, (1) makes p=q=0; both target differentials kill the line tangent,
contradicting the invertible Jacobian. If g is a nonzero constant,
comparison of polynomial degrees in (1) again makes p=q=0. Thus
g has positive degree.

At every root t_i of g, the full source field E vanishes. The cofactor
equations force P=Q=0 there. Differentiating EP=d*kappa*P and
EQ=e*kappa*Q at that zero, the independent covectors dP,dQ diagonalize
the linearization, with eigenvalues d*kappa and e*kappa.
The line tangent is invariant, so

    g'(t_i) is either d*kappa or e*kappa.           (2)

In particular all roots of g are simple. If deg g>=2, partial fractions
of 1/g give

    sum_i 1/g'(t_i)=0,                             (3)

by comparing the coefficient of 1/t at infinity. But (2) makes this sum
(n_d/d+n_e/e)/kappa, with nonnegative integers n_d,n_e and n_d+n_e>0.
It cannot vanish. Hence g=lambda*(t-t_0), with lambda=d*kappa or e*kappa.

At t_0 the invertible Jacobian makes the image of the line tangent
nonzero. Thus at least one restricted component has a nonzero linear
term. Its equation (1) forces its cofactor to equal lambda, and comparison
of coefficients then makes the entire component c*(t-t_0), c!=0.

Therefore (P,Q)|_(x=0) is injective: at least one component is affine
with nonzero slope. Gwozdziewicz Theorem 1.1 applies to this actual source
line and proves polynomial automorphy. No abstract or normalized curve
has been substituted for the line.

## Consequence for the general primitive-H source

In the common-gap primitive-H class, the source field is

    E=a X_W+L0, a!=0,
    L0=eta_x*x*partial_x+eta_y*y*partial_y,
    X_W=W_y*partial_x-W_x*partial_y,

with EP=d*kappa*P, EQ=e*kappa*Q and d,e positive.
If W(0,y) is constant, E(x)|_(x=0)=a W_y(0,y)=0; the actual line x=0
is invariant. If W(x,0) is constant, the line y=0 is invariant instead.
Thus every NONINVERSE source in this class must satisfy

    W(0,y) nonconstant and W(x,0) nonconstant.      (4)

Both restrictions are on the original source axes. In particular W has
at least one positive-degree pure x term and one positive-degree pure y
term. Since no pure x or pure y monomial has L0 weight kappa under the
common-gap rates, both also survive in C0=(L0-kappa)W.

This is stronger than merely requiring C0 to depend on both variables:
its restrictions to both axes must be nonconstant. It excludes an
invariant-line mechanism uniformly; it does not prove the axes invariant,
exclude all remaining W polynomials, or construct an inverse for the
unrestricted target. All primitive-H and JC2 parent claims remain open.

## First remaining implication

The complete source constraints must now force a preserved affine line,
another lawful reduction, or an independent contradiction. A Darboux
curve is not an affine line. The source-ring distinction remains essential:
membership in C[W,A,B] does not imply membership in C[P,Q].
