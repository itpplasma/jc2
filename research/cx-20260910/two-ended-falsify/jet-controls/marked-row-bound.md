# What a nonzero marked derivative actually bounds

AUTHOR DERIVATION, independent review pending. This is a bounded control and
a necessary consequence, not residual exclusion or a JC2 solution.

Use the finite order O in B=C[x] over R=C[X], X=x^L from ../finite-order.md.
Suppose original polynomial descent supplies f=P(x,0), with
X^p f in O and f'(0) nonzero. Then

    d=dim_C(B/O) <= Lp(L-1)/2,
    conductor exponent c <= Lp(L-1).                         (1)

If the nonzero derivative is instead Q_x(0,0), replace p by q. The constant
Jacobian at the origin guarantees at least one of these alternatives. These
bounds apply to the finite order already known to have conductor supported
at zero; they do not identify its displayed equations with a presentation
of the selected component.

Proof. Complete at zero and put h=X^p(f-f(0)). Then h belongs to the completed
order and has x-adic order a=Lp+1. Its initial coefficient is nonzero and
gcd(L,a)=1. Every valuation in the numerical semigroup <L,a> is therefore
realized by a monomial in X and h. Its conductor is (L-1)(a-1), and its number
of gaps is (L-1)(a-1)/2. Successively subtracting elements with matching
leading coefficients, and using completeness, proves that every series of
order at least that conductor lies in C[[X,h]]. The same subtraction shows
that the quotient by this subring is spanned by its gap monomials. Inclusion
C[[X,h]] in completed O proves (1). This proof gives bounds even without
asserting that this subring has no further valuations.

For an independent length calculation, the L conjugates of h are
x^(Lp)(f(zeta x)-f(0)), zeta^L=1. Each pairwise difference has order Lp+1.
Thus their discriminant has X-adic order (L-1)(Lp+1); relative to the
normalization discriminant of order L-1 the index is Lp(L-1)/2. In fact the
bound is sharp for this two-generator suborder.

Combining (1) with the established accounting identity only gives

    e >= N-(L-1)(Lp+1),

as well as e>=0. It is a lower bound for the missing contribution, not an
upper bound. For L=1 this recovers d=c=0 and leaves e=N unconstrained by (1).

## Sharp finite-order controls and the failed implication

Take O=C[x^L,x^(Lp+1)], U=x^(Lp+1), F=U^L-X^(Lp+1). The divided marked row
f=U/X^p=x is a genuine polynomial local parameter. The single equation F=0
has derivative Delta=L U^(L-1), d=Lp(L-1)/2 and e=0.

Now replace the displayed equation by F(F-X^r)=0, for any r>=1, and select
the same component F=0. Its derivative there is

    Delta=-L X^r U^(L-1),
    N=(L-1)(Lp+1)+Lr,       e=Lr.

The order, normalization, conductor, divided row and its entire jet are
unchanged. Over C(X) the displayed algebra is finite etale: the two factors
are coprime and each has nonzero constant term as a polynomial in U. This
shows that even the entire marked row, generic finite etaleness and a Laurent
unit determinant do not bound e for general displayed equations. It is NOT
a full scalar-tail control. The first unsupported implication is transferring
this general freedom to the specific Magnus tail equations, or conversely
claiming that divided marked rows alone make their determinant intrinsic.

## Original polynomial controls have an equally important scope boundary

Let 0<alpha<beta, L=beta-alpha, p,q>=2, alpha p>=1, and choose c0!=0. Set

    H=y^L(xy+c0)^alpha,       P=H^p+x,       Q=H^q+y.

These are original polynomials with the prescribed rectangular support,
strip bounds, leading y rows and ordinary top corners. At the origin their
Jacobian is 1: both added powers have zero first derivatives there, except
the harmless possible linear term in Q is excluded by q>=2. Their constant
rows are exactly f=x and g=0, so f supplies the strongest possible marked
parameter. Nevertheless their full bracket is

    [P,Q]=1+p H^(p-1) H_x+q H^(q-1) H_y,

which is nonconstant. They are not full-tail branches and give no value of
the scalar-tail e. They only prevent an inference from original polynomial
descent plus the unit Jacobian at the marked origin to the full Keller
equations. No claim concerning a two-ended full-tail example is made.

All constructions here are independently derived elementary algebra.
No historical novelty or independent review is claimed.
