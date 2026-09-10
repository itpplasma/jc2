# An all-degree exclusion for support strictly inside the positive quadrant

AUTHOR PROOF, independent review pending. No historical novelty is claimed.
The initial character calculation strengthens to the following support
criterion, with no common-divisor or collinearity assumption.

**Theorem.** Suppose

    P=x+H(x,y),
    0!=H in xy C[x,y].

Then P has no polynomial Keller mate of any degree. Equivalently, if a
polynomial P satisfies P(x,0)=x and P(0,y)=0 and has a polynomial mate Q
with [P,Q] a nonzero constant, then P=x.

This excludes every nonzero perturbation supported strictly in r>0,s>0,
with arbitrary coefficients and any finite number of noncollinear support
points. In particular it covers the proposed P=x+sum c_j x^r_j y^s_j with
r_j>0, s_j>=2 and gcd(s_j)>1, as well as cases with gcd one or s_j=1.
There is no upper bound on the degree or support of Q in the theorem.

## Proof

Suppose [P,Q]=c!=0. Let q0(x)=Q(x,0). Replace Q by Q-q0(P). This preserves
the bracket, and because P(x,0)=x, the new Q vanishes at y=0. Thus Q=yR0
for a polynomial R0 in C[x,y]. Evaluating the bracket at y=0 gives

    R0(x,0)=Q_y(x,0)=c,                                    (1)

since P_x(x,0)=1 and Q_x(x,0)=0.

After combining identical monomials, write the nonzero support of H as
(r_j,s_j), all with r_j,s_j>=1. Choose the smallest slope

    rho=min_j r_j/s_j=A/D,

where A,D are positive coprime integers. Make the temporary substitution
x=z^D and h=z^A y, and write

    Hhat(z,h)=H(z^D,z^(-A)h),
    R(z,h)=R0(z^D,z^(-A)h).

By the choice of rho, Hhat belongs to C[z,h]. Its z=0 face H0(h) is a
nonconstant polynomial: it is nonzero, and every one of its monomials has
positive h degree. Meanwhile R belongs to C[z,z^(-1),h], is a finite
Laurent polynomial, and satisfies R(z,0)=c by (1).

The chain rule applied before substituting h=z^A y gives the exact identity

    (D z^D+z Hhat_z+A h Hhat_h) R
      +h(D z^D+z Hhat_z) R_h
      -z h Hhat_h R_z = c D z^D.                           (2)

Subscripts in (2) treat z,h as independent variables. The substitution
into C[z,z^(-1),y] is injective, so (2) is an identity of Laurent
polynomials in z,h. This is only a temporary computation on a root cover;
no descent or auxiliary-plane assumption is used.

Let k be the smallest z exponent in R, and write its nonzero coefficient
as R_k(h). Because R(z,0)=c, the coefficient of z^0 in R is nonzero, so
k<=0. The terms D z^D have positive z order. The term z Hhat_z also has
positive z order: differentiation kills the z-independent face H0.
Therefore the coefficient of z^k in the left side of (2) is exactly

    (A-k) h H0'(h) R_k(h).

It is nonzero, because A>0, k<=0, H0 is nonconstant, and R_k!=0. But the
right side has only the positive exponent D. This contradiction proves
the theorem.

## What this improves and what it does not say

The diagonal exclusion P=x+F(x^a y^b), F(0)=0, is a special case for all
a,b>=1. This also handles b=1, where the original character projection
alone did not justify writing Q/y with no negative h powers. The legitimate
normalization Q -> Q-Q(x,0)(P) supplies the missing step.

No positive-slope resonance remains in the support proof: a potential
cancellation at k=A cannot occur because the exact marked row forces
k<=0. Keeping that constant row is essential to this argument.

For search, this is an immediate all-degree filter on a normalized first
component: if its pure-x row is exactly x and its pure-y row is zero,
then either the first component is x itself or it has no polynomial mate.
Mixed coefficients do not need to be enumerated. If every positive-y
exponent is at least two, a hypothetical Keller mate already forces the
pure-x row f(x) to be affine: evaluation at y=0 gives
f'(x)Q_y(x,0)=c. After an affine normalization this filter applies whenever
the remaining pure-y row is zero. This extra observation is not used to
discard s=1 cases with a nonlinear pure-x row.

The proof does not permit deleting pure-y terms, replacing a nonlinear
pure-x row by x without a legitimate normalization, or extending the
conclusion to arbitrary Newton polygons. It does not exclude all candidate
first components or establish JC2.

## Exact positive controls and replay

The triangular automorphism P=x+g(y), Q=y has bracket one for every
polynomial g. For g(0)=0 it preserves P(x,0)=x, but its nonzero perturbation
has slope zero rather than strictly positive slope. Thus the strict
support condition cannot be replaced by nonnegative x exponents.

The shear composition H=y+x^k, P=x+H^b, Q=H also has bracket one. Its
expansion has pure-y terms and additional pure-x terms, so it does not
satisfy the two row assumptions. Its polynomial inverse is
x=P-Q^b, y=Q-(P-Q^b)^k. These are exact plane positive controls, not
auxiliary normalization examples.

The local SymPy interpreter verified (2) against direct differentiation
for eight noncollinear instances, using support sums
x^2 y^3+x^5 y^2, x^4 y^5+x^3 y^2, xy^5+x^2 y^2, and
x^32 y^40-2x^7 y^11, and two polynomial test mates with linear row y.
Both positive automorphism controls were checked as well. Those checks
replay the chain rule; the proof of all-degree exclusion is the argument
above, and has not yet received independent review.
