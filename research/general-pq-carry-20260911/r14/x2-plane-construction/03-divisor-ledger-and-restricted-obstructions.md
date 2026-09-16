# Divisor ledger and two restricted polynomialisation obstructions

Status: AUTHOR-PROOF, independent review pending. Neither theorem covers every
plane counterexample or every birational modification. No H9/H10 constraint is
used. R13 NC4/NC5 and its involution were read at
`a6cede08440a6866ac2bd4dc5ed11027ed151336`; the following scopes are kept separate.

## 1. The degree-three model's divisors

For P=X^2(Y-1)/(3Y^2), Q=2Y(Y+2)/(3X), J=2/3:

    divisor       ord(P)    ord(Q)
    X=0              2        -1
    Y=0             -2         1
    Y=1              1         0
    Y=-2             0         1

Orders are at generic points. No coefficient is approximate. The three chosen
collisions avoid all four divisors. The first polynomialisation in 02 replaces
the poles by a nonconstant Jacobian; the symplectic chart in 02 instead displays
poles at the two distinct critical points of the same degree-three cover.

## 2. All translated-monomial source changes, monomial target changes

THEOREM T. Let

    sigma(u,v)=(X0+alpha*u^a*v^b, Y0+beta*u^c*v^d),
    ad-bc=+1 or -1, alpha*beta!=0,

with arbitrary integer exponents and complex translations. Let the target change
be (lambda P^r Q^s, mu P^t Q^w), where rw-st=+1 or -1 and lambda*mu!=0.
The resulting pair cannot be both polynomial in u,v and constant-Jacobian.
These are birational maps with their ordinary rational inverses; this theorem
is not about all Cremona transformations, nor about target translations.

PROOF. On the source torus sigma identifies its image with
{X!=X0,Y!=Y0}. At least two of the three horizontal divisors Y=0,1,-2 remain.
Every pair of their order vectors in the table is independent. The source
Jacobian is a torus unit. The target Jacobian factor is

    lambda*mu*(rw-st)*P^(r+t-1)*Q^(s+w-1).

Constancy of the full Jacobian therefore forces r+t=1 and s+w=1. The remaining
source Jacobian also forces a+c=1,b+d=1, although the final support argument
below is stronger than this latter condition.

If Y0!=0, the retained divisor Y=0 gives total order -2(r+t)+(s+w)=-1 for
the product of the two final components. Two regular functions cannot have
negative total order. Hence Y0=0. The retained divisors Y=1,-2 then require
r,t,s,w>=0 individually. Integrality, the column sums one, and the determinant
condition force the target change to be a scaling and possibly a swap.
If X0!=0, the retained divisor X=0 leaves the pole of Q, so X0=0 also.

Now sigma is purely monomial. The two support exponents of P are
(2a-c,2b-d),(2a-2c,2b-2d); those of Q are
(-a+2c,-b+2d),(-a+c,-b+d). They are distinct within each component because
(c,d)!=0, with nonzero coefficients. Polynomiality requires 2a-2c>=0 and
-a+c>=0, hence a=c; similarly b=d. This contradicts ad-bc=+/-1. QED.

## 3. A rational primitive with two critical points

THEOREM P. Let f in C[T] have at least two distinct critical points, i.e.
f' has at least two distinct roots. There do not exist R in C(x,y), B in
C[x,y], and kappa!=0 with J(f(R),B)=kappa. Consequently no pair

    (f(R)+g(B), B), g in C(T),

can be a native polynomial Keller map. R may be ANY rational function, not
merely a monomial chart or a polynomial. This is a restricted separated-cover
obstruction, not a theorem about arbitrary Keller pairs.

PROOF. Write R=A/D in reduced polynomial terms and d=deg f. Put
N=D^(d-1) f'(A/D). The chain rule gives the literal polynomial identity

    N * [D J(A,B)-A J(D,B)] = kappa D^(d+1).        (7)

For every irreducible divisor of D, N reduces to d*lc(f)*A^(d-1), a unit modulo
that divisor, so gcd(N,D)=1. Equation (7) implies N is a nonzero constant.
Over C it factors as a nonzero scalar times the product of A-alpha D, with
alpha running over critical points and their multiplicities. Every factor is
therefore a nonzero constant. Two distinct critical points imply D and A are
both constant, contradicting kappa!=0. Adding g(B) does not change the bracket.
QED.

This applies to f(T)=4(T^3+3T^2-4)/27 from 02. It excludes arbitrary source
rational changes when the final form retains that primitive plus a rational
function of a polynomial second component. It does NOT exclude the inverse
cotangent-type target change that mixes powers of both components, as (5) in
02 itself illustrates. Theorem T covers only a specified class of such changes.

### The two-critical-point hypothesis is indispensable

For any integer n>=2, in native x,y set

    D=1+x^n y, q=xD,
    P0=x^(-n), J(P0,q)=-n.

Here f(T)=T^n and R=1/x; B=q is polynomial. Thus a claimed version of Theorem P
with merely deg f>1 would be FALSE. This is a rational control, not a Keller
counterexample. Its field degree is n because C(x,y)=C(q,x) and P0=x^(-n).

Make the legal symplectic target shear P=P0-q^(-n), Q=q. Then

    P = y * sum_{j=1}^n binomial(n,j) x^(n*(j-1)) y^(j-1) / D^n,
    Q=xD, J(P,Q)=-n.                               (8)

The only finite pole divisor of P is D=0, of order n; Q has order one there.
The residue of P Q^n is the CONSTANT -1, and

    1+P Q^n=D^n.

Hence minimum-weight monomial noncancellation is FALSE for this configuration.
This is an explicit change of exceptional-divisor configuration, not a new
instance of the R13 involution or of NC5's transcendental-residue hypothesis.

For n=4, the distinct rational points (1,0),(-1,-2) have common image (P,Q)=(0,1).
Both avoid x=0 and D=0. Polynomialising by (P,Q)->(Q,1+P Q^n) gives
(xD,D^n), whose determinant is n Q^n, not constant. A second regular combination
P(1+P Q^n) is available; section 04 retains ALL three combinations instead of
mistaking two of them for a Keller pair. This supplies the next constructive
mechanism rather than ending at the failed monomial route.
