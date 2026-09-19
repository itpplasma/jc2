# Native finite-mate pencil: source bridge, degree cutoff and polynomial descent

19 September 2026. **AUTHOR-PROOF CANDIDATES; fresh independent Luna review pending.**
Initial source inspection: `f2fc46bfeebf7367b64058109c7a6bfb726715d7`.
Concurrent work through `6393f616ff67678fb932804bb44df2ac41dbc2b0` was inspected,
including `resonant-separable-and-global-cutoff-20260919.md`.

This note supplies actual proofs and an executable fixed-source procedure.
It does NOT prove unrestricted JC2, classify all resonant sources, or claim
that every matrix below has a nonzero target obstruction. No historical
novelty claim is made. The general proofs, unlike the finite controls, have
not yet had an independent review.

Companions: `native_mate_pencil.py`, `check_native_mate_pencil.py`,
`verification_native_mate_pencil.json`, and
`all-blocker-continuation-20260919.md`.

## 1. Actual mate rectangles follow from ALL positive weights

**Claim.** Suppose P is supported in [0,M] x [0,N], M,N>0, and its
northeast coefficient alpha is nonzero. Write M=u*r, N=v*r with
r=gcd(M,N), gcd(u,v)=1. If J(P,Q)=kappa!=0, there is an integer s>=1 and
beta!=0 such that

    Q_top=beta*(x^u*y^v)^s,
    supp(Q) is contained in [0,u*s] x [0,v*s].           (1.1)

Thus the ACTUAL mate rectangle and its corner are derived, not assumed or
identified with an advertised upper bound.

Proof. For every strictly positive weight w=(a,b), the initial form of P is
alpha*x^M*y^N. Since M,N>=1 and Q is nonconstant,

    deg_w(P)+deg_w(Q)-a-b > 0.

The highest-weight Jacobian row therefore vanishes. On a monomial x^i*y^j
its operator is

    J(x^M*y^N,x^i*y^j)=(M*j-N*i)*x^(M+i-1)*y^(N+j-1).

The output exponents for different input monomials are distinct. Hence every
monomial in in_w(Q) has (i,j)=(u*l,v*l). Positive weight homogeneity makes
in_w(Q) a single monomial beta_w*(x^u*y^v)^(s_w).

At w=(1,1), call the exponent s. The monomial (x^u*y^v)^s occurs in Q,
and no monomial (x^u*y^v)^l with l>s can occur by total degree. Therefore
s_w=s for every positive w. Any support exponent with i>u*s, respectively
j>v*s, would dominate that monomial for a sufficiently x-heavy, respectively
y-heavy, positive weight. This is impossible and proves (1.1).

**Legal reduction.** If r divides s, replace

    Q by Q - beta*alpha^(-s/r)*P^(s/r).                 (1.2)

The Jacobian is unchanged and deg(Q) strictly decreases. Reapply (1.1) to
the new actual mate. For r=2 this terminates at an ODD s: termination at a
constant would contradict kappa!=0. No degree-gcd-minimality assumption is
needed. For r=1, the same argument gives a contradiction, since every s
is removable.

This is a P-fixed target-coordinate operation. It does not assert that every
auxiliary RNS passport condition survives an intermediate target change; only
polynomiality, P itself, and the full constant Jacobian are used here.

**Both opposite faces.** Let A(y)=[x^(u*r)]P and B(y)=[x^(u*s)]Q for these
actual rectangles. Their degrees are v*r and v*s. The highest x-row gives

    r*A*B' - s*A'*B=0,  hence A^s=c*B^r.

If gcd(r,s)=1, factorization gives A=alpha_1*C_y^r and
B=beta_1*C_y^s. The highest y-row gives the analogous C_x. For r=2 the
reduced s is odd, so both P-faces are squares, including every collided root.

**q3 consumer.** For the literal attained [0,4] x [0,6] P rectangle, this
removes the actual-mate rectangle/corner and even-scale ambiguity. After the
legal reduction, the actual Q rectangle is [0,2s] x [0,3s] with odd s.
The common-power shadows Q=P^(s/2) are not a residual even-scale obstruction:
they are removed by (1.2). The [6] and [4,2] collision equations are NOT
thereby solved. Nor have arbitrary RNS inputs been put in the literal P
rectangle or its constant-prefix/direct-residual subfamily.

## 2. A submersion has the required rational constant field

Let P in C[x,y] be a polynomial submersion and delta=J(P,-). Then

    ker(delta:C(x,y)->C(x,y))=C(P),                    (2.1)

and its generic fiber is geometrically integral. Here is the source bridge,
so these properties need not be inserted as extra hypotheses on a Keller P.

Let K' be the relative algebraic closure of C(P) in C(x,y). It is finite
over C(P). Let B be the integral closure of C[P] in K'; normalization of a
one-dimensional finitely generated C-domain in a finite field extension is
finite. Every element of B is integral over C[x,y], and hence belongs to
C[x,y], which is integrally closed.

Choose an affine line on which P is nonconstant. Restriction injects B into
C[t]: a nonzero prime kernel in this one-dimensional finite integral extension
would contract to a nonzero prime of C[P], whereas P restricts transcendently.
Luroth's theorem now makes Frac(B) rational. The smooth projective completion
of Spec(B) is P^1. Also B has only constant units, since it is a subring of
C[x,y]. An affine open of P^1 with two or more missing points has a nonconstant
unit (a rational function with zeros and poles only at those points).
Consequently precisely one point is missing and B=C[H] for a polynomial H.
Thus P=f(H) with f a univariate polynomial.

If deg(f)>1, choose a zero c of f'. The nonconstant polynomial H-c has a
zero in C^2, and every point of H=c is critical for P, a contradiction.
Therefore B=C[P] and K'=C(P). In characteristic zero the function-field
extension is separable, so relative algebraic closedness gives geometric
integrality of the generic fiber.

Finally, if delta(R)=0 and R were transcendental over C(P), C(x,y) would be
algebraic over C(P,R); separability would force delta to vanish identically.
Thus R is algebraic over C(P), proving (2.1). The converse is immediate.

Classical inputs in this argument are finite normalization of affine curves,
Luroth, and the correspondence between smooth projective rational curves and
P^1. They are not new JC2 claims. Fresh review must check this source bridge
as well as the subsequent linear algebra, rather than just the scripts.

## 3. Replace normalization by a uniform polynomial-coordinate cutoff

Let d=deg(P)>=1. In at most d+1 trials choose lambda in {0,...,d} such that
P_d(lambda,1)!=0. The determinant-one source shear

    x_old=x+lambda*y,   y_old=y

then gives a polynomial, still denoted P, with y-degree d and nonzero constant
leading y coefficient a. Set

    K=C(z),   f=(P-z)/a,
    A_K=K[x,y]/(f),   L=Frac(A_K).

The shear is explicitly invertible and preserves J. This route deliberately
does not preserve an RNS rectangle; it starts from the original P and never
needs a special boundary normal form. The ring A_K is a smooth normal affine
curve, and is free over K[x] with basis 1,y,...,y^(d-1).

**Cutoff theorem.** If R in L satisfies delta(R)=1, its unique normal form

    R=sum_(j=0)^(d-1) a_j(x,z)*y^j

has a_j in K[x] and

    deg_x a_j <= B-j,    B=2*d^2-d.                    (3.1)

This bounds x,y-degree of the normal representative, NOT degree in z or the
original polynomial Q before removing functions of P.

### 3.1 No poles on the generic affine curve

The one-form eta=-dx/P_y=dy/P_x is regular there, since P is a submersion.
If a rational function has a pole of order m>0 at a smooth point in
characteristic zero, its differential has a pole of order m+1. Thus dR=eta
forbids affine poles. Normality implies R belongs to A_K, which gives the
polynomial coefficients a_j in the monic y-basis.

### 3.2 Coarse boundary bounds in one chart

Let Cbar be the smooth projective model. The nonzero y^d coefficient means
that [0:1:0] is not on the projective curve. At each boundary point gamma,
put e_gamma=-ord_gamma(x)>0. Then

    ord_gamma(y)>=-e_gamma,
    sum_gamma [k(gamma):K]*e_gamma=d.

Put s_gamma=ord_gamma(P_y). Since deg(P_y)<=d-1, its total pole degree is
at most d*(d-1); its total zero degree is the same. In particular

    max(s_gamma,0)<=d*(d-1).                           (3.2)

At gamma, ord(dx)=-e_gamma-1. Therefore the pole order m_gamma of any
primitive R satisfies

    m_gamma <= max(e_gamma+s_gamma,0).                 (3.3)

All statements use normalized valuations and residue-field degrees; no
unramified or rational-boundary-point assumption has been introduced.

The concurrent `resonant-separable-and-global-cutoff-20260919.md` proves the
SHARPER bound deg(E)<=d*(d-1) for d>=2 on the primitive's pole divisor.
Preserve it. The purpose here is different: turn boundary control into a
fixed MONOMIAL space without computing E, normalization, or a Riemann-Roch
basis. The deliberately coarse bound (3.2) is sufficient for that conversion.

### 3.3 Trace-dual conversion to coefficient degrees

Write f=y^d+p_(d-1)(x)y^(d-1)+...+p_0(x,z). Define

    b_j(y)=sum_(k=j+1)^d p_k(x)*y^(k-1-j),  p_d=1.

For k>=1 these coefficients do not involve z, and deg_(x,y)(b_j)<=d-1-j.
The trace-dual basis identity is

    a_j=Tr_(L/K(x))( R*b_j(y)/f_y ).                   (3.4)

For completeness, divide f(T) by T-alpha for each root alpha and use Lagrange
interpolation. The coefficient of T^j in f(T)/(T-alpha) is b_j(alpha);
extracting that coefficient from a polynomial of degree <d gives (3.4).
Separability holds in characteristic zero. Since f_y=P_y/a, a nonzero scalar
factor does not affect any valuation.

At a boundary point, (3.3) gives

    ord(R*b_j/f_y)
      >= -max(e+s,0)-(d-1-j)*e-s
      >= -(d-j)*e-2*max(s,0)
      >= -(2*d^2-d-j)*e.

Here e>=1 and (3.2) were used. Hence x^(-(B-j))*R*b_j/f_y is integral at
all places above infinity of K(x). Its trace is integral there as well.
Since a_j is a polynomial in x, its degree is at most B-j. This proves (3.1).
The case d=1 is included: B=1 and P_y is a nonzero constant.

## 4. One explicit matrix pencil is complete for ALL mate degrees

Over C[z], use the source-normal monomials

    V_B: x^i*y^j, 0<=j<d, i+j<=B;
    W_B: x^i*y^j, 0<=j<d, i+j<=B+d-2.

Apply delta to each V_B monomial and take remainder modulo f. The remainder
has y-degree <d and total x,y-degree <=B+d-2, because monic division cannot
increase total x,y-degree. Its coefficients are AFFINE in z: before division
the y-degree is at most 2d-2, and using a z term once leaves y-degree <d.
Thus the actual source produces a finite polynomial matrix

    T_P(z)=T_0+z*T_1.                                  (4.1)

Let e_0 be the target coefficient vector of 1. The constant monomial is a
zero column. Remove that column to get an injective matrix C_P over C(z).
Injectivity follows from (2.1), since a zero-constant normal representative
cannot be a nonzero member of C(z).

**Complete fixed-source classification.**

(a) A rational mate exists iff C_P(z)*a(z)=e_0 is consistent over C(z).

(b) If consistent, its normalized coefficient vector a(z) is unique.

(c) A polynomial mate exists iff this unique a(z) belongs to C[z]^n.

Proof of (a): necessity is the cutoff; sufficiency follows by substituting
z=P in a normal representative. The chain-rule terms from coefficients
cancel because J(P,P)=0. Statement (b) is injectivity. For (c), a polynomial
mate reduces modulo P-z using division by a constant-leading monic polynomial,
so its normal coefficients belong to C[z,x]. Subtract its coefficient of the
constant x,y monomial, a polynomial in z. The result is the unique normalized
solution and has polynomial z-coefficients. Conversely polynomial coefficients
produce a polynomial after z=P. This proves (c).

This replaces a second guessed-degree search, fiber factorization, and
componentwise expansion by an exact denominator test in a UNIQUE source-
normal representative. Denominators must be cancelled before testing; a pole
in an arbitrary unnormalized primitive can be a removable function of P.
For example 1/x and y/(1+xy) differ by 1/P when P=x+x^2*y.

Equivalently the COMPLETE native polynomial obstruction is

    [e_0] in coker_(C[z])(C_P).                        (4.2)

A nonzero free part obstructs rational exactness. A class that is nonzero but
becomes zero over C(z) is a torsion/polynomial-descent obstruction. Smith
normal form is an optional equivalent implementation; the reference solver
uses rational elimination and denominator inspection. Neither interpretation
proves [e_0]!=0 for every noncoordinate source.

### Dimensions and a polynomial mate-degree bound

Put N=d*(B+1)-d*(d-1)/2 and n=N-1. There are n columns after removing 1,
and M=d*(B+d-1)-d*(d-1)/2 rows. Rank over C(z) is ALWAYS n on the stated
submersion locus. Thus M-n=(d-1)^2. This is an exact finite-matrix count, NOT
an identification with the full de Rham cohomology or with the polar divisor.
Coordinate sources have a zero target class despite this cokernel dimension.

Cramer's rule on a nonsingular n-row minor gives solution numerators of degree
at most n-1 in z and a denominator of degree at most n. Consequently, if a
polynomial mate exists, one exists with original total degree at most

    Gamma(d)=B+d*(n-1).                                (4.3)

The shear preserves total degree. This is a coarse existence bound, not a
claim that every mate has bounded degree: one can add arbitrary polynomials
in P. Its use is to REMOVE an arbitrary mate-degree truncation.

For a degree-ten q3 P, B=190, n=1864 and M=1945. The whole mate problem is
therefore a 1945-by-1864 affine pencil, independent of the original Q scale.
Its size is an upper bound, not permission to run a dense symbolic calculation
with all packet parameters simultaneously. Exploit sparse blocks and exact
source identities first. A resource cap produces NO conclusion.

## 5. A two-parameter all-degree regression with a complete outcome

For m>=2, n>=1 set P=x+x^m*y^n. It is a submersion: P_y=0 forces x=0 or
(n>1) y=0, and P_x=1 on those loci. Then

    a rational mate exists iff n divides m-1;
    no member has a polynomial mate.                  (5.1)

This is a useful second exactness/descent mechanism, not a source
classification or a replacement for the uniform problem.

Over K=C(z), y^n=(z-x)/x^m. This cyclic curve is geometrically integral:
the RHS has valuation one at x=z, so the defining binomial is Eisenstein
there over the algebraic closure of K. Project any rational primitive to
its y-character 1 modulo n. It is y*f(x), f in K(x), and must satisfy

    n*x*(x-z)*f' + (m*z-(m-1)*x)*f=x.                  (5.2)

For n>=2 a rational solution has no finite poles. At an ordinary point a
pole produces an unmatched differentiated pole; at x=0 its leading multiplier
is z*(n*k+m), and at x=z it is z*(1-n*k) for a pole of order k>0. Neither
vanishes. Thus f is polynomial. At infinity a polynomial of positive degree
ell requires n*ell=m-1. A constant cannot solve (5.2). This proves necessity;
for n=1 the divisibility condition is automatic.

If ell=(m-1)/n is positive, put u=x/z and F(u)=sum_(k=1)^ell c_k*u^k, with

    c_1=1/(m-n),
    c_k=((m-1)-n*(k-1))/(m-n*k)*c_(k-1).

All denominators are nonzero and all c_k are nonzero. Direct substitution
in n*u*(u-1)*F'+(m-(m-1)*u)*F=u proves sufficiency, with R=y*F(x/P).
This also works when n=1.

On P=0, this R is regular on x=0, since x/P=1/(1+x^(m-1)*y^n). It has a
nonzero pole of order ell on every component of 1+x^(m-1)*y^n=0; y is a
unit there. A function of P with a pole at zero creates a pole on x=0 too,
so it cannot make R polynomial. Equation (2.1) excludes every other primitive
as well. This proves (5.1), including every rationally resonant member.

## 6. Executed checks, scope and review priorities

Run `python3 research/r30-general-polar-rules/check_native_mate_pencil.py`.
The committed receipt records actual Python 3.13.5 / SymPy 1.14.0 execution:

- polynomial mates for P=x, P=x+y^2, P=(x+y^2)^2+y;
- rational-only P=x+x^2*y, with a genuine normalized z denominator;
- smooth nonexact P=x+x^2*y^2, with an explicitly verified left-kernel
  certificate ell*C_P=0 and ell*e_0=1;
- 525 weighted-operator controls, 9 independent trace-dual checks,
  12 exact cyclic-family primitives and 45 exact ODE systems;
- explicit rejection of composite/non-submersion input, floating input and
  a exceeded resource cap. None is misreported as an exclusion.

The reference solver currently supports rational coefficients, not a completed
comprehensive parameter-family solver. The proofs are stated over C.
No actual RNS family has been universally eliminated by this code. The full
repository gate was unavailable in the partial connector checkout; network
cloning failed. No gate PASS, independent reviewer, or graph promotion is
claimed. Existing reviewed files and frozen records are left unchanged.

Fresh review must inspect: (i) the constant-field/source bridge; (ii) trace
normalization and all normalized valuation inequalities; (iii) the affine
pencil and unique polynomial-coefficient descent argument; (iv) the positive
controls and target-row convention; (v) the actual source transport, not just
matrix rank. A bug in the cutoff invalidates the all-mate-degree interpretation
but not an independently verified explicit positive mate or dual identity at
its checked finite scope.

Primary background consulted: Stacks Project, Trace and norm (0BIE),
https://stacks.math.columbia.edu/tag/0BIE ; Volcic, arXiv:1908.08948, abstract
statement of the classical noncomposite/generic-fiber Bertini theorem,
https://arxiv.org/abs/1908.08948 ; Chen--Du--Kauers, arXiv:2102.06538, abstract
scope on algebraic Hermite reduction, https://arxiv.org/abs/2102.06538 .
No theorem about arbitrary JC2 sources is imported from those abstracts.
The concrete cutoff, source adaptation, interpolation identity, and descent
proof used here are written out above.
